"""DISNEY4 shot list: the source ad's shots in the source's order (times = SOURCE seconds; edit/timeline.py maps them to the new timeline).
kind  lib    caption-free library original, aligned frame by frame (n = key in build/align.json)
      src    source frames (no original found): z/ay = punch-in that pushes the old caption box out of frame, paint = old box painted over
      doc    the podiatrist avatar full screen (gen/doc/<name>.mp4, lip-synced to this voice track; d0 = clip start on the new timeline)
      split  the source's shoe animation with the avatar keyed in under it
      pack   the source's packshot, frozen, with the offer sticker
opts  cy = caption centre y (default CAP_Y; 520 = top third when the subject is low), flash / zblur = section accents, bw + marks = marks on footage."""
TOP = 520
ROWS = [
 (0.00, 1.967, "lib", {"n": 1}), (1.967, 2.333, "lib", {"n": 2}), (2.333, 3.367, "lib", {"n": 3}), (3.367, 4.233, "lib", {"n": 4}),   # walking selfie (creator's own jump cuts kept as in the source)
 (4.233, 7.667, "src", {"paint": 1}),                                   # plus-size woman at the park gate
 (7.70, 9.833, "src", {"z": 1.34}),                                     # woman walking through the park (its first source frame, 230, still carries the old label: start on 231)
 (9.833, 11.133, "lib", {"n": 7}),                                      # "your feet are going to hurt"
 (11.133, 12.333, "src", {"z": 1.34}),                                  # castle
 (12.333, 14.0, "lib", {"n": 11}),                                      # icing her foot on the couch
 (14.0, 15.033, "lib", {"n": 12}),                                      # coming in the door
 (15.033, 16.433, "src", {"z": 1.34}),                                  # bench
 (16.433, 18.70, "doc", {"name": "D_a", "d0": 16.25}), (18.70, 21.30, "doc", {"name": "D_a", "d0": 16.25, "z": 1.12}), (21.30, 22.967, "doc", {"name": "D_a", "d0": 16.25}),
 (22.967, 24.70, "split", {"name": "D_b", "d0": 22.90, "cy": 1150}),
 (24.70, 27.40, "src", {"z": 1.34, "cy": 1570}),                                    # "20,000 steps"
 (27.40, 36.067, "split", {"name": "D_c", "d0": 27.30, "cy": 1150}),
 (36.067, 40.633, "src", {"z": 1.34}),                                 # feet on the carpet, day one
 (40.633, 42.767, "src", {"z": 1.34}),                                  # thumb in the flat foam
 (42.767, 45.733, "src", {"z": 1.34}),                                  # swollen feet
 (45.733, 49.70, "lib", {"n": 27, "cy": 1570}), (49.70, 50.60, "lib", {"n": 28, "cy": 1570}),   # worn pair, thumbs down
 (50.60, 51.70, "lib", {"n": 29, "cy": TOP}), (51.70, 53.20, "lib", {"n": 30, "cy": TOP}),
 (53.20, 55.233, "src", {"z": 1.34}),                                   # rubbing the heel
 (55.233, 60.067, "src", {"z": 1.34}),                                  # on the bench with the bags
 (60.067, 62.0, "lib", {"n": 36}),
 (62.0, 65.0, "lib", {"n": 37, "cy": TOP}),
 (65.0, 71.40, "doc", {"name": "D_d", "d0": 64.90}),
 (71.40, 75.033, "lib", {"n": 39, "marks": [{"type": "x", "x": 540, "y": 760, "from": 1.95, "s": 1.3}], "bw_from": 1.95}),
 (75.033, 76.50, "src", {"z": 1.34}), (76.50, 76.733, "src", {"z": 1.34}),
 (76.733, 78.767, "src", {"z": 1.34}),                                  # rival pair out of the box
 (78.767, 80.933, "src", {"flat": 1, "cy": 1200}),                     # animation: foam flattens, arch drops
 (80.933, 82.933, "lib", {"n": 47, "cy": TOP}),
 (82.933, 84.933, "lib", {"n": 48, "flash": 1, "cy": 1560}),                        # reveal
 (84.933, 87.267, "lib", {"n": 49, "cy": 1560, "marks": [{"type": "tick", "x": 900, "y": 470, "from": 0.5, "s": 0.7}]}),
 (87.267, 89.90, "lib", {"n": 53, "cy": TOP}),
 (89.90, 92.50, "lib", {"n": 54, "zblur": 1, "cy": TOP, "marks": [{"type": "arrow", "x": 760, "y": 800, "from": 0.7, "s": 1.0}]}),
 (92.50, 95.133, "lib", {"n": 55}),
 (95.133, 95.467, "lib", {"n": 57, "cy": TOP}), (95.467, 99.067, "lib", {"n": 58, "cy": TOP}),
 (99.067, 102.067, "lib", {"n": 59, "cy": TOP}),
 (102.067, 104.533, "src", {"z": 1.34}),                               # fireworks
 (104.533, 106.433, "lib", {"n": 61}),
 (106.433, 109.633, "lib", {"n": 62}),
 (109.633, 110.80, "lib", {"n": 63, "cy": 1560}), (110.80, 113.20, "lib", {"n": 64, "cy": 1560}),
 (113.20, 115.967, "doc", {"name": "D_e", "d0": 113.15}),
 (115.967, 120.30, "pack", {"frame_t": 116.2}),
 (120.30, 123.133, "doc", {"name": "D_f", "d0": 117.10, "zblur": 1}), (123.133, 127.333, "doc", {"name": "D_f", "d0": 117.10, "z": 1.12}),
 (127.333, 127.633, "lib", {"n": 69}), (127.633, 128.433, "lib", {"n": 70}), (128.433, 130.633, "lib", {"n": 71}),
 (130.633, 133.50, "src", {"z": 1.34}),                                # the park at night
 (133.50, 136.45, "src", {"z": 1.34}),                                 # fireworks
]
# ---- on-screen words ----
# Headline: the source ad's own label (52 % hook rate), set in the presenter-hook box. StefanBrain's alternative is in the README.
HEADLINE = (["FOOT PAIN", "THROUGH YOUR", "DISNEY TRIP"], 0)
LOWER_THIRD = ("Dr. Evans, DPM", "PODIATRIST PHYSICIAN")       # name from StefanBrain (surname only, as on COM451/COM494); AI character, no real doctor
STICKER = ("HOLIDAY SALE", "UP TO 60% OFF"); RIBBON = "FREE SHIPPING + HSA/FSA ELIGIBLE"      # StefanBrain
END_CARD = {"headline": ["STILL WALKING STRONG", "AT THE FIREWORKS"], "bar": "HOLIDAY SALE: UP TO 60% OFF + FREE SHIPPING",
            "badges": ["30-DAY\nMONEY-BACK\nGUARANTEE", "HSA / FSA\nELIGIBLE", "PODIATRIST-\nRECOMMENDED"]}                     # StefanBrain
CAP_FIX = {"20 ,000": "20,000", "plus -size": "plus-size", "everyone lands": "every one lands", "orthostretch": "ortho stretch", "comfortwear": "ComfortWear", "ortho wear": "ortho-wear",
           "arch supports": "arch support's", "world's": "World's", "built -in": "built in", "stretch fit knit": "stretchfit knit", "hsa or fsa": "HSA or FSA", "i'm": "I'm", " i ": " I ",
           "disney": "Disney", "hokas": "Hokas", "brooks": "Brooks", "on clouds": "On Clouds", "black friday": "Black Friday"}
import text as _T
CAP_COLORS = {"comfortwear": _T.BLUE}
HOOK_END = 7.66; LT_END = 2.6
PIP_SIZE = (860, 1529); PIP_X = -80; PIP_DROP = 300          # presenter cut-out bottom-left, about half the frame height
CAP_Y = 1385; CAP_Y_HOOK = 1545
SPLIT_Y = 1262; SPLIT_PIP = (560, 996); SPLIT_DROP = 130
STICKER_Y = 1190; STICKER_S = 0.8
CARD_T0 = 127.47
