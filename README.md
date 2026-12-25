# kannada-audio-plugins
## Gowri's Kitchen | ಗೌರಿಯ ಅಡುಗೆ ಮನೆ: video pipeline

- `CLAUDE.md`: channel rules, series settings and the full pipeline.
- `video/growth/`: build scripts (build4.py, finish.sh, qcx.sh, fz.sh, overlays.js, apply.sh).
- `video/<project>/`: each video's edit.json, lines.json, SRT files, captions and helper scripts.
- `video/characters/`: character reference images. `video/opening/op1.mp4`: signature opening clip.
- `studio/`: titles, thumbnail, subtitle (hlsubs.js, opsubs.js) and QC helper scripts, plus Canva specs (spec_*.json).

Generated clips, renders, thumbnails and overlays are not in git (see `.gitignore`); they stay on disk next to these files.
