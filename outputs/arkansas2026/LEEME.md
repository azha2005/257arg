# Arkansas, elección general del 3 de noviembre de 2026

`arkansas_2026_precintos.csv` contiene una fila por FIPS de condado e ID de precinto de Tally ENR. Corte v229 del 14 de noviembre de 2026, 01:57:16 UTC, marcado como no certificado por el portal. Los IDs son propios del proveedor.

Fuente: [Secretaría de Estado de Arkansas](https://www.sos.arkansas.gov/elections/research/election-results/). Identificador de elección `11b07106-031e-4d7c-911a-d01fb473d6dd`.

- [Catálogo de condados y precintos](https://enr-results-api.totalresults.com/Election/GetElectionInfo?cId=arkansas&electionID=11b07106-031e-4d7c-911a-d01fb473d6dd).
- [Catálogo de cargos y candidatos](https://enr-results-api.totalresults.com/Contest/GetContestSearchList?cId=arkansas&electionID=11b07106-031e-4d7c-911a-d01fb473d6dd).
- [Gobernador por precinto en Franklin](https://enr-results-api.totalresults.com/Contest/GetContestResults?cId=arkansas&electionID=11b07106-031e-4d7c-911a-d01fb473d6dd&contestType=Statewide&locationID=05047).
- [Senado federal por precinto en Franklin](https://enr-results-api.totalresults.com/Contest/GetContestResults?cId=arkansas&electionID=11b07106-031e-4d7c-911a-d01fb473d6dd&contestType=Federal&locationID=05047).
- [Boletas emitidas por precinto en Franklin](https://enr-results-api.totalresults.com/Turnout/GetTurnout?cId=arkansas&electionID=11b07106-031e-4d7c-911a-d01fb473d6dd&locationID=05047).

Se sustituye `locationID` por el FIPS de cada condado. Las tres consultas coinciden con el catálogo en los 2.768 precintos de los 75 condados. Las seis candidaturas cierran por condado y para el estado. Las 894.896 boletas emitidas también cierran a ambos niveles. Las columnas `*_no_valid_vote` se calculan como boletas emitidas menos votos a los tres candidatos de ese cargo.

Los resultados son totales por precinto. Para el cruce Shelby con Cotton o Shoffner, la suma de los mínimos por precinto `max(0, shelby − wadlin − senate_no_valid_vote)` da 31.923 para todo Arkansas y 1.854 para Franklin County.

## Sankey

`estimar.py` reutiliza la regresión ecológica RxC de `transferencias/rxc_calvo.py` (Calvo). La unidad es el precinto y el denominador son las boletas emitidas. Se estima una matriz común con ponderación por boletas y otra con igual peso para cada precinto con votantes. Las dos matrices se ajustan por separado a los márgenes observados de cada precinto mediante ajuste biproporcional. Franklin se calcula sumando sus precintos a partir de la misma matriz inicial estatal.

`flujos.json` incluye ambas estimaciones con decimales, más los mínimos y máximos por celda compatibles con los márgenes. Los porcentajes se calculan sobre el total de la opción de origen. Los límites son aritméticos, no intervalos de confianza. Los dos modelos suponen una matriz de transición común antes de ajustar los márgenes y no validan la asignación con boletas individuales. El visor redondea los flujos estimados de manera independiente para mostrarlos.

Para repetir la estimación, ejecutar `python outputs/arkansas2026/estimar.py` desde el proyecto.
