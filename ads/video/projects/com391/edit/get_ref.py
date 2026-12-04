"""Download the English originals (Drive folder "Disney with Plantar Fasciitis") into reference/."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
import library_pull as L
IDS = {"H1": "1vgdng5YjGqxQQhSTPwj2I5OKK-2bWtr_", "H2": "1-0kTIPOmrP2T4-p4XblY3GahdnBDRPSa", "H3": "1KR9UMRxkDppM_l2tx2XQvo9w4T4Hd7U_"}
for h, fid in IDS.items():
    print(h, L.download(fid, Path(__file__).resolve().parents[1] / "reference" / f"COM320_{h}_EN.mp4", None), flush=True)
