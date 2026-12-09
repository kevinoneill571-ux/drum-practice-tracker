import sys, os, glob, json, subprocess, tempfile, wave
import numpy as np, mlx_whisper
ROOT = "/Volumes/SanDisk SSD/Drum Lessons"
OUT = sys.argv[1]
TEACHER = os.environ.get("TEACHER", "")  # optional: your teacher's name helps Whisper spell it
PROMPT = ((f"Drum lesson with {TEACHER}. " if TEACHER else "Drum lesson. ") + "Rudiments, paradiddle, flam, drag, ghost notes, "
          "Mozambique, Babylon Sisters, Garwood Whaley, Group IV singles, triplets, "
          "chart reading, hi-hat, ride, snare, kick, BPM, metronome.")
for d in sorted(glob.glob(os.path.join(ROOT, "2026-*"))):
    date = os.path.basename(d)[:10]
    dst = os.path.join(OUT, date + ".json")
    if os.path.exists(dst): continue
    src = [f for f in glob.glob(os.path.join(d, "audio*.m4a")) if not os.path.basename(f).startswith("._")][0]
    with tempfile.TemporaryDirectory() as t:
        wav = os.path.join(t, "a.wav")
        subprocess.run(["afconvert", "-f", "WAVE", "-d", "LEI16@16000", "-c", "1", src, wav], check=True)
        with wave.open(wav) as w:
            audio = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    r = mlx_whisper.transcribe(audio, path_or_hf_repo="mlx-community/whisper-large-v3-turbo",
                               initial_prompt=PROMPT, condition_on_previous_text=False, language="en")
    segs = [{"start": round(s["start"]), "text": s["text"].strip()} for s in r["segments"]]
    json.dump({"date": date, "source": src, "segments": segs}, open(dst, "w"), indent=1)
    with open(os.path.join(OUT, date + ".txt"), "w") as f:
        for s in segs: f.write(f"[{s['start']//60:02d}:{s['start']%60:02d}] {s['text']}\n")
    print("done", date, len(segs), flush=True)
