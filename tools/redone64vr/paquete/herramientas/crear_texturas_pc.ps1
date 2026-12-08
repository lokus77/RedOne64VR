# Creates the RT64 pack "texturas_pc" from the player's own copy of the PC version (DATA\OUT\DATA.DAT): explosions, buildings and HUD icons.
# The hashes of the N64 textures they replace are in texturas_pc.json; no game data ships with this script.
param([string]$Origen = "", [string]$Salida = "")
$ErrorActionPreference = "Stop"
$es = (Get-UICulture).TwoLetterISOLanguageName -eq "es"
function T([string]$a, [string]$b) { if ($es) { $a } else { $b } }
if (-not $Salida) { $Salida = Join-Path (Split-Path $PSScriptRoot -Parent) "texturas_pc" }

if (-not $Origen) {
    Add-Type -AssemblyName System.Windows.Forms
    $d = New-Object System.Windows.Forms.FolderBrowserDialog
    $d.Description = T "Elige la carpeta de Rogue Squadron 3D para PC (GOG, Steam o CD instalado)" "Choose the folder of Rogue Squadron 3D for PC (GOG, Steam or installed CD)"
    if ($d.ShowDialog() -ne "OK") { exit 1 }
    $Origen = $d.SelectedPath
}

$dat = $null
if (Test-Path -LiteralPath $Origen -PathType Leaf) { $dat = $Origen }
else { $dat = Get-ChildItem -LiteralPath $Origen -Recurse -Filter DATA.DAT -ErrorAction SilentlyContinue | Select-Object -First 1 -ExpandProperty FullName }
if (-not $dat) { Write-Host (T "No encuentro DATA.DAT en esa carpeta." "DATA.DAT was not found in that folder."); exit 1 }

Add-Type -TypeDefinition @'
using System;
using System.Collections.Generic;
using System.IO;
using System.Text;

public static class TexturasPc
{
    class Img { public string Name; public int W, H, Base, Pix, Mask; public byte[] Px; }

    static byte[] d;
    static int I(byte[] b, int p) { return BitConverter.ToInt32(b, p); }
    static int S(byte[] b, int p) { return BitConverter.ToUInt16(b, p); }
    static string Str(byte[] b, int p) { int n = 0; while (n < 16 && p + n < b.Length && b[p + n] != 0) n++; return Encoding.ASCII.GetString(b, p, n); }

    static Dictionary<string, byte[]> Catalog()
    {
        var r = new Dictionary<string, byte[]>(); var dirs = new Stack<KeyValuePair<string, int>>();
        int p = I(d, 0), end = p + I(d, 4);
        for (; p < end; p += 32)
        {
            while (dirs.Count > 0 && p >= dirs.Peek().Value) dirs.Pop();
            string name = Str(d, p + 16);
            if ((d[p + 12] & 0x80) != 0) { dirs.Push(new KeyValuePair<string, int>((dirs.Count > 0 ? dirs.Peek().Key : "") + name + "/", p + S(d, p + 14))); continue; }
            string path = (dirs.Count > 0 ? dirs.Peek().Key : "") + name;
            if (r.ContainsKey(path)) continue;
            var f = new byte[I(d, p + 4)]; Buffer.BlockCopy(d, I(d, p), f, 0, f.Length); r[path] = f;
        }
        return r;
    }

