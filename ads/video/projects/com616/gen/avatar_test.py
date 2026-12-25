"""Price/quality test of a Kie avatar model on a 5 s piece: python gen/avatar_test.py <model> <out.mp4>"""
import os, sys, json, time, requests
sys.path.insert(0, "../../scripts"); import kie
PROMPT = ("A male podiatrist in a white lab coat, alone in the frame, talks warmly and naturally to the camera in English, like he is explaining to a patient; "
          "natural blinking, small natural head nods, relaxed shoulders, mouth clearly forming every word; the flat green screen background stays plain, even green and unchanged; "
          "static camera, no zoom, no captions, no subtitles, no on-screen text.")
img = kie.upload("gen/doc/D1_key_1080.jpg", "comfortwear/com616"); aud = kie.upload("gen/doc/test5.mp3", "comfortwear/com616")
tid = kie.create(sys.argv[1], {"image_url": img, "audio_url": aud, "prompt": PROMPT}); print("task", tid, flush=True)
while True:
    st, res = kie.status(tid)
    if st == "success": open(sys.argv[2], "wb").write(requests.get(res[0][0], timeout=600).content); print("done credits", res[1]); break
    if st == "fail": print("FAIL", res); break
    time.sleep(10)
