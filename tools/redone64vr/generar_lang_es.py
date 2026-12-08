"""Crea el mod de idioma castellano (lang-es) para RogueSquadron64Recomp.

Uso: python generar_lang_es.py <rogue_squadron.z64 USA 1.0> <carpeta del repo RogueSquadron64Recomp> <carpeta de salida lang-es>

Los textos salen del quinto idioma (oculto) de las tablas *_TXT de la propia ROM, identicos a los de la version de PC.
Aqui se corrigen erratas y se traduce lo que en el original quedo en ingles."""
import json, struct, sys, zlib
from pathlib import Path

ROM, REPO, OUT = Path(sys.argv[1]).read_bytes(), Path(sys.argv[2]), Path(sys.argv[3])
sys.path.insert(0, str(REPO / 'tools/re'))
import extract_speech_table as x

ASSETS = {p.split('/')[-1]: e for _, p, e in x.walk_data_blob(ROM)
          if p.endswith('_TXT') or '/fonts/' in p}
asset = lambda n: x.load_asset_bytes(ROM, ASSETS[n])


def textos(nombre, idioma):
    d = asset(nombre)
    n = struct.unpack_from('>H', d, 2)[0]
    base = struct.unpack_from('>I', d, 4 + 4 * idioma)[0]
    offs = struct.unpack_from('>%dH' % n, d, base)
    ini, out = base + min(offs), []
    for o in offs:
        p = base + o
        prev, s = (d[p - 1] if nombre != 'voice_TXT' and p > ini else 0xF5), bytearray()
        while d[p] ^ prev:
            s.append(d[p] ^ prev); prev = d[p]; p += 1
        out.append(s.decode('latin1'))
    return out


# ---------------------------------------------------------------- textos
ESTADO = {'ON': 'SÍ', 'OFF': 'NO'}
def par(d): return {i: t for i, t in d.items()}

