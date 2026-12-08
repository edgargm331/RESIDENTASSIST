# patch_orl_v1.16.py — ORL Assist v1.16: botón «Estudiar este tema» hacia Resident Study v1.0 (RAStudyLink 1.0, 93 pruebas)
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _study_link_a import apply  # noqa: E402

if __name__ == "__main__":
    apply('orl', 'ORL Assist', '1.15', '1.16', 90, 93, 4, 'Epistaxis posterior', 'epistaxis-anterior-posterior')
