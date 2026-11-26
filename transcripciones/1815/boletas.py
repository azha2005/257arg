"""Boletas de la Junta Electoral del 22 de agosto de 1815 (Sesiones de la Junta Electoral, DHA t. VIII, 1917, pp. 25-29).

Cada elector nombró a siete personas en una sola votación. Transcripto a ojo sobre el escaneo de Internet Archive
(sesionesdelajunt00buen, PDF pp. 95-98). Escribe boletas_1815.csv y regulacion_1815.csv, y exige que la cuenta de
las boletas dé exactamente la regulación impresa por el escribano.
"""
import csv
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ZAV, MED, SAE, PAS, ROD = 'Diego Estanislao Zavaleta', 'Pedro Medrano', 'Antonio Sáenz', 'Juan José Paso', 'Cayetano Rodríguez'
DAR, ANC, GAS, CRU, DIA = 'José Darregueyra', 'Tomás Manuel de Anchorena', 'Esteban Agustín Gascón', 'Francisco Fernández Cruz', 'José Díaz Vélez'
ACH, CHO, LEY, CAS = 'Eduardo Ramón Anchoris', 'Luis José Chorroarín', 'Julián de Leyva', 'Alejo Castex'

B = {   # en el orden en que votaron
    'José Darregueyra': [ZAV, MED, SAE, PAS, ROD, 'Manuel Maza', CRU],
    'Marcelino Legorburu': [MED, PAS, DAR, ANC, SAE, ROD, CRU],
    'Eduardo Ramón Anchoris': [ANC, MED, SAE, DIA, 'Ignacio Grela', CRU, PAS],
    'Ramón Olavarrieta': [ZAV, DAR, MED, ANC, SAE, 'Julián Segundo de Agüero', ACH],
    'José Eusebio Arévalo': [CHO, ZAV, GAS, DAR, 'Isidro Guerra', 'Manuel Antonio Castro', MED],
    'Manuel José de Warnes': [CHO, GAS, PAS, ANC, 'Domingo Zapiola', DAR, DIA],
    'León Ortiz de Rozas': [GAS, PAS, ZAV, ROD, CRU, 'Manuel Maza', SAE],
    'Manuel Antonio Vicenter': ['Mariano Andrade', 'José García', 'Juan José Dupuy', MED, 'Mariano Zavaleta', 'Vicente Anastasio Echevarría', CAS],
    'Antonio Sáenz': [MED, DAR, PAS, ACH, DIA, 'Ignacio Grela', CRU],
    'Luis José Chorroarín': [PAS, GAS, SAE, ACH, ROD, DIA, 'Martín Rodríguez'],
    'Pedro Medrano': [LEY, GAS, PAS, DAR, ANC, CAS, 'José de Moldes'],
    'Domingo González Gorostizu': ['Juan Nepomuceno de Sola', 'Mariano Zavaleta', 'Julián Perdriel', 'Isidro Guerra', 'Ignacio Grela', LEY, GAS],
    'Miguel García': [MED, DAR, ANC, ACH, CHO, DIA, ROD],
    'Diego Estanislao Zavaleta': [PAS, DAR, ROD, CRU, ANC, DIA, 'Miguel Villegas'],
    'Juan José Anchorena': [CHO, GAS, ZAV, MED, SAE, PAS, CAS],
    'Juan José Dupuy': [MED, GAS, ZAV, 'Mariano Andrade', 'Manuel Antonio Castro', 'Manuel Obligado', 'José Rondeau'],
    'Francisco Ramos Mexía': [ZAV, CHO, ACH, ROD, LEY, DIA, CRU],
    'Luciano Montes de Oca': [ZAV, CAS, PAS, 'Marcos Balcarce', MED, DIA, SAE],
    'Francisco Belgrano': [MED, DAR, PAS, SAE, ANC, CRU, ROD],
    'Esteban Agustín Gascón': [LEY, PAS, MED, ANC, CHO, ZAV, ROD],
    'Felipe Arana': [GAS, MED, ACH, ANC, PAS, 'Miguel Villegas', SAE],
    'Marcelino Herrera': [GAS, CHO, MED, 'Vicente Anastasio Echevarría', DAR, ROD, PAS],
    'Mariano Tagle': [PAS, MED, SAE, DAR, ACH, CRU, ROD],
}
NOTA = {('Antonio Sáenz', ACH): 'impreso «Eduardo Ramón Anchorena»; la regulación lo cuenta como Anchoris',
        ('Juan José Dupuy', MED): 'el acta lo llama «Juan José Puy»'}
# Regulación del escribano (p. 28-29)
REG = {ZAV: 9, MED: 16, SAE: 11, PAS: 16, ROD: 11, 'Manuel Maza': 2, CRU: 9, DAR: 11, ANC: 10, DIA: 8, 'Ignacio Grela': 3,
       LEY: 4, GAS: 10, CAS: 4, 'José de Moldes': 1, 'Juan Nepomuceno de Sola': 1, 'Mariano Zavaleta': 2, 'Julián Perdriel': 1,
       'Isidro Guerra': 2, ACH: 7, CHO: 7, 'Miguel Villegas': 2, 'Mariano Andrade': 2, 'Manuel Antonio Castro': 2, 'Manuel Obligado': 1,
       'José Rondeau': 1, 'Marcos Balcarce': 1, 'Vicente Anastasio Echevarría': 2, 'Julián Segundo de Agüero': 1, 'Domingo Zapiola': 1,
       'José García': 1, 'Juan José Dupuy': 1, 'Martín Rodríguez': 1}
ELECTOS = [MED, PAS, SAE, ROD, DAR, ANC, GAS]

assert len(B) == 23
for e, vs in B.items():
    assert len(vs) == 7 and len(set(vs)) == 7, e
cuenta = Counter(v for vs in B.values() for v in vs)
assert cuenta == Counter(REG), {k: (cuenta.get(k), REG.get(k)) for k in set(cuenta) | set(REG) if cuenta.get(k) != REG.get(k)}
assert sorted(REG, key=lambda k: -REG[k])[:7] == sorted(ELECTOS, key=lambda k: -REG[k])

with open(HERE / 'boletas_1815.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['orden', 'elector', 'votado', 'nota'])
    for i, (e, vs) in enumerate(B.items(), 1):
        for v in vs:
            w.writerow([i, e, v, NOTA.get((e, v), '')])
with open(HERE / 'regulacion_1815.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['votado', 'votos', 'electo'])
    for k, v in sorted(REG.items(), key=lambda x: -x[1]):
        w.writerow([k, v, 'si' if k in ELECTOS else 'no'])
print('boletas', sum(cuenta.values()), 'nombres', len(REG), 'cierra con la regulación impresa')
