"""Atlas presidencial 1916 (electores, 2 de abril): dibujo de la serie 1922/1928/1930, argumento «1916p» del constructor de entreguerras."""
import runpy,sys
from pathlib import Path
p=Path(__file__).resolve().parents[2]/"transcripciones/entreguerras/construir.py"
sys.path.insert(0,str(p.parent));sys.argv=[str(p),"1916p"];runpy.run_path(str(p),run_name="__main__")
