"""Download the three English originals (task SPANISH3) into <project>/reference/ORIGINAL_EN.mp4."""
import sys
from pathlib import Path
R = Path(__file__).resolve().parent
sys.path.insert(0, str(R.parents[1] / "scripts"))
import library_pull as L
IDS = {"com454_ho3": "12SoEDm0XyRua8Z9BLgEbrx3DcOWPrsuu", "seniors": "1XGMxRIqpfAbr2O64b7KUZDX7mqYYXGgN", "traveling": "1qvrv9NY2iF9CWu0_rdlp7iOHpBZCLfMB"}
for k, fid in IDS.items():
    print(k, L.download(fid, R / k / "reference" / "ORIGINAL_EN.mp4", None), flush=True)
