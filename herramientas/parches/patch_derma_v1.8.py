# patch_derma_v1.8.py — Derma Assist v1.8: botón «Estudiar este tema» hacia Resident Study v1.0 (RAStudyLink 1.0, 93 pruebas)
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _study_link_a import apply  # noqa: E402

if __name__ == "__main__":
    apply('derma', 'Derma Assist', '1.7', '1.8', 90, 93, 4, 'Urticaria y angioedema', 'urticaria-angioedema-dermatologia')
