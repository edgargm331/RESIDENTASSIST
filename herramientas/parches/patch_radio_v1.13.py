# patch_radio_v1.13.py — Radio Assist v1.13: botón «Estudiar este tema» hacia Resident Study v1.0 (RAStudyLink 1.0, 74 pruebas)
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _study_link_a import apply  # noqa: E402

if __name__ == "__main__":
    apply('radio', 'Radio Assist', '1.12', '1.13', 71, 74, 4, 'Ultrasonido FAST', 'ultrasonido-fast-efast-urgencias')
