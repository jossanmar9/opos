import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from build_data import build
def on_pre_build(config,**kwargs):build(Path(config.docs_dir)/'entrenament/data')
