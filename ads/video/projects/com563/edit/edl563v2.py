"""COM563 v2 (round 1): Mica's shortened body on COM483's footage. Every line keeps the COM483 shots that showed it in v1; shots whose lines were cut are dropped; the 3D rolling-sole shot is gone (no rocker sole). Hooks as v1 (H1/H3: Crocs -> On Clouds, StefanBrain).
From v1: COM563 = COM483 H2 in Spanish (same shots, same in-points, cuts re-anchored to the Spanish words). From COM483:
COM483 "STOP packing Hokas, Skechers, On Clouds for Disney": iteration of COM387 H2 (Kyro369v2 avatar, travel) for Disney.
Kept from the original: the same AI avatar podiatrist (cut-out over B-roll in the hook, full frame at each "we tested" turn, holding our
shoe at the reveal and the CTA), the shoe-test structure, real shoe UGC then the shoe on a tester in the place, hard cuts, white subtitles,
yellow brand + price labels, numbered features. Script: the brief's, word for word. Top text only for rival names and numbered features.
Each tuple: (anchor = first words of the VO phrase the shot starts on, source, in-point, extra)."""
import json, re
from pathlib import Path
E = Path(__file__).resolve().parent; P = E.parent
MUSIC_DB = -15.0                 # reference: bed sits 10-15 dB under the voice
SUPER_MAX = 3.6
norm = lambda x: re.sub(r"[^a-z0-9']", "", x.lower())
WORDS = {}
for take in ("H1", "H2", "H3", "bodyA", "bodyB", "bodyC"):
    for sec, ws in json.load(open(E / "vo_v2" / f"{take}_final.json"))["sections"].items(): WORDS[sec] = ws

A = "assets/"; Y = A + "new/Youtube/Tiktok Content/"
S = lambda i, d="": f"{Y}snaptik_{i}_v3{d}.mp4"
G = lambda k: f"gen/scenes/V_{k}.mp4"
D = lambda n: f"gen/doc2/{n}.mp4"
TT = "tiktok/"
L1, L2, L3, L4, L7, L8 = (A + "lib/" + d + "/" for d in ("01_Cushion and Arch Support", "02_Wide Toe Box", "03_Adaptive Stretch Fabric", "04_Slip-resistant", "07_Montage", "08_Walking"))
N1, N2 = A + "lib/NEW CLIPS 01/", A + "lib/NEW CLIPS 02/"
OT = A + "misc/Others/"; PUR = A + "new/2025/Larissa content /Purple shoes /"
INS = A + "new/2026/Olivia/951_Aubrey_New UGC_Ortho_Stretch_Shoe_ShoesFor12HourShifts_@Samir Patel/951/ShoesFor12HourShifts/BROLL/"
PSP = TT + "tired/plussizeparkhoppers_7391997795810463006.mp4"
MAY = TT + "hoka/mayganhi_7364889571093417262.mp4"
WDW = TT + "queue/waltdisneyworldparks_7337815084124605739.mp4"
CROWD = S("7588976094355721527")

LABEL = {"H1": ("MUJERES DE TALLA GRANDE:", "DEJEN DE EMPACAR HOKAS", "PARA DISNEY"),
         "H2": ("EL ERROR DE $165 QUE", "ARRUINA TU VIAJE A DISNEY"),
         "H3": ("POR QUÉ LOS HOKAS FALLAN", "EN DISNEY (AVISO DE PODÓLOGO)")}
LOGO = {}                        # Skechers logo seeds, filled from edit/logo_seeds.json (shot id -> tracks)
if (E / "logo_seeds.json").exists(): LOGO = json.load(open(E / "logo_seeds.json"))

