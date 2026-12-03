# edits-

Instagram Reels editing toolkit (1080×1920, 30 fps).

| Tool | Job | Where |
|---|---|---|
| Remotion | animated titles / graphics | `studio/src/` (`Title` composition) |
| HyperFrames | AI background (green screen) removal, HTML video | `npx hyperframes` in `studio/` |
| FFmpeg | cutting, joining, audio loudness, burning captions | system |
| whisper.cpp | auto captions (`base.en` model) | `whisper-cli` on Mac |
| yt-dlp | pulling your own Reels | system |

Setup on a Mac: `./setup-mac.sh`

`samples/test_reel.mp4` is the end-to-end test: Remotion title → HyperFrames cutout
over a new background → whisper.cpp captions → FFmpeg assembly at -14 LUFS.
