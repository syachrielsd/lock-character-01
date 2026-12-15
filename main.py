#!/usr/bin/env python3
"""Lock the Character, Lock the Look - reusable AI video formula."""
import os
import stat

ENTRY = """1) Anchor verbatim: Milo,8, round tan face, 3 left-cheek freckles, copper curls, teal hoodie #0E7C7B, mustard cap #E9B44C backwards, red sneakers, 4-head body, flat 2D. Sheet front/3-4/profile/back+6 expressions+4 poses, seed4217 9:16, ref each time; LoRA/adapter 0.7 if offered; lock wardrobe/props/palette, vary action.
2) Shot: [camera:1 move][anchor][action+expression][place, max3 props][3200K light][style] Neg: extra fingers,morphing face,outfit change,text,watermark. 4-6s; bridge last=next start; cut on action.
3) Voice: same TTS ID every scene, boy 150wpm pitch+2 speed1.0; lines max12 words, 0.4s pauses; dialogue first, lip-sync, mouth shut in pauses; ambience-28dB music-22dB SFX on action; master-14LUFS/-1dBTP.
4) Finish: 720x1280, upscale clean 2x, never re-render; interpolate 24fps, deflicker/denoise, drift=re-anchor from sheet; H.264 24fps 16Mbps AAC320kbps.
5) Re-roll if freckles/cap/hoodie hex or voice shifts or lips move in silence; pass: 3 stills read as same Milo."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(ENTRY)} chars")

if __name__ == "__main__":
    main()
