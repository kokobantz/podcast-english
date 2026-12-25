"""Generate an mp3 for every card in docs/days.json.

Files go to docs/audio/<date>/<id>.mp3 (s0, s1, ... for sentences; w0, w1, ... for words; t0, t1, ... for niche terms),
matching the ids the review page uses. Existing files are skipped, so it is safe to rerun.

Usage:  python scripts/make_audio.py           (only missing files)
        python scripts/make_audio.py --force   (regenerate everything)
"""
import asyncio
import json
import re
import sys
from pathlib import Path

import edge_tts

VOICE = "en-US-BrianNeural"  # English-only Brian. Do not use the Multilingual version: it guesses the language and reads short words as Spanish etc.
RATE = "+0%"  # natural default speed; the user found +10% too fast (2026-12-23)
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "docs" / "days.json"
OUT = ROOT / "docs" / "audio"


def speakable(text: str) -> str:
    """Strip study shorthand that should not be read aloud."""
    text = re.sub(r"\s*\((?:v|n|adj|adv)\.\)", "", text)
    text = re.sub(r"\bsb\b", "somebody", text)
    text = re.sub(r"\bsth\b", "something", text)
    return text.strip()


def cards(day):
    for i, (en, _zh) in enumerate(day.get("sentences", [])):
        yield f"s{i}", en
    for i, (en, _zh) in enumerate(day.get("words", [])):
        yield f"w{i}", en
    for i, (en, _zh) in enumerate(day.get("terms", [])):
        yield f"t{i}", en


async def main(force: bool) -> None:
    days = json.loads(DATA.read_text(encoding="utf-8"))
    made = skipped = 0
    for day in days:
        folder = OUT / day["date"]
        folder.mkdir(parents=True, exist_ok=True)
        for cid, en in cards(day):
            path = folder / f"{cid}.mp3"
            if path.exists() and path.stat().st_size > 0 and not force:
                skipped += 1
                continue
            await edge_tts.Communicate(speakable(en), VOICE, rate=RATE).save(str(path))
            made += 1
            print(f"{day['date']}/{cid}.mp3  {en}")
    print(f"done: {made} generated, {skipped} already there")


if __name__ == "__main__":
    asyncio.run(main("--force" in sys.argv))
