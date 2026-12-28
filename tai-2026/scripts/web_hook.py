"""Genera los datos al construir MkDocs; no se versiona el JSON derivado."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from build_web import build
def on_pre_build(config, **kwargs):
    build(Path(config.docs_dir)/'practica/data')
