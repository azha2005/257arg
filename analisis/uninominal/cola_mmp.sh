#!/bin/sh
# MMP aleman (13-nov-2026): 120 distritos (reparto.csv c120_mmp), cuatro modos, limites libres y por circuitos;
# max. 4 procesos (prioridad baja dentro de distritar.py)
PY="/c/Users/JC/Desktop/Escritorio 26/mosaic_python-main/.venv/Scripts/python.exe"
export UNI_PLAN=plan_mmp120
c() { "$PY" distritar.py --reparto c120_mmp --tol 0.02 "$@"; }
c --modo neutral --iter 3000 --workers 4 > plan_mmp120_neutral_log.txt 2>&1
c --modo proporcional --iter 4000 --workers 4 > plan_mmp120_proporcional_log.txt 2>&1
c --modo peronista --iter 4000 --workers 2 > plan_mmp120_peronista_log.txt 2>&1 &
c --modo lla --iter 4000 --workers 2 > plan_mmp120_lla_log.txt 2>&1 &
wait
for par in "neutral proporcional" "peronista lla"; do
  for m in $par; do c --modo $m --circuitos --iter 30000 --workers 2 > plan_mmp120_${m}_circ_log.txt 2>&1 & done
  wait
done
echo listo
