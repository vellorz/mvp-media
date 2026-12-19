"""Rick place/time transitions (sets thread S30, Dec 7 2026; Rick #21-#25 measured).

plan_joins(beats, style) labels each join of a beat table:
  beats = [{"t": sec, "place": "camp", "time": "night", "words": "Eventually, he ..."}, ...]
  style = "dissolve" (Rick #21/#22/#25: place changes mostly dissolve) or
          "cut" (Rick #23/#24: place changes mostly hard cut; dissolves only before the first act turn)
Rules it applies (one reader + frame metric, 41 place changes, 5 videos):
  1. narrated time jump word (eventually / next week / next morning / later / that night / morning / years)
     -> dissolve 9 f (5-13) centred on that word (6/7 in Rick)
  2. place change -> by style; same place -> hard cut ("dissolve" style may still dissolve 1 in 2)
  3. one FX wipe per video at the climax or a big time jump: a 3D fireball/dust/money burst fills
     >= 80 % of frame for 10-16 f, cut under it (Rick 4/5 videos)
  4. never a whip pan or 2D wipe between places (0/41 in Rick newest five)
  5. optional once: push-in through the face/eyes -> hard cut to that character's POV (#24 43 s)
ffmpeg(): xfade filter text for a dissolve of n frames at fps.
"""
import re
TIME_WORDS = r"\b(eventually|next (week|morning|day|year)|later|that night|by morning|the morning|years? later|weeks? later|soon)\b"

def plan_joins(beats, style="dissolve"):
    out = []; fx_used = False
    for i in range(1, len(beats)):
        a, b = beats[i - 1], beats[i]
        w = b.get("words", "").lower()
        if re.search(TIME_WORDS, w) or a.get("time") != b.get("time") and a.get("place") == b.get("place") and style == "dissolve":
            j = dict(kind="dissolve", frames=9, on_word=re.search(TIME_WORDS, w).group(0) if re.search(TIME_WORDS, w) else None)
        elif a.get("place") != b.get("place"):
            j = dict(kind="dissolve" if style == "dissolve" else "cut", frames=9 if style == "dissolve" else 0)
        else:
            j = dict(kind="cut", frames=0)
        if b.get("climax") and not fx_used:
            j = dict(kind="fx_wipe", frames=14, note="3D FX fills >=80 % frame, cut under it"); fx_used = True
        j.update(at=b["t"], frm=a.get("place"), to=b.get("place")); out.append(j)
    return out

def ffmpeg(offset_s, frames=9, fps=30):
    return f"xfade=transition=fade:duration={frames/fps:.3f}:offset={offset_s:.3f}"

if __name__ == "__main__":
    demo = [dict(t=0, place="road", time="day"), dict(t=6, place="lawn", time="day", words="And his car"),
            dict(t=16, place="road", time="day", words="the next week he"), dict(t=19, place="road", time="dusk"),
            dict(t=32, place="office", time="day", words="Eventually, the boss"), dict(t=55, place="road", time="night", climax=True)]
    for j in plan_joins(demo, "dissolve"): print(j)