    // One 0x34-byte texture entry at p, offsets relative to bas. bpp 0 = from the type (HMT).
    static Img Entry(byte[] b, int p, int bas, bool hmt)
    {
        int pix = bas + I(b, p), mask = I(b, p + 4), pal = bas + I(b, p + 32), nm = bas + I(b, p + 36);
        int w = S(b, p + 40), h = S(b, p + 42), bd = b[p + 45], ft = S(b, p + 46); uint tc = BitConverter.ToUInt32(b, p + 48);
        int ty = ft & 15, fl = ft >> 4, n = w * h, bpp;
        if (w <= 0 || w > 1024 || h <= 0 || h > 1024) return null;
        if (hmt) bpp = ty == 0 ? 4 : ty == 1 || ty == 5 ? 8 : ty == 2 ? 16 : ty == 3 ? 32 : bd == 1 ? 4 : 8;
        else
        {
            int end = int.MaxValue;
            foreach (int x in new[] { pal, mask != 0 ? bas + mask : 0, nm }) if (x > pix && x < end) end = x;
            bpp = ty == 0 ? 4 : (int)Math.Round((end - pix) * 8.0 / n);
        }
        var o = new byte[n * 4];
        for (int i = 0; i < n; i++)
        {
            int r, g, l, a = 255; bool key = false;
            if (ty >= 4 && bpp == 16) { r = g = l = b[pix + i * 2]; a = b[pix + i * 2 + 1]; }
            else if (ty >= 4 && bpp == 8 && (fl & 0x800) != 0) { int v = b[pix + i]; r = g = l = (v >> 4) * 17; a = (v & 15) * 17; }
            else if (ty == 2) { int v = S(b, pix + i * 2); r = (v >> 10 & 31) * 255 / 31; g = (v >> 5 & 31) * 255 / 31; l = (v & 31) * 255 / 31; a = (v >> 15) != 0 ? 255 : 0; }
            else if (ty == 3) { int k = (fl & 0x800) != 0 ? 4 : 3, q = pix + i * k; r = b[q]; g = b[q + 1]; l = b[q + 2]; if (k == 4) a = b[q + 3]; }
            else
            {
                int v = bpp == 4 ? ((i & 1) == 0 ? b[pix + i / 2] >> 4 : b[pix + i / 2] & 15) : b[pix + i];
                if (ty >= 4) { r = g = l = bpp == 4 ? v * 17 : v; if ((fl & 0x800) != 0) a = r; else key = true; }
                else { r = b[pal + v * 3]; g = b[pal + v * 3 + 1]; l = b[pal + v * 3 + 2]; key = true; }
            }
            if (key && (fl & 0x400) != 0 && (r & 0xF8) == (tc >> 24 & 0xF8) && (g & 0xF8) == (tc >> 16 & 0xF8) && (l & 0xF8) == (tc >> 8 & 0xF8)) a = 0;
            o[i * 4] = (byte)r; o[i * 4 + 1] = (byte)g; o[i * 4 + 2] = (byte)l; o[i * 4 + 3] = (byte)a;
        }
        return new Img { Name = Str(b, nm), W = w, H = h, Base = bas, Pix = pix, Mask = mask, Px = o };
    }

    static List<Img> Hmt(byte[] b) { var r = new List<Img>(); int o = I(b, 4), k = S(b, o); for (int i = 0; i < k; i++) r.Add(Entry(b, o + 4 + i * 0x34, 0, true)); return r; }

    static List<Img> Imgs(byte[] b)
    {
        var r = new List<Img>();
        for (int o = 0; o + 4 + 0x34 <= b.Length;)
        {
            Img t = Entry(b, o + 4, o + 4, false);
            if (t == null) break;
            r.Add(t); o += 4 + ((I(b, o) + 3) & ~3);
        }
        return r;
    }

    static double Lanczos(double x) { if (x == 0) return 1; if (Math.Abs(x) >= 3) return 0; double p = Math.PI * x; return 3 * Math.Sin(p) * Math.Sin(p / 3) / (p * p); }

    // One axis: `count` lines of `n` samples resized to `m`.
    static double[] Axis(double[] s, int n, int m, int count, bool cols)
    {
        double scale = (double)n / m, fs = Math.Max(scale, 1), sup = 3 * fs;
        var o = new double[m * count];
        for (int j = 0; j < m; j++)
        {
            double c = (j + .5) * scale; int a = Math.Max(0, (int)(c - sup + .5)), z = Math.Min(n, (int)(c + sup + .5));
            var k = new double[z - a]; double sum = 0;
            for (int i = a; i < z; i++) sum += k[i - a] = Lanczos((i + .5 - c) / fs);
            for (int q = 0; q < count; q++)
            {
                double v = 0;
                for (int i = a; i < z; i++) v += k[i - a] / sum * (cols ? s[q * n + i] : s[i * count + q]);
                if (cols) o[q * m + j] = v; else o[j * count + q] = v;
            }
        }
        return o;
    }

    // Premultiplied, so transparent pixels don't stain the edges.
    static byte[] Resize(Img t, int w, int h)
    {
        var ch = new double[4][]; int n = t.W * t.H;
        for (int c = 0; c < 4; c++)
        {
            var s = new double[n];
            for (int i = 0; i < n; i++) s[i] = t.Px[i * 4 + c] / 255.0 * (c < 3 ? t.Px[i * 4 + 3] / 255.0 : 1);
            ch[c] = Axis(Axis(s, t.W, w, t.H, true), t.H, h, w, false);
        }
        var o = new byte[w * h * 4];
        for (int i = 0; i < w * h; i++)
        {
            double a = Math.Min(1, Math.Max(0, ch[3][i]));
            for (int c = 0; c < 3; c++) o[i * 4 + c] = (byte)(Math.Min(1, a > 1e-3 ? Math.Min(1, Math.Max(0, ch[c][i])) / a : 0) * 255 + .5);
            o[i * 4 + 3] = (byte)(a * 255 + .5);
        }
        return o;
    }

    static byte[] Pad(byte[] px, int w, int h, int to) { var o = new byte[to * h * 4]; for (int y = 0; y < h; y++) Buffer.BlockCopy(px, y * w * 4, o, y * to * 4, w * 4); return o; }

