// Copia la página a www/ y deja las tipografías dentro de la app para que funcione sin internet.
import { cpSync, mkdirSync, readFileSync, writeFileSync, existsSync, rmSync } from 'node:fs';

rmSync('www', { recursive: true, force: true });
mkdirSync('www/fonts/files', { recursive: true });
cpSync('src/index.html', 'www/index.html');

const fuentes = [
  ['klee-one', [600]],
  ['zen-maru-gothic', [700]],
  ['figtree', [400, 600, 700]],
  ['shippori-mincho', [700, 800]],
];

let css = '';
let archivos = 0;
for (const [paquete, pesos] of fuentes) {
  const base = `node_modules/@fontsource/${paquete}`;
  for (const peso of pesos) {
    const ruta = `${base}/${peso}.css`;
    if (!existsSync(ruta)) throw new Error(`Falta ${ruta}`);
    let texto = readFileSync(ruta, 'utf8');
    // Solo woff2: lo admite cualquier WebView moderno.
    texto = texto.replace(/,\s*url\([^)]*\.woff\)\s*format\(['"]woff['"]\)/g, '');
    for (const m of texto.matchAll(/url\(['"]?\.\/files\/([^'")]+\.woff2)['"]?\)/g)) {
      const origen = `${base}/files/${m[1]}`;
      if (!existsSync(origen)) throw new Error(`Falta ${origen}`);
      cpSync(origen, `www/fonts/files/${m[1]}`);
      archivos++;
    }
    css += texto + '\n';
  }
}
writeFileSync('www/fonts/fonts.css', css);
console.log(`Listo: ${archivos} archivos de tipografía copiados.`);
