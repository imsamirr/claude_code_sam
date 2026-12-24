"""Voice gate that FAILS the build (exit 1). house_style.md -> Voice. Third "sounds like a robot / too much like AI" note (COM483, COM527, COM538):
the numbers were measured and written into a README but nothing stopped a flat take from going to lip-sync.
    python ads/video/scripts/voice_gate.py <project_dir> [--takes H1,H2,H3,body] [--hook-wpm 175] [--ref-wpm N]
Reads <project>/edit/vo3/<take>_final.wav + .json ({"sections": {sec: [{w,s,e}]}}) and edit/vo_script.json (optional "who" per section).
Per section (a speaker's turn), on the audio as it will be used:
  range_st   pitch range p10-p90 in semitones          fail under 7.0 (a flat read)
  pause_std  spread of pauses > 0.12 s                 fail under 0.12 when the turn has 4+ pauses (metronome pauses = the TTS tell)
  wpm        hooks over --hook-wpm (+5 %) fail unless --ref-wpm (the reference's own hook pace) is higher; body over 200 fails
A speaker (all turns of one "who") fails when more than a third of its gated turns fail, or its mean range is under 8 st.
Also fails when edit/vo3/process.json records a time-stretch (atempo != 1) or cut pauses: both are banned (they are what made COM538 v1 sound processed).
Writes edit/vo3/voice_gate.json. build scripts call this before lip-sync and before render."""
import json, os, sys, subprocess, numpy as np, warnings
warnings.filterwarnings("ignore")
def main():
    import librosa
    a = sys.argv[1:]; P = a[0]; opt = dict(zip(a[1::2], a[2::2])); takes = opt.get("--takes", "H1,H2,H3,body").split(",")
    hook_wpm = float(opt.get("--hook-wpm", 175)); ref_wpm = float(opt.get("--ref-wpm", 0)); V = f"{P}/edit/vo3"
    who = {}
    if os.path.exists(f"{P}/edit/vo_script.json"): who = {r["id"]: r.get("who", "voice") for r in json.load(open(f"{P}/edit/vo_script.json"))}
    res, fails = {}, []
    pj = f"{V}/process.json"
    if os.path.exists(pj):
        pr = json.load(open(pj))
        if any(abs(float(v) - 1) > 1e-3 for v in pr.get("atempo", {}).values()): fails.append("time-stretched takes (atempo): regenerate at the right pace instead")
        if pr.get("pauses_cut"): fails.append("pauses were cut: pick a take with natural pauses instead")
    for t in takes:
        y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", f"{V}/{t}_final.wav", "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
        for sec, ws in json.load(open(f"{V}/{t}_final.json"))["sections"].items():
            seg = y[int(max(0, ws[0]["s"] - 0.05) * 16000):int((ws[-1]["e"] + 0.1) * 16000)]
            f0, v, _ = librosa.pyin(seg, fmin=65, fmax=420, sr=16000, frame_length=1024); f0 = f0[v]
            gaps = [b["s"] - x["e"] for x, b in zip(ws, ws[1:]) if b["s"] - x["e"] > 0.12]
            st = dict(who=who.get(sec, "voice"), f0=round(float(np.median(f0))), range_st=round(float(12 * np.log2(np.percentile(f0, 90) / np.percentile(f0, 10))), 1),
                      wpm=round(60 * len(ws) / (ws[-1]["e"] - ws[0]["s"])), npause=len(gaps), pause_std=round(float(np.std(gaps)), 3) if len(gaps) > 1 else 0.0)
            bad = []
            if st["range_st"] < 7.0: bad.append("flat pitch")
            if st["npause"] >= 4 and st["pause_std"] < 0.12: bad.append("even pauses")
            lim = max(hook_wpm * 1.05, ref_wpm) if sec.startswith("H") else 200
            if st["wpm"] > lim and len(ws) >= 12: bad.append(f"fast ({st['wpm']} > {lim:.0f})")
            st["fail"] = bad; res[sec] = st; print(sec, st, flush=True)
    for w in sorted({s["who"] for s in res.values()}):
        turns = [s for s in res.values() if s["who"] == w]; nb = sum(bool(s["fail"]) for s in turns); mr = float(np.mean([s["range_st"] for s in turns]))
        print(f"{w}: {nb}/{len(turns)} turns flagged, mean range {mr:.1f} st")
        if nb > len(turns) / 3: fails.append(f"{w}: {nb} of {len(turns)} turns flagged ({', '.join(k for k, s in res.items() if s['who'] == w and s['fail'])})")
        if mr < 8: fails.append(f"{w}: mean pitch range {mr:.1f} st under 8")
    json.dump(dict(turns=res, fails=fails, passed=not fails), open(f"{V}/voice_gate.json", "w"), indent=1)
    print("VOICE GATE", "PASS" if not fails else "FAIL: " + "; ".join(fails)); sys.exit(1 if fails else 0)
if __name__ == "__main__": main()