SHOTS = {

 # Spanish hooks (brief): all three keep COM483 H2's opening layout and reuse COM483's own opening shots (no new b-roll)
 "H1": [(0, TT + "park/plussizeparkhoppers_7634338191922728206.mp4", 44.0, {"keep": True, "crop": (0.08, 0.0, 0.84, 0.84)}),     # = COM483 H2
        ("On Clouds o", S("7492152354947583278"), 7.0, {"keep": True}),                         # COM483 H1: On Cloud out of the box
        ("detente.", CROWD, 2.0, {}),
        ("esos son exactamente", S("7626962630917229845"), 7.5, {}),
        ("arruinar vacaciones soñadas", PSP, 33.7, {})],
 "H2": [(0, TT + "park/plussizeparkhoppers_7634338191922728206.mp4", 44.0, {"keep": True, "crop": (0.08, 0.0, 0.84, 0.84)}),
        ("Skechers pensando que", S("7626962630917229845"), 7.5, {"keep": True}),             # rival on screen = rival in the VO (no Crocs shot here)
        ("cuidado.", CROWD, 2.0, {}),
        ("veo a muchas", PSP, 0.05, {}),                                                      # COM483 H1's sore-leg shot
        ("gastar más de", S("7626962630917229845"), 12.3, {}),                                # COM483 H3's later Hoka-table shot
        ("terminar cojeando apenas", PSP, 33.7, {})],
 "H3": [(0, S("7492152354947583278"), 7.0, {"keep": True}),                                  # On Cloud out of the box (COM483 H1)
        ("o Hokas en", S("7626962630917229845"), 12.3, {"keep": True}),
        ("escucha esto.", CROWD, 2.0, {}),
        ("te lo digo", TT + "park/plussizeparkhoppers_7634338191922728206.mp4", 44.0, {"crop": (0.08, 0.0, 0.84, 0.84)}),
        ("la peor trampa", PSP, 0.05, {}),
        ("caminando 20,000 pasos", PSP, 33.7, {})],
 "P1": [(0, D("D_P1"), 0, {"doc": "D_P1"}),
        ("son más de", TT + "park/jerendelle_7696530204516158733.mp4", 29.3, {}),
        ("sobre concreto y", S("7380370386992516384"), 5.6, {}),
        ("con tus pies", TT + "tired/plussizeparkhoppers_7243945406613228842.mp4", 4.9, {"crop": (0.16, 0.0, 0.66, 0.66)}),
        ("durante doce horas", S("7663209950470049057"), 0.4, {})],
 "P2": [(0, S("7651370283030383903"), 14.0, {}),
        ("para ver qué", S("7525309732953820447", " (1)"), 0.2, {})],
 "P3": [(0, D("D_P3"), 0, {"doc": "D_P3", "super": ("@shoe", "On Clouds")}),                 # v1 clip + v1 audio of this sentence (same words)
        ("Se ven modernos", TT + "oncloud/stylewitheugenia_7511469708109958443.mp4", 48.1, {}),
        ("pero tienen una", TT + "oncloud/thevalley.ph_7484547053314395399.mp4", 7.8, {}),
        ("huecas hechas para", TT + "oncloud/allthingsdapper_7438194666291481874.mp4", 26.05, {"speed": 0.85}),
        ("no para estar", WDW, 37.5, {"speed": 0.78}),
        ("Con el calor,", S("7661801701602610463"), 0.7, {"speed": 0.8}),
        ("y los dedos", G("on1"), 0.3, {}),
        ("contra los lados,", TT + "oncloud/melissajadestyle_7481488524512906497.mp4", 113.2, {}),
        ("del pie adolorida", G("on2"), 0.3, {})],
 "P4": [(0, PSP, 25.05, {}),
        ("y buscando cualquier", Y + "generated_video (10).mp4", 0.0, {"speed": 0.84})],
 "P5": [(0, D("D_P5"), 0, {"doc": "D_P5", "super": ("@shoe", "Hokas")}),
        ("alrededor de $165.", MAY, 11.6, {}),
        ("sientes que caminas", S("7678836700084210975"), 1.88, {"speed": 0.88}),
        ("pero esa enorme", Y + "hoka.mp4", 2.6, {}),
        ("está hecha para", MAY, 41.45, {}),
        ("no para parques", TT + "park/disneyforfoodies_7417554300882144542.mp4", 36.4, {})],
 "P6": [(0, G("hk1"), 0.2, {}),
        ("tu pie se", MAY, 34.2, {}),
        ("Esa suela tan", Y + "hoka.mp4", 8.3, {}),
        ("que afecta el", S("7621619171977219358"), 1.6, {"speed": 0.74}),
        ("y manda el", G("hk2"), 0.2, {}),
        ("Además, son pesados.", TT + "hoka/juicyjuicingj_7334841983632182574.mp4", 22.2, {}),
        ("Levantar esa gruesa", TT + "hoka/stylestaats_7457297801106558239.mp4", 10.96, {"speed": 0.6}),
        ("agota tus piernas,", G("hk3"), 0.3, {}),
        ("hora seis las", Y + "hf_20261004_065408_0ba31b27-899a-44dc-a76d-2f9cff3f4b05.mp4", 0.0, {"speed": 0.8}),
        ("dolían más que", Y + "generated_video (9).mp4", 0.1, {})],
 "P7": [(0, D("D_P7"), 0, {"doc": "D_P7", "super": ("@shoe", "Skech*rs")}),
        ("alrededor de $80.", OT + "Broll showing 180 degrees of Skechers shoes.mov", 1.6, {"logo": "SKX_180"}),
        ("al ponértelos en", G("sk1"), 0.3, {}),
        ("pero la plantilla", INS + "BROKEN INSOLES_2.mov", 0.5, {}),
        ("no es confiable", S("7612773884865137938"), 0.3, {})],
 "P8": [(0, TT + "skechers/candacebyrddavis_7618253341625191710.mp4", 33.2, {"logo": "SKX_PRESS", "speed": 0.92}),
        ("se aplasta por", INS + "BROKEN INSOLES_1.mov", 1.0, {}),
        ("y no recupera", INS + "BROKEN INSOLES_3.mov", 0.5, {}),
        ("Así que en", S("7511803351269395754"), 8.0, {}),
        ("estás parada básicamente", INS + "BROKEN INSOLES_5.mov", 0.2, {}),
        ("sin soporte de", S("7601578512855715094", " (1)"), 0.2, {}),
        ("y los talones", G("sk3"), 0.3, {})],
 "P9": [(0, D("D_P9"), 0, {"doc": "D_P9"}),
        ("y la diferencia", OT + "Broll on tiptoe while wearing CW shoes.mov", 0.7, {}),
        ("No está diseñado", L7 + "OSCS_Montage 06.MOV", 9.8, {}),
        ("sino desarrollado desde", L7 + "OSCS_Montage 04.MOV", 0.2, {}),
        ("para mujeres que", N2 + "OSCS_Walking 14.MOV", 0.3, {}),
        ("concreto duro y", L8 + "OSCS_Walking 07.mov", 0.2, {})],
 "P10": [(0, L1 + "OSCS_Nurse_Arch Support 01.MOV", 4.8, {"super": ("1. SOPORTE DE ARCO",)}),
        ("no se aplasta", L1 + "OSCS_Arch Support 02.mov", 2.2, {"keep": True}),
        ("y está recomendado", A + "misc/Seniors/Broll senior twisting insole.mov", 1.2, {}),
        ("para mantener tu", A + "misc/Retail Workers/Broll close up of CW shoes insole.MOV", 0.3, {})],
 "P11": [(0, L2 + "OSCS_Wide Toe Box 01.mov", 1.5, {"super": ("2. PUNTA ANCHA",)}),
        ("y el tejido", L3 + "OSCS_Fabric 01.MOV", 7.2, {}),
        ("cuando tus pies", L3 + "Larissa_Mom_Fabric 02.MOV", 2.2, {}),
        ("dejando que tus", N2 + "OSCS_Comparison 02.MOV", 0.1, {})],
 "P12": [(0, L1 + "OSCS_Arch Support 04.MOV", 7.6, {}),
        ("absorbe el impacto", N2 + "OSCS_Walking 05.MOV", 5.3, {}),
        ("con tracción antideslizante", L4 + "OSCS_Slip Resistant 03.MOV", 1.9, {"super": ("3. AGARRE ANTIDESLIZANTE",)}),
        ("para caminar segura", G("cw3"), 0.3, {}),
        ("mojadas del parque.", N1 + "Nurse_Stepping on wet ground.MOV", 0.7, {})],
 "P13": [(0, G("cw4"), 0.2, {}),
        ("nuestras evaluadoras no", Y + "generated_video (5).mp4", 0.0, {"speed": 0.93}),
        ("sino listas para", N2 + "OSCS_Walking 06.MOV", 3.5, {"keep": True})],
 "P14": [(0, D("D_P14"), 0, {"doc": "D_P14"}),
        ("de descuento y", L7 + "Larissa_Mom_Showing 3 OSCS.MOV", 0.4, {}),
        ("y son elegibles", G("hsa"), 0.3, {}),
        ("de HSA y", OT + "Broll opening comfortwear shoebox.MOV", 8.6, {})],
 "P15": [(0, L7 + "OSCS_Montage 05.MOV", 4.6, {}),
         ("para probarlos en", N2 + "OSCS_Walking 13.MOV", 0.3, {}),
         ("o en tu", OT + "Broll packing ortho stretch in carryon.mp4", 7.1, {}),
         ("Si no le", L1 + "OSCS_Nurse_Arch Support 02.mov", 3.0, {}),
         ("y la comodidad", L3 + "Larissa_Mom_Thighten shoes 01.MOV", 4.0, {}),
         ("los devuelves para", PUR + "IMG_0936.MOV", 4.2, {}),
         ("Toca el enlace", D("D_P10"), 0, {"doc": "D_P10"}),                                  # v1 clip + v1 audio (same words)
         ("y aprovecha tu", L7 + "OSCS_Montage 12.MOV", 1.66, {"speed": 0.9, "end": True, "keep": True, "dt": 1.0})],
}
# end card: the brief's own words (visual column of the last two rows)
END_CARD = None   # round 1 (Mica): supers only for the hook and the 3 features, so no end-card text; the pulsing arrow stays
BODY_SECS = [f"P{i}" for i in range(1, 16)]

