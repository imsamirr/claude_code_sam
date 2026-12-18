"""COM563 = COM483 H2 in Spanish (same shots, same in-points, cuts re-anchored to the Spanish words). From COM483:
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
    for sec, ws in json.load(open(E / "vo_es" / f"{take}_final.json"))["sections"].items(): WORDS[sec] = ws

A = "assets/"; Y = A + "new/Youtube/Tiktok Content/"
S = lambda i, d="": f"{Y}snaptik_{i}_v3{d}.mp4"
G = lambda k: f"gen/scenes/V_{k}.mp4"
D = lambda n: f"gen/doc/{n}.mp4"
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
        ("Skechers o Crocs", TT + "crocs/walruscarp_7237098640836136238.mp4", 13.76, {"keep": True}),
        ("detente.", CROWD, 2.0, {}),
        ("esos son exactamente", S("7626962630917229845"), 7.5, {}),
        ("arruinar vacaciones soñadas", PSP, 33.7, {})],
 "H2": [(0, TT + "park/plussizeparkhoppers_7634338191922728206.mp4", 44.0, {"keep": True, "crop": (0.08, 0.0, 0.84, 0.84)}),
        ("Skechers pensando que", S("7626962630917229845"), 7.5, {"keep": True}),             # rival on screen = rival in the VO (no Crocs shot here)
        ("cuidado.", CROWD, 2.0, {}),
        ("veo a muchas", PSP, 0.05, {}),                                                      # COM483 H1's sore-leg shot
        ("gastar más de", S("7626962630917229845"), 12.3, {}),                                # COM483 H3's later Hoka-table shot
        ("terminar cojeando apenas", PSP, 33.7, {})],
 "H3": [(0, S("7626962630917229845"), 7.5, {"keep": True}),
        ("o Crocs en", TT + "crocs/walruscarp_7237098640836136238.mp4", 13.76, {"keep": True}),
        ("escucha esto.", CROWD, 2.0, {}),
        ("te lo digo", TT + "park/plussizeparkhoppers_7634338191922728206.mp4", 44.0, {"crop": (0.08, 0.0, 0.84, 0.84)}),
        ("la peor trampa", PSP, 0.05, {}),
        ("caminando 20,000 pasos", PSP, 33.7, {})],
 "P1": [(0, D("D_P1"), 0, {"doc": "D_P1"}),
        ("Estás sobre adoquines", S("7380370386992516384"), 5.6, {}),
        ("haciendo filas de", WDW, 27.2, {}),
        ("y recorriendo de", TT + "park/disneyforfoodies_7480703209653161247.mp4", 19.4, {}),
        ("mientras empujas cochecitos", TT + "park/disneyforfoodies_7354121301021314346.mp4", 52.2, {}),
        ("y sigues el", S("7706075178555444494"), 0.3, {}),
        ("Son más de", TT + "park/jerendelle_7696530204516158733.mp4", 29.3, {}),
        ("desde que abren", TT + "queue/jerendelle_7465488428730404142.mp4", 45.2, {"keep": True, "dt": -0.2}),
        ("hasta los fuegos", TT + "night/emilyyyrosess_7673278261719338271.mp4", 130.75, {"keep": True, "dt": 0.1}),
        ("con tus pies", TT + "tired/plussizeparkhoppers_7243945406613228842.mp4", 4.9, {"crop": (0.16, 0.0, 0.66, 0.66)}),
        ("durante doce horas", S("7663209950470049057"), 0.4, {})],
 "P2": [(0, S("7651370283030383903"), 14.0, {}),
        ("para ver qué", S("7525309732953820447", " (1)"), 0.2, {})],
 "P3": [(0, D("D_P3"), 0, {"doc": "D_P3", "super": ("On Clouds", "($150)")}),
        ("Se ven modernos", TT + "oncloud/stylewitheugenia_7511469708109958443.mp4", 48.1, {}),
        ("pero están fabricados", TT + "oncloud/thevalley.ph_7484547053314395399.mp4", 7.8, {}),
        ("y cápsulas huecas", TT + "oncloud/allthingsdapper_7438194666291481874.mp4", 26.05, {"speed": 0.85}),
        ("no para estar", WDW, 37.5, {"speed": 0.78}),
        ("Cuando caminas bajo", TT + "park/plussizeparkhoppers_7665146272474533134.mp4", 42.2, {"crop": (0.1, 0.0, 0.76, 0.76)}),
        ("tus pies se", S("7661801701602610463"), 0.7, {"speed": 0.8}),
        ("Con estos,", S("7601554564529114399"), 2.88, {"speed": 0.86}),
        ("se aprietan con", G("on1"), 0.3, {}),
        ("aplastándose contra los", TT + "oncloud/melissajadestyle_7481488524512906497.mp4", 113.2, {}),
        ("y dejando la", G("on2"), 0.3, {}),
        ("Para la hora cinco,", PSP, 25.05, {}),
        ("y buscando cualquier", Y + "generated_video (10).mp4", 0.0, {"speed": 0.84})],
 "P4": [(0, D("D_P4"), 0, {"doc": "D_P4", "super": ("Hokas", "($165)")}),
        ("Las primeras dos", MAY, 11.6, {}),
        ("estuvieras caminando sobre", S("7678836700084210975"), 1.88, {"speed": 0.88}),
        ("pero esa enorme", Y + "hoka.mp4", 2.6, {}),
        ("está diseñada para", MAY, 41.45, {}),
        ("no para caminar", TT + "park/disneyforfoodies_7417554300882144542.mp4", 36.4, {}),
        ("En pasillos llenos", WDW, 8.1, {}),
        ("o bajar cordones", G("hk1"), 0.2, {}),
        ("de lado a", MAY, 34.2, {}),
        ("Esa suela tan", Y + "hoka.mp4", 8.3, {}),
        ("creando problemas de", S("7621619171977219358"), 1.6, {"speed": 0.74}),
        ("y mandando el", G("hk2"), 0.2, {}),
        ("Además, son toscos", TT + "hoka/juicyjuicingj_7334841983632182574.mp4", 22.2, {}),
        ("Levantar esa gruesa", TT + "hoka/stylestaats_7457297801106558239.mp4", 10.96, {"speed": 0.6}),
        ("agota tus espinillas", G("hk3"), 0.3, {}),
        ("Para la hora seis,", Y + "hf_20261004_065408_0ba31b27-899a-44dc-a76d-2f9cff3f4b05.mp4", 0.0, {"speed": 0.8}),
        ("les dolían más", Y + "generated_video (9).mp4", 0.1, {})],
 "P5": [(0, D("D_P5"), 0, {"doc": "D_P5", "super": ("Skech*rs", "($80)")}),
        ("Se sienten suaves", OT + "Broll showing 180 degrees of Skechers shoes.mov", 1.6, {"logo": "SKX_180"}),
        ("cuando te los", G("sk1"), 0.3, {}),
        ("Pero la plantilla", INS + "BROKEN INSOLES_2.mov", 0.5, {}),
        ("cuando se trata", S("7612773884865137938"), 0.3, {}),
        ("Bajo el peso", TT + "skechers/candacebyrddavis_7618253341625191710.mp4", 33.2, {"logo": "SKX_PRESS", "speed": 0.92}),
        ("se aplasta por", INS + "BROKEN INSOLES_1.mov", 1.0, {}),
        ("No recupera su", INS + "BROKEN INSOLES_3.mov", 0.5, {}),
        ("Así que a", S("7511803351269395754"), 8.0, {}),
        ("para la montaña", G("sk2"), 0.3, {}),
        ("o cruzando el", Y + "generated_video (6).mp4", 0.1, {}),
        ("estás parada básicamente", INS + "BROKEN INSOLES_5.mov", 0.2, {}),
        ("Cero soporte de", S("7601578512855715094", " (1)"), 0.2, {}),
        ("y los talones", G("sk3"), 0.3, {})],
 "P6": [(0, D("D_P6"), 0, {"doc": "D_P6"}),
        ("Comfortwear no está", OT + "Broll on tiptoe while wearing CW shoes.mov", 0.7, {}),
        ("ni para pistas", L7 + "OSCS_Montage 06.MOV", 9.8, {}),
        ("Está desarrollado desde", L7 + "OSCS_Montage 04.MOV", 0.2, {}),
        ("para mujeres que", N2 + "OSCS_Walking 14.MOV", 0.3, {}),
        ("sobre concreto duro", L8 + "OSCS_Walking 07.mov", 0.2, {}),
        ("enfermeras,", L2 + "OSCS_Wide Toe Box 05.MOV", 1.0, {}),
        ("y viajeras que", Y + "generated_video (4).mp4", 2.3, {})],
 "P7": [(0, L1 + "OSCS_Nurse_Arch Support 01.MOV", 4.8, {"super": ("1. SOPORTE DE ARCO",)}),
        ("no de espuma", L1 + "OSCS_Arch Support 02.mov", 2.2, {"keep": True}),
        ("Está recomendado por", A + "misc/Seniors/Broll senior twisting insole.mov", 1.2, {}),
        ("en una alineación", A + "misc/Retail Workers/Broll close up of CW shoes insole.MOV", 0.3, {}),
        ("desde la apertura", G("cw1"), 0.3, {}),
        ("hasta la caminata", G("cw2"), 0.3, {}),
        ("Segundo,", L2 + "OSCS_Wide Toe Box 01.mov", 1.5, {"super": ("2. PUNTA ANCHA",)}),
        ("y la tela", L3 + "OSCS_Fabric 01.MOV", 7.2, {}),
        ("a medida que", L3 + "Larissa_Mom_Fabric 02.MOV", 2.2, {}),
        ("Tus dedos pueden", N2 + "OSCS_Comparison 02.MOV", 0.1, {}),
        ("en lugar de", L2 + "OSCS_Wide Toe Box 06.MOV", 4.6, {}),
        ("Tercero,", L1 + "OSCS_Arch Support 04.MOV", 7.6, {}),
        ("suela acolchada absorbe", N2 + "OSCS_Walking 05.MOV", 5.3, {"dt": 0.5}),
        ("constante del concreto", A + "misc/stepping final.mp4", 1.2, {"dt": 0.4}),
        ("mientras que la", L4 + "OSCS_Slip Resistant 03.MOV", 1.9, {"super": ("3. AGARRE ANTIDESLIZANTE",)}),
        ("completamente firme y", G("cw3"), 0.3, {}),
        ("salidas de juegos", N1 + "Nurse_Stepping on wet ground.MOV", 0.7, {})],
 "P8": [(0, G("cw4"), 0.2, {}),
        ("nuestras evaluadoras no", Y + "generated_video (5).mp4", 0.0, {"speed": 0.93}),
        ("Estaban listas para", N2 + "OSCS_Walking 06.MOV", 3.5, {"keep": True}),
        ("Aparecen en todas", G("cw5"), 0.3, {}),
        ("caminan cada milla,", G("cw6"), 0.3, {}),
        ("justo cuando todos", S("7711751793688055070"), 0.4, {})],
 "P9": [(0, D("D_P9"), 0, {"doc": "D_P9"}),
        ("60% de descuento", L7 + "Larissa_Mom_Showing 3 OSCS.MOV", 0.4, {}),
        ("Además, son elegibles", G("hsa"), 0.3, {}),
        ("para ordenar tu", OT + "Broll opening comfortwear shoebox.MOV", 8.6, {})],
 "P10": [(0, L7 + "OSCS_Montage 05.MOV", 4.6, {}),
         ("Úsalos en tus", N2 + "OSCS_Walking 13.MOV", 0.3, {}),
         ("o empácalos para", OT + "Broll packing ortho stretch in carryon.mp4", 7.1, {}),
         ("Si no le", L1 + "OSCS_Nurse_Arch Support 02.mov", 3.0, {}),
         ("y la comodidad", L3 + "Larissa_Mom_Thighten shoes 01.MOV", 4.0, {}),
         ("devuélvelos dentro de", PUR + "IMG_0936.MOV", 4.2, {}),
         ("Toca el enlace", D("D_P10"), 0, {"doc": "D_P10"}),
         ("y aprovecha tu", L7 + "OSCS_Montage 12.MOV", 1.66, {"speed": 0.9, "end": True, "keep": True, "dt": 1.0})],
}
# end card: the brief's own words (visual column of the last two rows)
END_CARD = (("60% DE DESCUENTO + ENVÍO GRATIS",), ("GARANTÍA DE 30 DÍAS", "ELEGIBLE PARA HSA / FSA", "TOCA EL ENLACE ABAJO 👇"))   # brief parts 15-16 (no holiday wording)
BODY_SECS = [f"P{i}" for i in range(1, 11)]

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
            if ex.get("doc") in ("D_P6", "D_P9", "D_P10"): s["cap_y"] = 1560
            if ex.get("doc") in ("D_P3", "D_P4", "D_P5"): s["cap_y"] = 1500      # subtitle sits under the competitor shoe image     # he holds our shoe at chest height: subtitle sits below it
            if ex.get("super"): s["super"] = ex["super"]
            if ex.get("logo"): s["logo_blur"] = LOGO.get(ex["logo"], {}); s["logo_ocr"] = True; s["logo_id"] = ex["logo"]
            if sec == hook: s.update(pip="D_" + hook, label=LABEL[hook], cap_y=1560)
            if ex.get("end"): s.update(hook=END_CARD, hook_y=560, nocap=True, stickers=[{"img": "ARROW", "x": 540, "y": 900, "t0": 0.4, "sc": 1.0}])
            out.append(s)
    return out

def sections():
    sup = [s for s in build_shots("H1") if s.get("super")]
    return [(a["sec"], a["w"], None, a["super"]) for a in sup]

if __name__ == "__main__":
    import collections, os
    for h in ("H1", "H2", "H3"):
        sh = build_shots(h); c2 = collections.Counter(s["src"] for s in sh)
        print(h, len(sh), "shots; files used more than once:", {k.split("/")[-1][:34]: v for k, v in c2.items() if v > 1})
    miss = sorted({s["src"] for h in ("H1", "H2", "H3") for s in build_shots(h) if not (P / s["src"]).exists() and not (P.parent / "sciatica_v1" / s["src"]).exists()})
    print("missing files:", miss)