    static byte[] Box(byte[] px, int w, int h, int nw, int nh)
    {
        var o = new byte[nw * nh * 4]; int fx = w / nw, fy = h / nh;
        for (int y = 0; y < nh; y++) for (int x = 0; x < nw; x++) for (int c = 0; c < 4; c++)
        {
            int s = 0; for (int j = 0; j < fy; j++) for (int i = 0; i < fx; i++) s += px[((y * fy + j) * w + x * fx + i) * 4 + c];
            o[(y * nw + x) * 4 + c] = (byte)((s + fx * fy / 2) / (fx * fy));
        }
        return o;
    }

    static void Dds(string file, byte[] px, int w, int h, bool mips)
    {
        var levels = new List<byte[]> { px };
        if (mips) for (int lw = w, lh = h; Math.Max(lw, lh) > 1;) { lw = Math.Max(lw / 2, 1); lh = Math.Max(lh / 2, 1); levels.Add(Box(px, w, h, lw, lh)); }
        bool many = levels.Count > 1;
        Directory.CreateDirectory(Path.GetDirectoryName(file));
        using (var f = new BinaryWriter(File.Create(file)))
        {
            f.Write(0x20534444);
            foreach (int v in new[] { 124, 0x100F | (many ? 0x20000 : 0), h, w, w * 4, 0, levels.Count }) f.Write(v);
            f.Write(new byte[44]);
            foreach (int v in new[] { 32, 4, 0x30315844, 0, 0, 0, 0, 0, 0x1000 | (many ? 0x400008 : 0), 0, 0, 0, 0, 28, 3, 0, 1, 0 }) f.Write(v);
            foreach (var l in levels) f.Write(l);
        }
    }

    public static int Run(string dat, string[] paths, string outDir)
    {
        d = File.ReadAllBytes(dat); var cat = Catalog(); int done = 0;
        var cache = new Dictionary<string, List<Img>>();
        Func<string, List<Img>> load = k => { List<Img> l; if (!cache.TryGetValue(k, out l)) cache[k] = l = k.EndsWith("_HMT") ? Hmt(cat[k]) : Imgs(cat[k]); return l; };
        byte[] radar = null;
        foreach (string path in paths)
        {
            string name = Path.GetFileNameWithoutExtension(path), file = Path.Combine(outDir, path.Replace('/', '\\'));
            if (path.StartsWith("explosiones/"))
            {
                int u = name.IndexOf('_'); string key = name.Substring(0, u) + "_IMGS", img = name.Substring(u + 1); bool mask = img.EndsWith("_masc"); if (mask) img = img.Substring(0, img.Length - 5);
                Img t = load(key).Find(x => x.Name == img);
                if (mask)
                {
                    var m = new byte[72 * 64 * 4];
                    for (int y = 0; y < 64; y++) for (int x = 0; x < 60; x++) for (int c = 0; c < 4; c++) m[(y * 72 + x) * 4 + c] = cat[key][t.Base + t.Mask + y * 60 + x];
                    Dds(file, m, 72, 64, false);
                }
                else { var px = (byte[])t.Px.Clone(); for (int i = 3; i < px.Length; i += 4) px[i] = 255; Dds(file, px, t.W, t.H, false); }
            }
            else if (path.StartsWith("edificios/")) { Img t = load("level/lv_4/opkg_HMT").Find(x => x != null && x.Name == name); Dds(file, t.Px, t.W, t.H, true); }
            else if (name.StartsWith("radar_"))
            {
                if (radar == null) radar = Resize(load("ov/radar")[0], 448, 512);
                var px = new byte[448 * 128 * 4]; Buffer.BlockCopy(radar, (name[6] - '0') * px.Length, px, 0, px.Length); Dds(file, px, 448, 128, false);
            }
            else
            {
                Img t = load("ov/ov_" + name.Substring(3))[0];
                if (name.StartsWith("1v_")) Dds(file, Pad(Resize(t, 208, 256), 208, 256, 224), 224, 256, false); else Dds(file, Resize(t, 256, 256), 256, 256, false);
            }
            done++;
        }
        return done;
    }
}
'@

$json = Join-Path $PSScriptRoot "texturas_pc.json"
$paths = [string[]]((Get-Content -Raw -LiteralPath $json | ConvertFrom-Json).textures | ForEach-Object { $_.path })
Write-Host (T "Creando las texturas desde $dat ..." "Creating the textures from $dat ...")
try { $n = [TexturasPc]::Run($dat, $paths, $Salida) }
catch { Write-Host (T "Esta copia no sirve: $($_.Exception.Message)" "This copy does not work: $($_.Exception.Message)"); exit 1 }
# Last, so that the launchers only load a finished pack.
Copy-Item -LiteralPath $json -Destination (Join-Path $Salida "rt64.json") -Force
Write-Host (T "Listo: $n texturas en $Salida" "Done: $n textures in $Salida")