def anchor(sec, phrase, cur):
    ws = WORDS[sec]; toks = [t for t in (norm(t) for t in phrase.split()) if t][:3]
    for i in range(cur, len(ws) - len(toks) + 1):
        if [norm(w["w"]) for w in ws[i:i + len(toks)]] == toks:
            n = sum(1 for k in range(i) if [norm(w["w"]) for w in ws[k:k + len(toks)]] == toks) + 1
            return i, (" ".join(w["w"] for w in ws[i:i + len(toks)]) + (f"#{n}" if n > 1 else ""))
    raise KeyError(f"{sec}: {phrase} after {cur}")

def build_shots(hook):
    out = []
    for sec in [hook] + BODY_SECS:
        cur = 0
        for k, (ph, src, ss, ex) in enumerate(SHOTS[sec]):
            if ph == 0: i, w = 0, 0
            else: i, w = anchor(sec, ph, cur)
            cur = i + 1
            gen = src.startswith("gen/")
            fx = {} if gen else {"zoom": (1.03, 1.07)}
            for kk in ("crop", "speed", "fy"):
                if kk in ex: fx[kk] = ex[kk]
            s = {"sec": sec, "w": w, "sb": f"{sec}_{k + 1:02d}", "src": src, "ss": ss, "fx": fx}
            if "dt" in ex: s["dt"] = ex["dt"]
            if ex.get("keep") or ex.get("doc"): s["keep"] = True
            if ex.get("doc"): s["doc"] = ex["doc"]
            if ex.get("doc") in ("D_P9", "D_P14", "D_P10"): s["cap_y"] = 1560
            if ex.get("doc") in ("D_P3", "D_P5", "D_P7"): s["cap_y"] = 1500      # subtitle sits under the competitor shoe image     # he holds our shoe at chest height: subtitle sits below it
            if ex.get("super"): s["super"] = ex["super"]
            if ex.get("logo"): s["logo_blur"] = LOGO.get(ex["logo"], {}); s["logo_ocr"] = True; s["logo_id"] = ex["logo"]
            if sec == hook: s.update(pip="D_" + hook, label=LABEL[hook], cap_y=1560)
            if ex.get("end"): s.update(**({"hook": END_CARD, "hook_y": 560} if END_CARD else {}), nocap=True, stickers=[{"img": "ARROW", "x": 540, "y": 900, "t0": 0.4, "sc": 1.0}])
            out.append(s)
    return out

def sections():
    sh = build_shots("H1"); out = []
    for i, a in enumerate(sh):
        if not a.get("super"): continue
        nxt = sh[i + 1] if i + 1 < len(sh) and sh[i + 1]["sec"] == a["sec"] else None
        out.append((a["sec"], a["w"], nxt["w"] if (a["super"][0] == "@shoe" and nxt) else None, a["super"]))   # rival shoe image ends with the doctor shot
    return out

if __name__ == "__main__":
    import collections, os
    for h in ("H1", "H2", "H3"):
        sh = build_shots(h); c2 = collections.Counter(s["src"] for s in sh)
        print(h, len(sh), "shots; files used more than once:", {k.split("/")[-1][:34]: v for k, v in c2.items() if v > 1})
    miss = sorted({s["src"] for h in ("H1", "H2", "H3") for s in build_shots(h) if not (P / s["src"]).exists() and not (P.parent / "sciatica_v1" / s["src"]).exists()})
    print("missing files:", miss)
