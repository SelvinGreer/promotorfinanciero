#!/bin/bash
SUB=NO
if [ -f /tmp/pfpasos/cambio ]; then
  grep -qx '.respaldos/' .gitignore 2>/dev/null || echo '.respaldos/' >> .gitignore
  git add index.html .gitignore
  git commit -qm "Como trabajamos: los pasos se quedan y un hilo rojo los une al bajar; Requisitos: las dos tarjetas con las mismas medidas, mas anchas

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" || true
  if git push -q; then SUB=OK; else SUB=FALLO; fi
fi
echo "RESULTADO pasos archivo $(grep -c PASOS_HILO_V1 index.html) subido $SUB (la pagina se actualiza en 1 o 2 minutos)"
