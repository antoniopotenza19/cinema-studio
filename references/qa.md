# Delivery check

Check the exported file. The project file can be perfect and the export wrong.

## Measured

```sh
python scripts/check_export.py final.mp4 1080x1920 30 450 --audio
```

Arguments: file, size, fps, number of frames. `"errors": []` with exit code 0 means size, frame count, cadence and audio presence match. It says nothing about quality: two identical frames can have perfect timestamps.

Measure loudness and true peak after encoding. For social: −14 LUFS integrated, −1.5 dBTP maximum.

## Watched

Watch the whole film three times: once muted, once with sound, once on a phone. Then step frame by frame through entrances, contacts, anything that passes in front, and every cut.

- **Story.** A person who has not seen the brief can say what it shows and why.
- **Geometry.** Contacts, scale, shadows and reflections hold. Nothing flickers, duplicates or passes through.
- **People.** Hands, faces and eyelines hold across cuts.
- **Screens and text.** Names, units, numbers and spelling match the source. Readable on a phone. One cursor. No credentials, addresses or customer data.
- **Honesty.** Demo data is labeled. Nothing appears that the brief did not supply.
- **Rights.** Every image, model, font, sound and track has a source and a license.

## Report

| Timecode | Expected | Observed | Fix | Retest |
| --- | --- | --- | --- | --- |
| 00:04:12 | cup touches table | 3 mm gap | lower on Z | passed |

End with what was **not** checked. A technical pass is not permission to publish: that is gate 5, and it belongs to the owner.
