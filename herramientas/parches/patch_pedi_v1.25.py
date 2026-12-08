# patch_pedi_v1.25.py — Pedi Assist v1.25: botón «Estudiar este tema» hacia Resident Study v1.0 (RAStudyLink 1.0, 87 pruebas)
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _study_link_a import apply  # noqa: E402

if __name__ == "__main__":
    apply('pedi', 'Pedi Assist', '1.24', '1.25', 84, 87, 12, 'Bronquiolitis aguda', 'bronquiolitis-aguda')
