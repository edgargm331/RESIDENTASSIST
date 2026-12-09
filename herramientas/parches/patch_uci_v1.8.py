# patch_uci_v1.8.py — UCI Assist v1.8: botón «Estudiar este tema» hacia Resident Study v1.0 (RAStudyLink 1.0, 92 pruebas)
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _study_link_a import apply  # noqa: E402

if __name__ == "__main__":
    apply('uci', 'UCI Assist', '1.7', '1.8', 89, 92, 4, 'Vasopresores en choque', 'vasopresores-inotropicos-choque')
