"""[AI-assisted] Camera moves (zoom/pan on the 1080x1920 stills) + which still plays when. Edit here, then run make_timeline.py.
Zoom z>=1 (1.0 = whole frame). Centre (cx,cy) is the crop centre as a fraction of the still (0..1). Moves are linear-eased (ease_in_out).
`cue` = (beat, word, occurrence_index) -> segment starts when the narrator says that word; None = start of the beat.
`xfade` = dissolve seconds INTO this segment (0 = hard cut)."""
BEATS = {1: "It's December. My Common App essay is completely empty.",
         2: "Then my fucking friend texts me. He says he spent two months on his.",
         3: "Two months. Meanwhile I've been staring at the same fucking blinking line for twenty fucking minutes.",
         4: "You are so fucking desperate right now, so you type in a search asking how to write a common app essay, and Carnile pops up. You click the link, and boom. It asks you straight questions.",
         5: "I answer. Then it asks why. I answer again. Somehow I'm writing, and every word is mine.",
         6: "A couple of hours later, it's done. So I text him: how long did yours take?",
         7: "He says, two months. Of thinking about starting."}
SEGMENTS = [
 dict(still="shot_01a_hook_wide", beat=1, cue=None, z0=1.00, z1=1.05, c0=(0.50, 0.50), c1=(0.50, 0.46), xfade=0.0, note="hook, slow push-in (A of the zoom)"),
 dict(still="shot_01b_hook_close", beat=1, cue=("My", 0), z0=1.00, z1=1.10, c0=(0.50, 0.45), c1=(0.52, 0.40), xfade=0.5, note="dissolve A->B, keeps pushing toward his face (B of the zoom)"),
 dict(still="shot_02_friend_text", beat=2, cue=None, z0=1.00, z1=1.14, c0=(0.50, 0.55), c1=(0.52, 0.50), xfade=0.0, note="push toward the phone"),
 dict(still="shot_03a_cursor", beat=3, cue=None, z0=1.00, z1=1.30, c0=(0.50, 0.45), c1=(0.22, 0.42), xfade=0.0, note="slow zoom onto the blinking cursor"),
 dict(still="shot_03b_hypnotized_left", beat=3, cue=("same", 0), z0=1.06, z1=1.06, c0=(0.62, 0.48), c1=(0.50, 0.48), xfade=0.4, note="camera side-to-side (1/2): drift left->right on his left side"),
 dict(still="shot_03c_hypnotized_right", beat=3, cue=("twenty", 0), z0=1.06, z1=1.12, c0=(0.50, 0.48), c1=(0.40, 0.48), xfade=0.6, note="camera side-to-side (2/2): dissolve to right side, keep drifting"),
 dict(still="shot_04a_search_typing", beat=4, cue=None, z0=1.00, z1=1.08, c0=(0.50, 0.45), c1=(0.45, 0.43), xfade=0.0, note="typed search query on screen"),
 dict(still="shot_04b_search_results", beat=4, cue=("Carnile", 0), z0=1.04, z1=1.16, c0=(0.50, 0.50), c1=(0.46, 0.52), xfade=0.0, note="results load, push to the highlighted Carnile link"),
 dict(still="shot_04c_carnile_questions", beat=4, cue=("click", 0), z0=1.00, z1=1.12, c0=(0.55, 0.45), c1=(0.70, 0.45), xfade=0.25, note="click -> Carnile page, drift to the question side"),
 dict(still="shot_05_writing", beat=5, cue=None, z0=1.00, z1=1.16, c0=(0.50, 0.55), c1=(0.42, 0.52), xfade=0.0, note="typing happily, slow push in"),
 dict(still="shot_06_done_evening", beat=6, cue=None, z0=1.00, z1=1.10, c0=(0.50, 0.50), c1=(0.52, 0.58), xfade=0.0, note="light changed, clock, texting the friend"),
 dict(still="shot_07a_reply", beat=7, cue=None, z0=1.00, z1=1.10, c0=(0.52, 0.50), c1=(0.52, 0.50), xfade=0.0, note="friend's reply bubble"),
 dict(still="shot_07b_friend_blank", beat=7, cue=("Of", 0), z0=1.00, z1=1.18, c0=(0.62, 0.58), c1=(0.28, 0.55), xfade=0.0, note="twist: hard cut, slow pan to his BLANK laptop"),
]
GAP = 0.35        # silence between beats (s)
LEAD = 0.3        # silence before first word (s)
TAIL = 1.4        # hold on the last still after the voice ends (s)
FPS = 30