FRONT = {
    32: 'CAZA ESTELAR DE NABOO',
    38: None, 46: None, 50: None,
    52: 'PULSA \x01 PARA VER LA DESCRIPCIÓN DE LA NAVE',
    53: 'PULSA ESPACIO PARA VER LA DESCRIPCIÓN DE LA NAVE O ESC PARA CANCELAR',
    54: 'PULSA \x01 PARA VER LA DESCRIPCIÓN DEL NIVEL',
    55: 'PULSA ESPACIO PARA VER LA DESCRIPCIÓN DEL NIVEL O ESC PARA CANCELAR',
    56: 'ESCOGE TU NAVE', 57: 'ESCOGE EL NIVEL', 58: 'NAVES DISPONIBLES', 60: '¡SÍ!',
    66: 'DACK ES UNO DE LOS PILOTOS MÁS NUEVOS Y JÓVENES, Y NO LE CONOZCO TAN BIEN. SUSTITUYÓ A BIGGS TRAS LA BATALLA DE YAVIN, '
        'Y PROMETE COMO PILOTO DE ALA-X.\n\nTODAVÍA ES NOVATO, PERO LO QUE LE FALTA DE EXPERIENCIA LO COMPENSA CON ENTUSIASMO.\n\n'
        'EN CIERTO MODO ME RECUERDA A MÍ MISMO, CUANDO LO ÚNICO QUE QUERÍA ERA UN POCO DE EMOCIÓN Y UNA OPORTUNIDAD DE ENFRENTARME AL IMPERIO.',
    72: 'ARMAMENTO PRINCIPAL: ', 73: 'ARMAMENTO SECUNDARIO: ', 74: 'DEFENSA: ', 75: 'AVANZADO ',
    80: 'MISILES', 81: 'MISILES BUSCADORES', 83: 'TORPEDOS DE PROTONES', 84: 'MISILES DE RACIMO',
    85: 'TORPEDOS BUSCADORES', 86: 'MISILES DE RACIMO BUSCADORES',
    102: 'ALABEO AUTOMÁTICO: NO', 103: 'ALABEO AUTOMÁTICO: SÍ', 104: 'NIVELADO AUTOMÁTICO: NO', 105: 'NIVELADO AUTOMÁTICO: SÍ',
    106: 'CÁMARA LIBRE: SÍ', 107: 'CÁMARA LIBRE: NO', 108: 'PUNTO DE MIRA: NO', 109: 'PUNTO DE MIRA: SÍ',
    110: 'RESOLUCIÓN NORMAL', 111: 'ALTA RESOLUCIÓN', 112: 'MÚSICA: SÍ', 113: 'MÚSICA: NO', 114: 'EFECTOS: SÍ', 115: 'EFECTOS: NO',
    116: 'ESTÉREO', 117: 'MONO', 118: 'VOCES: SÍ', 119: 'VOCES: NO', 120: 'SUBTÍTULOS: SÍ', 121: 'SUBTÍTULOS: NO',
    132: 'PAUSA', 133: 'CAMBIAR VISTA', 134: 'SOLTAR CÁMARA', 135: 'MIRAR', 136: 'CABINA', 137: 'VISTA CERCANA', 138: 'VISTA NORMAL',
    139: 'FRENO', 140: 'ACELERAR', 141: 'DISPARAR LÁSER', 142: 'ARMA SECUNDARIA', 143: 'MODO DE FUEGO', 144: 'ALABEO', 145: 'ESPECIAL',
    162: 'COMENZAR', 163: 'OPCIONES', 164: 'VOLVER', 165: 'ABORTAR', 166: 'SIGUIENTE', 167: 'ANTERIOR',
    168: 'ESCOGER PARTIDA', 169: 'BORRAR PARTIDA', 170: 'ESCRIBE TU NOMBRE', 171: 'BIOGRAFÍAS', 172: 'ROGUES DE ÉLITE', 173: 'CONTRASEÑAS',
    174: 'OPCIONES DE JUEGO', 175: 'OPCIONES DE SONIDO', 176: 'OPCIONES DE CONTROL', 177: 'OPCIONES', 178: 'IDIOMA',
    179: 'RESTAURAR OPCIONES', 180: 'VOLUMEN DE MÚSICA', 181: 'VOLUMEN DE EFECTOS', 182: 'VOLUMEN DE VOCES', 183: 'NO', 184: 'MÁX',
    185: 'ESCRIBE EL CÓDIGO', 186: '¿ESTÁS SEGURO?', 187: '¿SEGURO DEL TODO?', 188: 'SÍ', 189: 'NO', 190: 'NO HAY MANDO',
    191: 'º', 192: 'º', 193: 'º', 194: 'º',
    196: 'TIEMPO:\nENEMIGOS DESTRUIDOS:\nPRECISIÓN:\nALIADOS SALVADOS:\nBONIFICACIONES:',
    197: '\n\nRIVAL DERROTADO:\n',
    209: 'QUEDA %d NAVE',
    211: 'HAS RECIBIDO',
    219: 'SALA DE EXPOSICIÓN', 220: 'SALA DE CONCIERTOS', 221: 'EN EL CINE',
}
GAME = {
    35: 'ABANDONAR', 37: 'ALABEO AUTO.', 38: 'NIVELADO AUTO.', 39: 'PUNTO DE MIRA', 40: 'CÁMARA LIBRE', 41: 'SUBTÍTULOS',
    42: 'CABINA', 43: 'INDICADORES', 44: 'SÍ', 45: 'NO', 46: 'OPCIONES DE JUEGO', 47: 'OPCIONES DE SONIDO', 48: '¿ESTÁS SEGURO?',
    49: 'SÍ', 50: 'NO', 51: 'VOLUMEN DE MÚSICA', 52: 'VOLUMEN DE EFECTOS', 53: 'VOLUMEN DE VOCES', 54: 'NO', 55: 'MÁX', 56: 'ESTÉREO',
    57: 'VOLVER',
}
VOICE = {546: 'NO HAY MANDO', 547: 'DEMO - PULSA START'}

