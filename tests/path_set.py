import sys
from pathlib import Path

def setup_path():
    ROOT_DIR = str(Path(__file__).parent.parent)
    sys.path.append(ROOT_DIR)
    print(f"[当前工作路径] -> {ROOT_DIR}")