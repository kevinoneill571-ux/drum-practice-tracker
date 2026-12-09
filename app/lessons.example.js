// Sample lesson catalogue, used when there is no lessons.js next to index.html.
// To use your own: copy this file to lessons.js (kept out of git), set window.LESSON_CATALOG
// instead of LESSON_CATALOG_EXAMPLE, and fill in your teacher, exercises, lessons and plan.
// Note and quote times ("t", and the first number of each quote) are seconds into the lesson recording.
window.LESSON_CATALOG_EXAMPLE = {
 "teacher": "your teacher",
 "exercises": {
  "single-stroke-roll": {
   "name": "Single stroke roll",
   "category": "Rudiments & hands",
   "source": "Standard rudiment",
   "firstAssigned": "2026-01-05",
   "lastAssigned": "2026-01-12",
   "startBpm": 80,
   "targetBpm": 120,
   "current": true,
   "focus": "Even sticking, matched heights. Start slow and only move up when every stroke sounds the same.",
   "notes": [
    {"date": "2026-01-12", "t": 600, "text": "Sounds even at 90. Try 96 this week."}
   ]
  },
  "paradiddle": {
   "name": "Single paradiddle",
   "category": "Rudiments & hands",
   "source": "Standard rudiment",
   "firstAssigned": "2026-01-05",
   "lastAssigned": "2026-01-05",
   "startBpm": 70,
   "targetBpm": 110,
   "current": true,
   "focus": "Accent the first note of each group; keep the diddle relaxed."
  },
  "money-beat": {
   "name": "Basic rock groove",
   "category": "Groove",
   "source": "Eighth notes on hi-hat, backbeat on 2 and 4",
   "firstAssigned": "2026-01-12",
   "lastAssigned": "2026-01-12",
   "startBpm": 70,
   "targetBpm": 100,
   "current": true
  }
 },
 "lessons": [
  {
   "date": "2026-01-05",
   "title": "Getting started",
   "summary": "Grip, stick heights and two rudiments to practise every day.",
   "items": ["single-stroke-roll", "paradiddle"],
   "quotes": [[300, "Slow and even beats fast and messy."]]
  },
  {
   "date": "2026-01-12",
   "title": "First groove",
   "summary": "Checked the single stroke roll and added a basic rock groove.",
   "items": ["single-stroke-roll", "money-beat"],
   "quotes": []
  }
 ],
 "plan": {
  "title": "Daily plan",
  "sub": "a sample routine",
  "blocks": [
   {"min": 10, "text": "Rudiments: single strokes and paradiddles with a metronome"},
   {"min": 10, "text": "Groove: basic rock groove, then fills back into it"},
   {"min": 10, "text": "Free play"}
  ],
  "rules": [
   "Push the tempo, then bring it back down and play it perfect.",
   "Short on time? Ten minutes of rudiments still counts."
  ]
 }
};