# Erratas evidentes del original (bancos front y game)
ERRATAS = [
    ('EL TENIENTE KASAN MOOR HA FACILITADO', 'LA TENIENTE KASAN MOOR HA FACILITADO'), ('BARKESH', 'BARKHESH'), ('CORELIA', 'CORELLIA'),
    ('MOOR ESTA ORGANIZANDO', 'MOOR ESTÁ ORGANIZANDO'), ('CONTINUA POR', 'CONTINÚA POR'), ('DACK O WEDGE', 'DACK O WEDGE.'),
    ('SE MATARÓN', 'SE MATARON'), ('ESTRELLA DE MUERTE', 'ESTRELLA DE LA MUERTE'), ('A CONSEGUIDO', 'HA CONSEGUIDO'),
    ('SI QUE TE DETECTEN', 'SIN QUE TE DETECTEN'), ('LOS TRANQUES', 'LOS TANQUES'), ('DE GRUPO ROGUE', 'DEL GRUPO ROGUE'),
    ('TIES DE LA ESTRELLA DE LA MUERTE TE PERSEGUIRÁN', 'TIES DE LA ESTRELLA DE LA MUERTE TE PERSEGUIRÁ'),
    ('ESCÁNERS', 'ESCÁNERES'), ('AT-PTS', 'AT-PT'),
    ('se encrudece', 'se recrudece'), ('Moor, As Imperial', 'Moor, as imperial'), ('Su éxito, podría', 'Su éxito podría'),
    ('\n\n{', '\n\n*{'), ('\x91', "'"), ('\x92', "'"), ('del temido 128º Escuadrón de Interceptores', 'del temido Escuadrón 128 de Interceptores'),
]
# Acotaciones del guion que se colaron en los subtitulos
ERRATAS_VOZ = [('(EMBARAZOSO, INTENTANDO NO MOSTRAR SU EMOCION) ', ''), (' (NO ES SEGURO SI ESTO FUNCIONARA)', ''), ('ñ', 'Ñ'),
               ('¡REPITO: ¡LOS', '¡REPITO: LOS')]

# El texto de apertura usa la fuente starwars50, que un mod de idioma no puede ampliar: estos signos, que ningun texto
# de apertura usa, se redibujan como letras castellanas (assets/fonts/starwars50.bps).
APERTURA = dict(zip('áéíóúñÓ', '03(4569'))


todos = {'front': {}, 'game': {}, 'voice': {}}
def banco(nombre, propios, erratas):
    en, es, out, usadas = textos(nombre, 0), textos(nombre, 4), {}, []
    for i, (a, b) in enumerate(zip(en, es)):
        t = propios.get(i) or b
        for viejo, nuevo in erratas:
            if viejo in t:
                t = t.replace(viejo, nuevo); (viejo, nuevo) in usadas or usadas.append((viejo, nuevo))
        if nombre == 'front_TXT' and 62 <= i <= 65:
            assert not set(t) & set(APERTURA.values())
            t = ''.join(APERTURA.get(c, c) for c in t)
            assert t.isascii(), (i, [c for c in t if not c.isascii()])
        if a.count('%') != t.count('%') or [c for c in a.split('%')[1:]] and [s[:1] for s in a.split('%')[1:]] != [s[:1] for s in t.split('%')[1:]]:
            sys.exit('formato distinto en %s %d: %r %r' % (nombre, i, a, t))
        if t != a:
            todos[nombre[:-4]][i] = t
        if propios.get(i): out[str(i)] = t   # lo demas lo lee el juego de la ROM (cartridge.json)
    return out, usadas


# ---------------------------------------------------------------- glifos
at = lambda v: v - 0x80000400 + 0x1000
w32 = lambda v: struct.unpack_from('>I', ROM, at(v))[0]
h16 = lambda v: struct.unpack_from('>H', ROM, at(v))[0]


