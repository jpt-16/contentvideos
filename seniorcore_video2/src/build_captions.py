"""[AI-assisted] Caption text per shot (shared by build.py and make_timeline.py)."""
C_DEC = "IT'S DECEMBER. MY ESSAY IS EMPTY."
C_2 = "THEN MY FUCKING FRIEND TEXTS ME. HE SPENT 2 MONTHS ON HIS."
C_3 = "TWO MONTHS. MEANWHILE I'VE BEEN STARING AT THE SAME FUCKING BLINKING LINE FOR 20 FUCKING MINUTES."
C_3S = "TWO MONTHS. I'VE BEEN STARING AT THIS FUCKING BLINKING LINE FOR 20 FUCKING MINUTES."
C_END = "“TWO MONTHS. OF THINKING ABOUT STARTING.”"
SHOTS = [  # file, script time, what it shows, caption used, note
 ("shot_01a_hook_wide", "0-3s", "Wide: overwhelmed at desk, blank doc (0 words), dim late afternoon", C_DEC, "A of the slow zoom (wide)"),
 ("shot_01b_hook_close", "0-3s", "Closer: worried face + blank screen", C_DEC, "B of the slow zoom (close)"),
 ("shot_02_friend_text", "3-10s", "Phone in hand, friend text bubble 'I spent 2 months on my essay', eyebrows up", C_2, "single still"),
 ("shot_03a_cursor", "10-20s", "Extreme close-up of blank page + blinking cursor", C_3S, "start: slow zoom in on cursor (caption shortened from: " + C_3 + ")"),
 ("shot_03b_hypnotized_left", "10-20s", "Character from his left side, hypnotized, headphones on, laptop glow", C_3S, "A of the side-to-side move"),
 ("shot_03c_hypnotized_right", "10-20s", "Same pose from his right side", C_3S, "B of the side-to-side move"),
 ("shot_04a_search_typing", "20-32s", "Search bar with typed 'how to write common app essay'", "YOU'RE SO FUCKING DESPERATE, YOU SEARCH \"HOW TO WRITE COMMON APP ESSAY\".", "single still (caption = first part of script caption)"),
 ("shot_04b_search_results", "20-32s", "Results loaded, Carnile link highlighted teal", "CARNILE POPS UP.", "single still (caption = middle part of script caption)"),
 ("shot_04c_carnile_questions", "20-32s", "Carnile page, question bubbles + his short answers", "YOU CLICK IT AND IT JUST ASKS YOU QUESTIONS.", "single still (caption = last part of script caption)"),
 ("shot_05_writing", "32-44s", "Relaxed typing, doc full of blurred doodle text, 412 words, small Carnile window", "I ANSWER. IT ASKS WHY. SOMEHOW EVERY WORD IS MINE.", "single still"),
 ("shot_06_done_evening", "44-54s", "Evening, lamp, clock hours later, finished doc, texting friend", "A COUPLE OF HOURS LATER, IT'S DONE. I TEXT HIM: HOW LONG DID YOURS TAKE?", "single still"),
 ("shot_07a_reply", "End", "Phone close-up: friend reply 'two months. of thinking about starting.'", C_END, "A (twist, reply)"),
 ("shot_07b_friend_blank", "End", "Twist: friend (mustard hoodie) at desk, laptop open on BLANK doc (0 words)", C_END, "B (twist, reveal)"),
]

CAPTIONS = {r[0]: r[3] for r in SHOTS}
