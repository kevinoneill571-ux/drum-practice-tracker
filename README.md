# Drum Practice Tracker

A one-page tracker for drum lessons: what your teacher assigned, the tempo you're at and aiming for, notes from each lesson, a daily practice plan, and a practice log.

## What's here

| Path | What |
|---|---|
| `app/index.html` | The tracker. Progress, logs and your own added exercises are saved through Claude's artifact storage when it runs as a Claude artifact. |
| `app/lessons.example.js` | A small sample lesson catalogue, used when there's no `lessons.js` |
| `app/lessons.js` | **Your** lesson catalogue (exercises, lesson summaries, quotes, plan). Not in git. |
| `scripts/transcribe.py` | Transcribes a folder of lesson recordings with Whisper (MLX, Apple Silicon) |
| `scripts/transcribe_wav.py` | Transcribes a single WAV file |
| `transcripts/` | Transcription output. Not in git. |

## Your own lessons

Copy `app/lessons.example.js` to `app/lessons.js`, change `window.LESSON_CATALOG_EXAMPLE` to `window.LESSON_CATALOG`, and fill it in. Set `"teacher"` to your teacher's name and the page will use it ("Lessons with …", "What … wants"). Times on notes and quotes are seconds into that lesson's recording.

`lessons.js` and `transcripts/` are listed in `.gitignore`, so your lesson content stays on your computer.

## Transcribing lessons

Needs Python with `numpy` and `mlx-whisper` on an Apple Silicon Mac.

```bash
TEACHER="Name" python3 scripts/transcribe.py transcripts
```

`transcribe.py` reads dated folders (`2026-06-15 …/audio*.m4a`) from `/Volumes/SanDisk SSD/Drum Lessons`; change `ROOT` at the top for another location. `TEACHER` is optional and only helps Whisper spell the name.
