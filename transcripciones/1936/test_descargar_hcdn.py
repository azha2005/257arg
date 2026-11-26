"""Comprueba sin red que un bloqueo detiene el lote y también una reanudación."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

import descargar_hcdn as descarga

class RespetoBloqueos(unittest.TestCase):
    def comprobar(self,codigo):
        with tempfile.TemporaryDirectory() as tmp:
            base=Path(tmp)
            (base/'expedientes_hcdn').mkdir()
            (base/'sondeo_raw.txt').write_text('1-d-1936 200 10\n2-d-1936 200 10\n',encoding='utf-8')
            respuesta=MagicMock()
            respuesta.status_code=codigo
            respuesta.headers={'Retry-After':'120'}
            respuesta.__enter__.return_value=respuesta
            sesion=MagicMock()
            sesion.get.return_value=respuesta
            with patch.multiple(descarga,BASE=base,JOURNAL=base/'registro.jsonl',ESTADO=base/'estado.json'), \
                 patch.object(descarga.requests,'Session',return_value=sesion), \
                 patch.object(descarga.time,'sleep'), \
                 patch.object(sys,'argv',['descarga','--max-pedidos','20']):
                descarga.main()
                self.assertEqual(sesion.get.call_count,1,'El segundo expediente no debe solicitarse tras bloqueo.')
                self.assertTrue(json.loads((base/'estado.json').read_text())['pausado'])
                log=json.loads((base/'registro.jsonl').read_text())
                self.assertEqual(log['http_status'],codigo)
                self.assertEqual(log['retry_after'],'120')
                descarga.main()
                self.assertEqual(sesion.get.call_count,1,'Reejecutar no debe eludir la pausa persistente.')
                self.assertFalse(list((base/'expedientes_hcdn').glob('*.pdf')))

    def test_403_detiene_y_no_reintenta(self):
        self.comprobar(403)

    def test_429_con_retry_after_detiene_y_no_reintenta(self):
        self.comprobar(429)

if __name__=='__main__':
    unittest.main()
