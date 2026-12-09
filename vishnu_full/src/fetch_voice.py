"""Downloads the ElevenLabs voice takes (generated via the ElevenLabs connector) and writes audio/voice_timings.json.
Word timings are the character-aligned word times returned by ElevenLabs (shot-local, seconds from the start of each file)."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from script_data import LINES, NUM, ROOT
SPEED = 1.05   # allowed max voice speed-up (brief); applied with ffmpeg atempo in the mix
B = "https://elevenlabsusercontent.com/database/workspace/64c7a5d305af47f89fa916e38201a3f7/content_generation/"
SRC = {  # id: (session/generation, signature)
 "s01_n": ("WlWtmd5waCjfjnB3CfXZ/y8tAAIRzFmNorFx7dMZt", "ku3P2CAZ6rEBgQRgR5ttdQzvrU4="),
 "s02_n": ("UcScKNegq6zlNn63A5J7/N3Zo2r59sDS6IrDklJdU", "qwRm0mr6cguQOv2btOgi31o2f34="),
 "s03_n": ("KnvPT4LcKqx1hzqmnqbM/9gkU5zrWIpRn4eet3bsG", "vX83LjCdIUp4DicSGAk7II-GLDc="),
 "s04_n": ("EgsvM496WGnHtOnOxp4b/is47HVwtXQwVqOxmDEaY", "8PsEZQaNKecCePUN-fcGTPzt3j8="),
 "s04_m": ("2Q0GmU4ybBolPzfkOtNy/YgpeYe4oevI3sF4XrDYf", "zZifq21Om0221w2MG3OKVoSpcW0="),
 "s06_n": ("C01BpZPv6nuAYBNvdQlS/kXWLR8fcsJnWmEoxXoNi", "W8LLVCVeauiPyw1iArpYIzPAeGM="),
 "s08_n": ("EYsXzSUPP2SMkJfunMmd/y3sX7HSYsMwLTl5cpEHt", "HkPAEPSTHt0-eEGB73IAxIeigGI="),
 "s08_a": ("FE89jelvFBEk7qleAjTg/RzgAsyxcQhYPsGBvXdPx", "0_YlKHdCqxLia1guqtTA3B0W1y0="),
 "s09_n": ("dgXa25mDP2LIfJLNnqoD/jBgbsocmmm3DjRfK5Mh1", "18GGkp5Dyx95QVVqjyPxhGzjto0="),
 "s10_n": ("5pWkLtwl2w54XRSnsXSf/G87rR6ARxGUTi8TPfs9z", "AmQjIkZWc21SpmfYNca5j_okVos="),
 "s11_n": ("4sE4v0vpaLqmNvXxJ3QW/n63bpt34rx4Luc5T2Uts", "maTIxhPbUiGIcxC_w3mixNWff2E="),
 "s03_v": ("Xd3Av96emrEkvcSiGYWC/PcbTKjmRD8gj539aRBVV", "pFcIC3pa4EwWiXdplj27hIHGJ50="),
 "s06_v": ("RG5ixuxIj4YUqiTsEjOK/2bC658ZuVxuopPUGKPNw", "L8fWC9sKYKHKNz4r9ZX2ln0w26s="),
 "s10_v": ("EVkKqqz2bUDSQ8BCHnXl/OhSGSwf2n4Zl1v1K93ys", "WByovkhTZNi0Vc0TLB3d63wVHgE="),
 "s12_v": ("GlTalVia84VqxHDwAcBt/ovltHOTPcn4QvMkn0KMQ", "6Mej3uHOHSs-2B1NIZy_Y1imaDs="),
 "s12_n": ("7x3tU2vwokAPercDtYAb/WxkCETSHMuHpQ9jyX68O", "ATx7C6dwglzSTCtW17YYKGzZmwc="),
}
W = {  # "word:start-end" from the ElevenLabs alignment
 "s01_n":"In:.231-.24 Vishnu's:.32-.8 house:.96-1.12 there:1.2-1.28 is:1.44-1.6 one:1.68-1.84 rule::1.92-2.64 get:2.72-2.88 below:3-3.12 a:3.16-3.2 ninety-four,:3.28-4.16 and:4.24-4.32 Mama:4.427-4.64 throws:4.76-4.88 away:4.96-5.36 all:5.44-5.6 the:5.68-5.76 curry:5.8-6 in:6.04-6.08 the:6.16-6.24 house.:6.44-6.88",
 "s02_n":"Today:.378-.4 his:.48-.56 teacher:.64-.88 announced:.96-1.36 a:1.6-1.64 one:1.68-1.84 hundred:1.88-2.16 point:2.28-2.4 essay,:2.48-3.04 due:3.12-3.2 Friday.:3.28-3.973 The:4.027-4.08 topic::4.44-4.84 something:4.88-5.28 you:5.36-5.52 love.:5.6-6.16",
 "s03_n":"Vishnu:.24-.64 did:.8-.96 the:1.04-1.12 math.:1.32-1.8 Anything:2.08-2.48 under:2.56-2.8 a:2.84-2.88 ninety-four:2.96-3.84 meant:3.88-4.16 Mama:4.24-4.56 throws:4.68-4.8 away:4.88-5.28 every:5.36-5.76 bit:5.84-5.92 of:6-6.08 curry:6.16-6.32 in:6.4-6.48 the:6.52-6.56 house.:6.64-7.2",
 "s04_n":"His:.08-.32 mother:.4-.8 was:.96-1.12 very:1.2-1.52 clear.:1.6-2.08",
 "s04_m":"Ninety-four:0-.662 or:.755-.859 higher,:.952-1.509 or:1.892-2.101 every:2.218-2.438 pot:2.485-2.705 of:2.763-2.833 curry:2.926-3.204 in:3.239-3.309 this:3.355-3.506 house:3.564-3.936 goes:3.982-4.203 in:4.249-4.319 the:4.365-4.447 trash.:4.481-5.155",
 "s06_n":"Vishnu:.16-.48 stared:.56-.96 at:1-1.04 the:1.12-1.2 blank:1.36-1.52 page.:1.72-2.16 The:2.4-2.48 page:2.56-2.88 stared:2.96-3.28 back.:3.44-4.08 All:4.16-4.32 he:4.4-4.48 could:4.56-4.64 think:4.72-4.88 about:4.96-5.28 was:5.4-5.52 naan.:5.6-6.32",
 "s08_n":"So:.4-.56 he:.68-.8 searched:.92-1.12 for:1.2-1.28 help.:1.36-1.92 His:2.16-2.32 friend:2.4-2.64 leaned:2.72-2.96 over.:3.04-3.6",
 "s08_a":"Use:0-.244 Carnile.:.279-.813 It:1.196-1.335 won't:1.382-1.614 write:1.66-1.892 it:1.927-1.997 for:2.055-2.183 you.:2.252-2.485 It:2.868-2.995 just:3.053-3.216 asks:3.286-3.634 you:3.692-3.796 questions.:3.866-4.644",
 "s09_n":"The:.09-.25 first:.33-.57 question::.65-1.37 what's:1.61-1.85 something:1.93-2.25 you:2.33-2.49 love?:2.57-3.25 Vishnu:3.53-3.85 thought:3.93-4.09 about:4.17-4.41 it.:4.49-4.89 Then:5.13-5.29 he:5.45-5.53 started:5.61-5.93 typing.:6.13-6.57 And:6.81-7.05 every:7.13-7.45 word:7.61-8.09 was:8.17-8.33 his.:8.41-8.97",
 "s10_n":"Friday.:.24-1.04 The:1.28-1.44 essay:1.52-1.84 came:1.92-2.16 back.:2.32-2.96 Ninety-six.:3.04-4.32",
 "s11_n":"Vishnu:.16-.56 handed:.64-.96 his:1.04-1.12 mother:1.2-1.44 the:1.52-1.6 essay.:1.8-2.24 The:2.48-2.64 topic:2.84-3.04 was:3.12-3.28 something:3.48-3.68 he:3.8-3.92 loved.:4-4.56 It:4.8-4.88 was:4.96-5.04 about:5.12-5.36 her:5.44-5.52 chicken:5.6-5.84 curry.:5.92-6.48",
 "s03_v":"Oh,:.56-.92 fuck.:1.04-1.76",
 "s06_v":"Fuck.:.32-.88 I'm:1.12-1.44 so:1.52-1.92 fucked.:2.08-2.8",
 "s10_v":"Fuck:.24-.56 yeah!:.64-1.6",
 "s12_v":"Fuck,:1.84-2.52 this:2.72-3.04 is:3.36-3.76 so:4.16-4.64 good.:4.8-5.76",
 "s12_n":"She:.24-.4 read:.48-.64 it:.76-.88 twice.:1-1.64 Then:1.84-2.08 she:2.16-2.32 served:2.4-2.56 him:2.64-2.72 a:2.8-2.96 double:3.04-3.28 portion.:3.36-3.96 Turns:4.16-4.44 out:4.48-4.72 the:4.8-4.88 curry:4.96-5.2 wasn't:5.28-5.52 just:5.6-5.76 on:5.8-5.84 the:5.92-6 line.:6.32-6.68 The:6.72-6.88 curry:6.96-7.36 was:7.44-7.68 the:7.76-7.92 essay.:8-8.64",
}
VOICES = {"VISHNU": ("dAuRQBHDxe62y6tH8IBb", "Rohan/Rutik - Energetic & Young"), "NARRATOR": ("vxQ7rMGzpcpx92JgtzKr", "Jatin - Vibrant StoryTeller"),
          "ARJUN": ("WnqpigFkjCBYOKILKQaa", "Shivam - A Young Indian Accent"),
          "MAMA": ("QCzL5yD6UcwZgNMhRj6G", "Jyothi - Warm, Clear Indian English")}
def parse(s):
    out = []
    for tok in s.split(" "):
        w, rng = tok.rsplit(":", 1)
        a, b = rng.split("-")
        out.append((w, float(a), float(b)))
    return out
def caption_words(words):
    """spoken words -> caption tokens (numerals as digits, 'one hundred' merged)."""
    out, i = [], 0
    while i < len(words):
        w, a, b = words[i]
        core = w.strip(".,:;!?").lower()
        if core == "one" and i + 1 < len(words) and words[i+1][0].strip(".,:;!?").lower() == "hundred":
            out.append(("100" + words[i+1][0][len("hundred"):], a, words[i+1][2])); i += 2; continue
        m = {"ninety-four": "94", "ninety-six": "96"}.get(core)
        out.append(((m + w[len(core):]) if m else w, a, b)); i += 1
    return [{"w": w.upper(), "start": a / SPEED, "end": b / SPEED} for w, a, b in out]
if __name__ == "__main__":
    os.makedirs(f"{ROOT}/audio/voice", exist_ok=True)
    if "--skip-download" not in sys.argv:
        for lid, (path, sig) in SRC.items():
            url = f"{B}{path}/content.mp3?Expires=1796846400&KeyName=assets-cdn-key-1&Signature={sig}"
            subprocess.run(["curl", "-sf", "-m", "60", "-o", f"{ROOT}/audio/voice/{lid}.mp3", url], check=True)
    shots = {}
    for shot, lid, spk, text in LINES:
        f = f"{ROOT}/audio/voice/{lid}.mp3"
        dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]).decode()) / SPEED
        raw = parse(W[lid]); trim = max(0.0, raw[0][1] - 0.08)
        words = caption_words([(w, a - trim, b - trim) for w, a, b in raw])
        cur = shots.setdefault(shot, [])
        start = (cur[-1]["end"] + (0.05 if spk == "VISHNU" else 0.16)) if cur else 0.06
        cur.append({"id": lid, "shot": shot, "speaker": spk, "text": text, "file": f"audio/voice/{lid}.mp3",
                    "speed": SPEED, "voice_id": VOICES[spk][0], "voice_name": VOICES[spk][1],
                    "trim": round(trim, 3), "dur": round(dur - trim / SPEED, 3), "start": round(start, 3), "end": round(start + words[-1]["end"], 3),
                    "words": [{"w": x["w"], "start": round(start + x["start"], 3), "end": round(start + x["end"], 3)} for x in words]})
    flat = {x["id"]: x for v in shots.values() for x in v}
    json.dump({"estimated": False, "lines": flat}, open(f"{ROOT}/audio/voice_timings.json", "w"), indent=1)
    json.dump({"model": "eleven_v4 (narrator), eleven_multilingual_v2 (Mama, Arjun)", "note": "generated through the ElevenLabs connector, 1 take per line",
               "roles": {"NARRATOR": "Jatin - Vibrant StoryTeller (vxQ7rMGzpcpx92JgtzKr), model eleven_v4 with per-line direction tags ([intrigued, loud, ...]): vibrant, fast, expressive young Indian male, chosen because the first voices were too neutral",
                         "ARJUN": "Shivam - A Young Indian Accent (WnqpigFkjCBYOKILKQaa): relaxed young Indian male",
                         "VISHNU (reserved, no lines in this script)": "Rohan - Energetic & Young (dAuRQBHDxe62y6tH8IBb): bright young Indian-English voice",
                         "MAMA": "Jyothi - Warm, Clear Indian English (QCzL5yD6UcwZgNMhRj6G): middle-aged Indian-English woman, warm and clear"},
               "unused_alternate_takes": "earlier narrator takes (Alex Carter, Vishesh, Shivam) remain on the ElevenLabs flow 4C2yhOi8rPx2ljcNgHA2"},
              open(f"{ROOT}/audio/voice_map.json", "w"), indent=1)
    print("ok")
