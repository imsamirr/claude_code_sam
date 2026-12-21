"""Split each original's audio into voice and music+effects (Demucs htdemucs, two stems) -> <k>/build/stems/{vocals,no_vocals}.wav"""
import subprocess, sys, os
for k in sys.argv[1:]:
    os.makedirs(f"{k}/build/stems", exist_ok=True)
    wav = f"{k}/build/stems/orig.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{k}/reference/ORIGINAL_EN.mp4", "-ac", "2", "-ar", "44100", wav], check=True)
    subprocess.run([sys.executable, "-m", "demucs", "--two-stems", "vocals", "-n", "htdemucs", "-j", "2", "-o", f"{k}/build/stems/demucs", wav], check=True)
    for s in ("vocals", "no_vocals"):
        os.replace(f"{k}/build/stems/demucs/htdemucs/orig/{s}.wav", f"{k}/build/stems/{s}.wav")
    print(k, "stems ok", flush=True)
