# Audio plan - Mum can't find out

## Voices (ElevenLabs, model eleven_v4, one fixed voice per character for the whole series)
| Character | Voice | Voice ID | Notes |
|---|---|---|---|
| Narrator | George | JBFqnCBsd6RMkjVDRZzb | warm British male, same in every video |
| Leo | Harry | SOYHLrjzK2X1ezoPC6cr | young, anxious teen energy |
| Mum | Freya | oVXQ3H21hRI9OtM4YH5K | Swedish-accented English (series requirement) |

Lines are placed per audio/voice_timings.json (start/end per line, word timings, no overlaps).
Mum's line 3 (offscreen, shot 2) is low-passed (3.2 kHz) and -1.5 dB to sound like it comes from another room.

## Lines
See voice_timings.json: 13 lines (narrator 1,2,5,6,7,9; mum 3,8,10,12; leo 4,11,13).

## SFX
29 generated sound-effect files in sfx/, 37 placements (sfx_schedule.json), gains -7..-15 dB, 0.1 s fades.
Placement and gains are in tools/mix.py.

## Music
None generated. audio/music/ is intentionally empty. No ducking was needed.

## Master
tools/mix.py: adelay + amix, two-pass loudnorm (I=-14 LUFS). mixed_master.wav is 48 kHz stereo, 35.0 s.
The FINAL AAC encode applies -0.5 dB and a 0.15 s fade so the last 0.3 s is silent; measured -14.6 LUFS, TP -2.0 dBTP.
