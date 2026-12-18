"""Mix (spanish-ads step 6 audio): Spanish VO lifted to the original voice stem's loudness (-14.1 LUFS), the original's music stem
(Demucs htdemucs no_vocals) kept at its own tempo and lengthened by repeating a middle stretch with a 2 s crossfade at its own level (19 dB under the voice, as in the original),
mix normalised to the original's -14.1 LUFS, true peak -1 dB.  python edit/mix.py H1|H2 -> build/<H>/mix.wav"""
import json, sys, subprocess, re
H=sys.argv[1]; dur=json.load(open(f"build/{H}/timeline.json"))["dur"]
def lufs(p):
    o=subprocess.run(["ffmpeg","-hide_banner","-i",p,"-af","ebur128","-f","null","-"],capture_output=True,text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS",o)[-1])
g=-14.1-lufs(f"build/{H}/vo.wav"); ext=dur-136.433+0.5; tempo=1.0
subprocess.run(["ffmpeg","-v","error","-y","-i",f"build/{H}/vo.wav","-i","build/demucs/htdemucs/src44/no_vocals.wav","-filter_complex",
  f"[0:a]aresample=48000,volume={g:.2f}dB,aformat=channel_layouts=stereo[v];[1:a]aresample=48000,asplit[m1][m2];[m1]atrim=0:100,asetpts=PTS-STARTPTS[ma];"
  f"[m2]atrim={100-ext-2:.3f}:136.433,asetpts=PTS-STARTPTS[mb];[ma][mb]acrossfade=d=2[mc];[mc]atrim=0:{dur:.3f},afade=t=out:st={dur-1.2:.3f}:d=1.2[m];"
  f"[v][m]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14.1:TP=-1:LRA=11,aresample=48000",f"build/{H}/mix.wav"],check=True)
print(H,"voice gain",round(g,1),"dB, music tempo",round(tempo,4),"mix",lufs(f"build/{H}/mix.wav"),"LUFS")