class Fuente:
    def __init__(s, id):
        o = w32(0x8009FC10 + 4 * id)
        s.n, s.cw, s.ch, s.alto = h16(o), h16(o + 2), h16(o + 4), h16(o + 6)
        s.cs = ROM[at(w32(o + 12)):][:s.n].decode('latin1')
        s.nombre = ROM[at(w32(o + 16)):][:16].split(b'\0')[0].decode()
        s.anchos = ROM[at(w32(o + 24)):][:s.n]
        s.tira = asset(s.nombre)

    def pix(s, c):
        k = s.cs.index(c); b = s.tira[12 + k * s.cw * s.ch // 2:][:s.cw * s.ch // 2]
        return [[(b[(y * s.cw + i) // 2] >> (0 if i & 1 else 4)) & 15 for i in range(s.cw)] for y in range(s.ch)]

    def ancho(s, c): return s.anchos[s.cs.index(c)]


def caja(g, u=5):
    f = [y for y, r in enumerate(g) if max(r) >= u]
    c = [i for i in range(len(g[0])) if max(r[i] for r in g) >= u]
    return f[0], f[-1], c[0], c[-1]


def apretar(g, y0, y1, n0):
    """Reescala las filas y0..y1 a n0..y1 (media por area)."""
    out = [[0] * len(g[0]) for _ in g]
    esc = (y1 - y0 + 1) / (y1 - n0 + 1)
    for y in range(n0, y1 + 1):
        a, b = y0 + (y - n0) * esc, y0 + (y - n0 + 1) * esc
        for i in range(len(g[0])):
            t = k = 0.0
            for yy in range(int(a), min(int(b) + 1, y1 + 1)):
                p = min(b, yy + 1) - max(a, yy)
                if p > 0: t += g[yy][i] * p; k += p
            out[y][i] = round(t / k) if k else 0
    # conserva el fondo por debajo (sombra)
    for y in range(y1 + 1, len(g)): out[y] = list(g[y])
    return out


def trazo(g, p0, p1, r):
    """Segmento con suavizado."""
    (x0, y0), (x1, y1) = p0, p1
    d2 = (x1 - x0) ** 2 + (y1 - y0) ** 2 or 1
    for y in range(len(g)):
        for i in range(len(g[0])):
            s = 0
            for a in range(4):
                for b in range(4):
                    px, py = i + (a + .5) / 4, y + (b + .5) / 4
                    t = max(0, min(1, ((px - x0) * (x1 - x0) + (py - y0) * (y1 - y0)) / d2))
                    s += (px - x0 - t * (x1 - x0)) ** 2 + (py - y0 - t * (y1 - y0)) ** 2 <= r * r
            g[y][i] = max(g[y][i], round(s * 15 / 16))


def girar(g):
    y0, y1, x0, x1 = caja(g, 1)
    out = [[0] * len(g[0]) for _ in g]
    for y in range(y0, y1 + 1):
        for i in range(x0, x1 + 1): out[y][i] = g[y1 - (y - y0)][x1 - (i - x0)]
    return out


def acentuar(f, c, marca):
    g = f.pix(c); y0, y1, x0, x1 = caja(g, 12)
    alto = y1 - y0 + 1
    hueco = max(2 if f.alto <= 10 else 3, round(alto * .2))          # filas para la marca, encima de la letra
    n0 = max(hueco, y0)
    g = apretar(g, y0, y1, n0)
    incl = .28 if f.nombre == 'italic35' else 0                        # fuente inclinada
    _, _, a, b = caja([r if n0 <= y <= n0 + 2 else [0] * f.cw for y, r in enumerate(g)], 8)
    cx = (a + b + 1) / 2 + incl * hueco / 2
    if f.alto <= 10:                                                   # subtitulos: a pixel, con la sombra de la fuente
        u = 2 if f.cw == 12 else 1
        i = min(int(cx), f.cw - 2 * u)
        for k in range(u): g[0][i + k] = 15
        return g
    r = max(.75, f.cw * (.075 if f.cw > 12 else .085))
    h = n0 - 1.3
    if marca == '´':
        trazo(g, (cx - h * .25, h - r * .6), (min(cx + h * .45, f.cw - r), r), r)
    else:
        m = (x1 - x0 + 1) * .36; y = h / 2
        trazo(g, (cx - m, y + r * .6), (cx - m * .3, y - r * .5), r * .85)
        trazo(g, (cx - m * .3, y - r * .5), (cx + m * .3, y + r * .5), r * .85)
        trazo(g, (cx + m * .3, y + r * .5), (min(cx + m, f.cw - r), y - r * .6), r * .85)
    return g


def ordinal(f):
    g = f.pix('O'); y0, y1, x0, x1 = caja(g, 8)
    out = [[0] * f.cw for _ in range(f.ch)]; e = 2 if f.alto > 10 else 1.6
    for y in range(int((y1 - y0 + 1) / e)):
        for i in range(int((x1 + 1) / e)):
            c = [g[y0 + int((y + a) * e)][int((i + b) * e)] for a in (.25, .75) for b in (.25, .75)]
            out[y0 + y][i] = round(sum(c) / 4)
    return out


def paquete(f, chars):
    gl = {}
    for c in sorted(chars):
        if c in f.cs: g, a = f.pix(c), f.ancho(c)
        elif c in 'ÁÉÍÓÚ': b = 'AEIOU'['ÁÉÍÓÚ'.index(c)]; g, a = acentuar(f, b, '´'), f.ancho(b)
        elif c == 'Ñ': g, a = acentuar(f, 'N', '~'), f.ancho('N')
        elif c == '¡' : g, a = girar(f.pix('!')), f.ancho('!')
        elif c == '¿':
            if '?' not in f.cs: continue
            g, a = girar(f.pix('?')), f.ancho('?')
        elif c == 'º': g, a = ordinal(f), max(3, round(f.ancho('O') * .6))
        else: sys.exit('sin glifo: %r' % c)
        gl[c] = (g, a)
    d = b'RSG1' + struct.pack('>HHI', f.cw, f.ch, len(gl))
    for c, (g, a) in gl.items():
        fl = [v for r in g for v in r]
        d += struct.pack('>IB', ord(c), a) + bytes(fl[i] << 4 | fl[i + 1] for i in range(0, len(fl), 2))
    return d, gl


# ---------------------------------------------------------------- fuente de apertura
def fuente_apertura():
    f = Fuente(3); tira = bytearray(f.tira)
    for c, hueco in APERTURA.items():
        if c in f.cs: g = f.pix(c)
        elif c == 'Ó': g = apertura_marca(f, 'O', 'Ö')
        else: g = apertura_marca(f, 'n', None)
        lim = f.ancho(hueco)
        x0, x1 = caja(g, 1)[2:]
        d = min(max(0, x1 - lim + 1), x0)                              # arrima a la izquierda lo que sobre
        g = [r[d:] + [0] * d for r in g]; x1 -= d
        assert x1 < lim, ('no cabe', c, x1, lim)
        k = f.cs.index(hueco); o = 12 + k * f.cw * f.ch // 2
        fl = [v for r in g for v in r]
        tira[o:o + len(fl) // 2] = bytes(fl[i] << 4 | fl[i + 1] for i in range(0, len(fl), 2))
    return bytes(f.tira), bytes(tira)


def apertura_marca(f, base, dieresis):
    g = f.pix(base); y0, y1, x0, x1 = caja(g); cx = (x0 + x1 + 1) / 2
    if dieresis:
        g = apretar(g, y0, y1, y0 + 8)
        trazo(g, (cx - 1.5, y0 + 4.5), (cx + 4, y0 + 1.5), 1.6)
    else:
        y = y0 - 6
        trazo(g, (cx - 7, y + 1.5), (cx - 3, y - 1), 1.6); trazo(g, (cx - 3, y - 1), (cx + 3, y + 1.5), 1.6); trazo(g, (cx + 3, y + 1.5), (cx + 7, y - 1), 1.6)
    return g


def bps(a, b):
    def num(n):
        o = bytearray()
        while True:
            v = n & 0x7F; n >>= 7
            if not n: o.append(v | 0x80); return bytes(o)
            o.append(v); n -= 1
    d = b'BPS1' + num(len(a)) + num(len(b)) + num(0)
    assert len(a) == len(b); i = 0
    while i < len(b):
        j, igual = i, a[i] == b[i]
        while j < len(b) and (a[j] == b[j]) == igual: j += 1
        d += num((j - i - 1) << 2 | (0 if igual else 1)) + (b'' if igual else b[i:j]); i = j
    d += struct.pack('<II', zlib.crc32(a), zlib.crc32(b))
    return d + struct.pack('<I', zlib.crc32(d))


# ---------------------------------------------------------------- salida
def js(p, o): p.parent.mkdir(parents=True, exist_ok=True); p.write_text(json.dumps(o, ensure_ascii=False, indent=1) + '\n', encoding='utf8', newline='\n')

front, u1 = banco('front_TXT', FRONT, ERRATAS)
game, u2 = banco('game_TXT', GAME, ERRATAS)
voice, u3 = banco('voice_TXT', VOICE, ERRATAS_VOZ)
for v, _ in ERRATAS + ERRATAS_VOZ:
    if v not in [x for x, _ in u1 + u2 + u3]: print('errata sin usar:', repr(v))
js(OUT / 'mod.json', {'game_id': 'rs64', 'id': 'lang-es', 'display_name': 'Castellano', 'description': 'Textos, subtítulos y menús en castellano.',
                      'version': '1.0.0', 'authors': ['LoKuS'], 'minimum_recomp_version': '0.0.0'})
js(OUT / 'lang/language.json', {'code': 'es', 'name': 'ESPAÑOL'})
js(OUT / 'lang/front.json', front); js(OUT / 'lang/game.json', game); js(OUT / 'lang/voice.json', voice)
orden = lambda l, u: [list(x) for x in l if x in u]
js(OUT / 'lang/cartridge.json', {'language': 4, 'replace': {'front': orden(ERRATAS, u1), 'game': orden(ERRATAS, u2), 'voice': orden(ERRATAS_VOZ, u3)}, 'crawl': APERTURA})
js(OUT / 'lang/menu.json', {'language': 'IDIOMA', 'mods.by': 'DE', 'mods.enabled': 'ACTIVADO', 'mods.failed': 'ERROR', 'mods.folder': 'ABRIR CARPETA DE MODS',
    'mods.license': 'LICENCIA', 'mods.none': 'NO HAY MODS INSTALADOS', 'mods.of': 'DE', 'mods.off': 'NO', 'mods.on': 'SÍ', 'mods.priority': 'PRIORIDAD',
    'mods.restart': 'HAY QUE REINICIAR', 'mods.settings': 'OPCIONES', 'mods.title': 'MODS', 'quit_desktop': 'SALIR AL ESCRITORIO'})
chars = {c for t in todos.values() for s in t.values() for c in s if ord(c) > 127} | set('ÁÉÍÓÚÑ¡¿º')
(OUT / 'lang/glyphs').mkdir(parents=True, exist_ok=True)
hoja = {}
for id in (0, 1, 2, 4, 8, 10, 11):
    f = Fuente(id); d, gl = paquete(f, chars)
    (OUT / 'lang/glyphs' / (f.nombre + '.bin')).write_bytes(d); hoja[f.nombre] = (f, gl)
a, b = fuente_apertura()
(OUT / 'assets/fonts').mkdir(parents=True, exist_ok=True)
(OUT / 'assets/fonts/starwars50.bps').write_bytes(bps(a, b))
print('front', len(front), 'game', len(game), 'voice', len(voice), 'glifos', ''.join(sorted(chars)))

if len(sys.argv) > 4:                                                  # hoja de control
    from PIL import Image
    im = Image.new('L', (900, 620), 50); y = 4
    def pega(g, X, Y, e):
        for yy, r in enumerate(g):
            for i, v in enumerate(r):
                im.paste(v * 17, (X + i * e, Y + yy * e, X + i * e + e, Y + yy * e + e))
    for n, (f, gl) in hoja.items():
        e = 2 if f.cw > 12 else 4; X = 4
        for c in 'AEION' : pega(f.pix(c), X, y, e); X += f.cw * e + 4
        for c, (g, _) in gl.items(): pega(g, X, y, e); X += f.cw * e + 4
        y += f.ch * e + 4
    f = Fuente(3); f.tira = b; X = 4
    for c in 'nO' + '03(4569': pega(f.pix(c), X, y, 1); X += 68
    im.save(sys.argv[4])
