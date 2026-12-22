"""Face box per frame for every full-frame lip-sync shot (MediaPipe BlazeFace on the original, every 3rd frame, interpolated).
render450.py pastes the Spanish lip clip only inside a feathered ellipse around this box (the first version used the area where the
lip clip differed from the original; on 9 shots that grew to the whole frame and pasted the lip clip's own English captions).
    python faceboxes.py -> ho3/build/lip/faceboxes.json  {job: {frame: [x0,y0,x1,y1]}}"""
import json, numpy as np, cv2, mediapipe as mp
from mediapipe.tasks import python as mpt
from mediapipe.tasks.python import vision
det = vision.FaceDetector.create_from_options(vision.FaceDetectorOptions(base_options=mpt.BaseOptions(model_asset_path="/tmp/claude-0/s/075968950316/scratchpad/blaze.tflite"), min_detection_confidence=0.4))
J = [j for j in json.load(open("ho3/build/lip_jobs.json")) if not j["crop"]]
c = cv2.VideoCapture("ho3/reference/ORIGINAL_EN.mp4"); out = {}
for j in J:
    pts = {}
    c.set(cv2.CAP_PROP_POS_FRAMES, j["f0"])
    for f in range(j["f0"], j["f1"] + 1):
        fr = c.read()[1]
        if (f - j["f0"]) % 3: continue
        sm = cv2.resize(fr, (540, 960)); r = det.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(sm, cv2.COLOR_BGR2RGB)))
        if r.detections:
            b = max(r.detections, key=lambda d: d.bounding_box.width * d.bounding_box.height).bounding_box
            pts[f] = [2 * b.origin_x, 2 * b.origin_y, 2 * (b.origin_x + b.width), 2 * (b.origin_y + b.height)]
    ks = sorted(pts); box = {}
    for f in range(j["f0"], j["f1"] + 1):
        if not ks: break
        a = max([k for k in ks if k <= f], default=ks[0]); b = min([k for k in ks if k >= f], default=ks[-1])
        t = 0 if a == b else (f - a) / (b - a); box[f] = [round(pts[a][q] * (1 - t) + pts[b][q] * t) for q in range(4)]
    out[j["id"]] = box; print(j["id"], len(ks), "detections", box.get(j["f0"]))
json.dump(out, open("ho3/build/lip/faceboxes.json", "w"))
