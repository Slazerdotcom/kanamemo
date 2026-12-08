# Kana Memo para Android

Memorama de hiragana y katakana empaquetado como app de Android que funciona sin internet.

## Cómo obtener el APK

1. Crea un repositorio nuevo y público en GitHub.
2. Sube todo el contenido de esta carpeta (en el repositorio, "Add file" > "Upload files"). Incluye la carpeta oculta `.github`. Si no se sube, usa "Add file" > "Create new file", escribe `.github/workflows/build.yml` como nombre y pega el contenido de ese archivo.
3. Abre la pestaña "Actions". El flujo "Compilar APK" empieza solo y tarda unos 5 a 10 minutos. Si no arranca, entra en él y pulsa "Run workflow".
4. Cuando termine en verde, ve a la sección "Releases" del repositorio, abre "Kana Memo" y descarga `kana-memo.apk` desde el móvil.
5. Ábrelo y permite instalar apps desde esa fuente cuando Android lo pida.

## Archivos

- `src/index.html`: el juego.
- `scripts/prepare-www.mjs`: copia el juego y las tipografías dentro de la app.
- `scripts/make_icons.py`: genera el icono (ya están generados en `icons/`).
- `.github/workflows/build.yml`: compila el APK en GitHub.
