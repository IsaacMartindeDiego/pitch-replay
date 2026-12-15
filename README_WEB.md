# Pitch Replay Web — V1
Copia `web/` y `scripts/export_web.py` en la raíz de tu fork. La demo incluida es sintética y está identificada como tal. No requiere backend.

## Local
Node.js 22 recomendado. `cd web && npm install && npm run dev`. Abre http://localhost:3000. Comprueba también `npm run build`.

## Datos reales
Desde la raíz del fork, usando el entorno Python original, ejecuta el importador documentado por el proyecto (comprueba primero `pitch-replay import metrica --help`). Ejemplo: `uv run pitch-replay import metrica --match-id 1 --start 0 --end 60 -o build/open`.
Instala pandas y pyarrow en ese entorno si faltan: `uv pip install pandas pyarrow`.
Ejecuta `uv run python scripts/export_web.py build/open --origin center --label 'Metrica Sports - partido 1'`. Usa `--origin corner` si las coordenadas empiezan en una esquina; verifica rangos, dimensiones y roles impresos por el exportador. El visor espera roles home, away, ball, referee. Ajusta el mapeo si el origen usa otros nombres. No se incluyen datos reales ni se ha verificado el importador contra el repositorio en esta sesión.

## Vercel
Sube los archivos al fork. Importa el repositorio en Vercel, selecciona Root Directory `web`, Framework Next.js y deja los comandos predeterminados. Deploy. Los datos en public son públicos: no incluyas tracking privado sin autorización.

## Alcance
Reproducción, pausa, reinicio, velocidad, selección y trayectoria de 10 segundos. No incluye detección de vídeo, estadísticas avanzadas ni mapas de calor. No se ha ejecutado npm build en el entorno de creación (sin acceso a GitHub/registro npm). Conserva la licencia del repositorio original.
