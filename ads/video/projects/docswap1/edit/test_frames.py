import sys, importlib.util
sys.argv=["render.py","0","0","/dev/null"]
spec=importlib.util.spec_from_file_location("R","edit/render.py")
src=open("edit/render.py").read().split("src = Reader(")[0]
ns={}; exec(compile(src,"render.py","exec"),ns)
import numpy as np, cv2
frames=[int(x) for x in sys.argv_frames] if False else None
