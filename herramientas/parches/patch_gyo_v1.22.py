# patch_gyo_v1.22.py — GyO Assist v1.22: botón «Estudiar este tema» hacia Resident Study v1.0 (RAStudyLink 1.0, 85 pruebas)
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _study_link_a import apply  # noqa: E402

if __name__ == "__main__":
    apply('gyo', 'GyO Assist', '1.21', '1.22', 82, 85, 12, 'Hemorragia obstétrica posparto', 'hemorragia-obstetrica-posparto')
