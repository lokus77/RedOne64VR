// Añade "es" a las etiquetas de los menus que trae el recomp. Uso: node etiquetas_menu.mjs <carpeta mods>
import fs from 'node:fs';
const ES = {
 'CONTROLLER SETTINGS':'OPCIONES DE CONTROL','CONTROLS':'CONTROLES','MOUSE SENSITIVITY':'SENSIBILIDAD DEL RATÓN','LOW':'BAJA','HIGH':'ALTA',
 'MOUSE SMOOTHING':'SUAVIZADO DEL RATÓN','NONE':'NINGUNA','DEAD ZONE':'ZONA MUERTA','LARGE':'GRANDE','RUMBLE':'VIBRACIÓN','RESET TO DEFAULTS':'VALORES POR DEFECTO','BINDINGS':'ASIGNACIÓN',
 'DISPLAY SETTINGS':'OPCIONES DE IMAGEN','RESOLUTION':'RESOLUCIÓN','WIDESCREEN':'PANORÁMICO','FULLSCREEN':'PANTALLA COMPLETA','ANTI-ALIASING':'ANTIALIASING','OFF':'NO','CUSTOM':'PROPIO',
 'DRAW DISTANCE':'DISTANCIA DE VISIÓN','RAY TRACING':'TRAZADO DE RAYOS','ADVANCED':'AVANZADO','LIGHTS':'LUCES','SHADOWS':'SOMBRAS','SOFT SHADOWS':'SOMBRAS SUAVES','LIGHT SHAFTS':'HACES DE LUZ',
 'AMBIENT OCCLUSION':'OCLUSIÓN AMBIENTAL','BOUNCE LIGHT':'LUZ INDIRECTA','REFLECTIONS':'REFLEJOS','RESTART REQUIRED':'HAY QUE REINICIAR','RENDERER BACKEND':'MOTOR GRÁFICO',
 'FRAME INTERPOLATION':'INTERPOLACIÓN','TARGET FPS':'FPS OBJETIVO','DISPLAY':'PANTALLA','HUD TO EDGES':'HUD A LOS BORDES','FULL':'TOTAL','LEGACY TERRAIN':'TERRENO ORIGINAL',
 'CUTSCENE DRAW DISTANCE':'VISIÓN ORIGINAL EN VÍDEOS','VR MODE':'MODO VR','TEXTURE FILTER':'FILTRO DE TEXTURAS','BILINEAR':'BILINEAL','3-POINT':'3 PUNTOS','UPSCALE FILTER':'FILTRO DE ESCALADO',
 'NEAREST':'MÁS CERCANO','LINEAR':'LINEAL','AA PIXEL':'PÍXEL AA' };
const tr = (en) => { const m = en.match(/^(.*): (ON|OFF)$/); return m ? (ES[m[1]] && `${ES[m[1]]}: ${m[2]==='ON'?'SÍ':'NO'}`) : ES[en]; };
for (const mod of ['controls-menu','display-settings','quit-prompt','gyro-toggle','multiplayer-native']) {
  const f = `${process.argv[2]}/${mod}/roguesq_menu.json`; let s = fs.readFileSync(f,'utf8'), n = 0;
  s = s.replace(/\{([^{}]*"en": *"([^"]*)"[^{}]*?)(\s*)\}/g, (all, body, en, sp) => {
    if (/"es":/.test(body)) return all;
    const t = tr(en); if (!t) { console.log('SIN TRADUCIR', mod, en); return all; }
    n++; return `{${body}, "es": "${t}"${sp}}`; });
  if (mod==='quit-prompt') s = s.replace('"label": "QUIT", "confirm": "QUIT THE GAME?"', () => { n+=2; return '"label": { "en": "QUIT", "es": "SALIR" }, "confirm": { "en": "QUIT THE GAME?", "es": "¿SALIR DEL JUEGO?" }'; });
  if (mod==='gyro-toggle') s = s.replace(/"(label_o\w+)": ("GYRO STEERING(:?) +(ON|OFF)")/g, (a,k,en,c,v) => { n++; return `"${k}": { "en": ${en}, "es": "GIROSCOPIO${c} ${v==='ON'?'SÍ':'NO'}" }`; });
  if (mod==='multiplayer-native') for (const [en,es] of Object.entries({'MULTIPLAYER':'MULTIJUGADOR','JOIN GAME':'UNIRSE A PARTIDA','HOST SETTINGS':'OPCIONES DE ANFITRIÓN'}))
    s = s.replace(new RegExp(`"(label|title)": "${en}"`,'g'), (a,k) => { n++; return `"${k}": { "en": "${en}", "es": "${es}" }`; });
  JSON.parse(s); fs.writeFileSync(f, s); console.log(mod, n);
}
