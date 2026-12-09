import os
import sys, json, wave, numpy as np, mlx_whisper
wav, date, out = sys.argv[1:4]
TEACHER = os.environ.get("TEACHER", "")  # optional: your teacher's name helps Whisper spell it
PROMPT = ((f"Drum lesson with {TEACHER}. " if TEACHER else "Drum lesson. ") + "Rudiments, paradiddle, flam, drag, ghost notes, Mozambique, "
          "Babylon Sisters, Garwood Whaley, triplets, chart reading, hi-hat, ride, snare, kick, BPM, metronome.")
with wave.open(wav) as w:
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
r = mlx_whisper.transcribe(a, path_or_hf_repo="mlx-community/whisper-large-v3-turbo", initial_prompt=PROMPT,
                           condition_on_previous_text=False, language="en")
segs = [{"start": round(s["start"]), "text": s["text"].strip()} for s in r["segments"]]
json.dump({"date": date, "segments": segs}, open(f"{out}/{date}.json", "w"), indent=1)
with open(f"{out}/{date}.txt", "w") as f:
    for s in segs: f.write(f"[{s['start']//60:02d}:{s['start']%60:02d}] {s['text']}\n")
print("done", date, len(segs))
