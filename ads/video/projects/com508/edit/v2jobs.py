"""COM508 v2 (user notes on the review platform, 2026-12-15; remark table: edit/remarks_v2.md).
Keyframes and clips for the re-made shots, all on Kie (Revana balance $0.05, cannot pay for the job).
python edit/v2jobs.py -> gen/jobs_v2_kf.json, gen/jobs_v2_vid.json
then: python ../../scripts/kie.py jobs gen/jobs_v2_kf.json gen --force --only ...  (keyframes), then the clips."""
import importlib.util, json
from pathlib import Path
E = Path(__file__).resolve().parent; P = E.parent
sp = importlib.util.spec_from_file_location("s", E / "scenes508.py"); s = importlib.util.module_from_spec(sp); sp.loader.exec_module(s)
GPF = str((P / "../../../brands/comfortwear/reference/shoe_grey_pink.png").resolve())
R = {"cs_jen": "gen/cs_jen.jpg", "cs_sarah": "gen/cs_sarah.jpg", "prop_shoes": "gen/prop_shoes.jpg", "GP": GPF}
HK = "The only lettering anywhere is the word HOKA on the running shoe; no other text, no captions, no watermarks. "
GUIDE = ("a friendly theme-park tour guide (a cheerful young man in a plain teal polo shirt, khaki shorts, a plain teal cap, a blank white name badge with no writing) "
         "holding a small black handheld microphone")
