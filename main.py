"""Pip Locked: One Character, Every Shot.

Writes one dense, reusable AI-video formula for a short animated story.
The formula locks an original character's face, hair, outfit, palette and
proportions with a reference sheet and verbatim identity anchors, gives a
copy-paste shot prompt with a negative prompt, and pins continuity through
seed, hero reference and an optional LoRA/adapter. It also fixes one voice
profile before animation so dialogue timing and lip-sync have a stable
target, cues ambience, music and effects to the action, and ends with a
finish pass (deflicker, inpaint, interpolation, upscale, export) plus a
one-line troubleshooting checklist. Pure standard library, deterministic.
"""

import os
from pathlib import Path

FORMULA = """LOCK THE LOOK [NAME] Ex Pip,7: round freckled face,gap teeth; copper bob,teal bow; mustard overalls,red scarf,big boots; #E8A33D/#0F766E/#B91C1C; head:body 1:3
1 SHEET front/side/back/3-4+6 expressions+hands/props; hero→upscale,refs/. Anchors verbatim: [face][hair][outfit][hex][proportion]
2 SHOT '[ANCHORS],[action/expression],[place],[ECU/CU/MS/WS+lens/move],[light],[style:2D cel] --neg morph,extra fingers,costume change,text,blur' 1 action,3-5s
3 HOLD same seed+hero ref wt.7-.9; LoRA/adapter if any(15-25 refs); freeze wardrobe/props/bg; storyboard; match pose/gaze/eyeline/dir; last frame=next first
4 SOUND 1 voice[age/pitch/accent/pace]+sample; record/TTS first,2.2w/s,.3s pause; animate to audio,lip-sync CU,cutaway on drift; ambience-24dB,music duck-12dB,SFX on action
5 FINISH denoise/deflicker,inpaint hands/face,interpolate24fps,upscale2x last;1080p H.264 16Mbps,AAC320k,-14LUFS
FIX drift:↑ref/LoRA↓motion|flicker:deflicker↓CFG|costume:anchors+neg|lip:regen waveform|mush:shorten"""


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(FORMULA + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
