import sys
from pathlib import Path

# Thêm project root vào sys.path để pytest tìm được ai_core, config, v.v.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