KF = [
 # H2 note (t 2.4): "This hook scene is like repeating. You should have the Disney tour guide hold the mic to the women" -> two different shots, the guide holds the mic
 ("K_h2_ask", ["cs_jen", "cs_sarah"], s.NOTEXT,
  "Medium-wide shot on " + s.PARK + s.JEN + " on the LEFT and " + s.SARAH + " in the MIDDLE sit side by side on a green park bench, whole bodies and all four shoes visible; "
  "standing at the RIGHT of the frame, half turned toward them, " + GUIDE + " holds the microphone out toward Jen. Both women look at the guide with friendly, amused faces."),
 ("K_h2_mic", ["cs_jen", "cs_sarah", "@K_h2_ask"], s.NOTEXT,
  "Same bench, avenue and light as the reference picture; the camera is now closer, just behind the tour guide's right shoulder (his teal polo sleeve and cap edge soft in the near foreground on the right). "
  "Medium shot of Jen (LEFT) and Sarah (RIGHT) on the bench from the knees up; the guide's hand holds the small black microphone out toward Sarah, who laughs and starts to answer while Jen smiles beside her."),
 # H1 12.7 "This scene looks really zoomed in" -> the ice-bucket moment as a full-body shot from a new side angle
 ("K_b01_bucket", ["cs_jen", "@K_b01_room"], s.NOTEXT,
  "Same hotel room, beds and lamp light as the reference picture, now seen from the side at a three-quarter angle, camera at seated eye level and a few steps back. "
  "Full-body medium shot: " + s.JENX + " sits on the edge of the LEFT bed leaning forward, rubbing her calf with both hands, her bare swollen feet resting across an upside-down silver ice bucket "
  "on the beige carpet, a few ice cubes scattered. Her whole body from her head down to her feet and the bucket is in frame with space around it; nothing cropped."),
 # H1 54.7 "Show the insole and foam sole going flat here": start (thick insole + thick foam) and end (both crushed) for a first/last-frame clip
 ("K_b09_flat", ["prop_shoes"], HK,
  "An extreme close-up side view at ground level on cobblestones of ONE white-and-blue Hoka Bondi running shoe with the blue HOKA word on the upper; the lower part of the shoe is cut open like a clean window, "
  "showing in cross-section TWO clearly separate layers under a smooth simple cartoon " + s.JSK + " foot (plain skin, no bones): a pale-blue cushioned insole lying on top of a very thick, tall white foam midsole. "
  "Both layers are thick, puffy and new. The upper above the window is whole."),
 ("K_b09_flat_end", ["@K_b09_flat"], HK,
  "Exactly the same picture as the reference image: same shoe, same foot, same camera, same cobblestones and light. One big change: the pale-blue insole is now squashed paper-thin and the white foam midsole "
  "is crushed pancake-flat, only a thin creased sliver of each left, bulging out a little at the sides, and the foot sits much lower, almost on the ground."),
 # H1 69.9 "Why is her sock halfway up only?" -> the upper stays whole (no window showing skin); only the sole is cut open
 ("K_b11_heel", ["prop_shoes"], HK,
  "Close-up side view at ground level on a concrete walkway in golden late-afternoon light: the heel of a white-and-blue Hoka Bondi running shoe on Jen's foot, her " + s.JSK + " ankle and the khaki capri hem above. "
  "The shoe upper is whole and closed all the way round, no hole or window in the upper and no skin showing through it. Only the white foam sole is shown cut open in cross-section like a slice of cake, "
  "and the foam under the heel is crushed flat, thin, creased and cracked."),
 # H1 79.7 "show that the insole is whats supporting her feet, not cushion foam"
 ("K_b12_cush", ["GP"], s.NOTEXT,
  "Close-up side view at ground level on a concrete walkway in golden late-afternoon light of the heel half of " + s.OURS + " on Sarah's foot, her " + s.SSK + " ankle above. "
  "The window is cut low through the side of the sole only: inside we clearly see the firm contoured pink ComfortWear insole, with a deep cupped heel and the start of a raised arch, lying on the white sole, "
  "and a smooth simple cartoon heel resting in the insole's heel cup, cradled and held level. No foam pillows, no loose cushions; the insole is the one thing under the foot. The knit upper above is whole."),
 # H1 83.8 "Make her take steps here, not her feet just floating"
 ("K_b12_roll", ["cs_sarah", "GP"], s.NOTEXT,
  "Low side view at ankle height on " + s.WALK + "the camera beside her: Sarah's lower legs from the knees down (" + s.SSK + " skin, denim capri hems) mid-stride walking from left to right in "
  + s.OURS + "; the back foot planted flat on the concrete, the front foot landing on its heel, both shoes touching the ground with clear contact shadows."),
]
VID = [
 ("V_h2_ask", "veo3_lite", "@K_h2_ask", None,
  "The tour guide holds the microphone out toward Jen; Jen laughs and leans toward it, Sarah smiles and nods. Locked-off camera, the bench and avenue stay still."),
 ("V_h2_mic", "veo3_lite", "@K_h2_mic", None,
  "The guide holds the microphone steady toward Sarah; Sarah laughs and answers with an open-hand gesture while Jen nods along. Locked-off camera."),
 ("V_b01_bucket", "veo3_lite", "@K_b01_bucket", None,
  "She rubs her calf slowly and winces as her feet shift on the cold bucket; then she lets out a sigh. Locked-off camera, the whole room stays in frame."),
 ("V_b09_flat", "veo3_lite", "@K_b09_flat", "@K_b09_flat_end",
  "The foot presses down with full body weight; the pale-blue insole and the thick white foam midsole under it slowly squash flatter and flatter until both are thin and packed flat, and stay flat. Locked-off camera, no cut."),
 ("V_b11_heel", "kling", "@K_b11_heel", None,
  "The heel strikes down hard on the thin crushed foam; there is no bounce and the whole shoe jolts against the concrete. Locked-off camera."),
 ("V_b11_sit", "veo3_lite", "gen/K_b11_sit2.png", None,
  "She turns to her right, limps two slow steps to the wooden bench at the left of the walkway and sits down heavily, letting out a long breath. Locked-off camera: the bench, lamp posts and palm trees never move."),
 ("V_b12_cush", "kling", "@K_b12_cush", None,
  "The heel lands on the concrete; the firm insole's heel cup cradles the heel and holds the foot level and steady; the shoe stays whole. Locked-off camera."),
 ("V_b12_roll", "veo3_lite", "@K_b12_roll", None,
  "She walks steadily from left to right with real steps: each foot lands on its heel, rolls through to the toe on the curved sole and pushes off; the feet always touch the ground. The camera tracks alongside at ankle height."),
]
if __name__ == "__main__":
    kf = [{"id": i, "kind": "image", "prompt": s.ST0 + t + p, "refs": [R.get(r, r) for r in rf]} for i, rf, t, p in KF]
    vid = []
    for i, m, f, l, p in VID:
        j = {"id": i, "kind": "video", "first": f, "prompt": p + s.MT}
        if m == "kling": j.update(model="kling-3.0/video", input={"image_urls": ["@first"], "mode": "pro", "sound": False, "duration": "5", "aspect_ratio": "9:16", "multi_shots": False})
        else: j.update(model="veo3_lite", duration=8, resolution="720p", **({"last": l} if l else {}))
        vid.append(j)
    json.dump(kf, open(P / "gen/jobs_v2_kf.json", "w"), indent=1); json.dump(vid, open(P / "gen/jobs_v2_vid.json", "w"), indent=1)
    print(len(kf), "keyframes,", len(vid), "clips")
