# RESEARCH — What the Fridge Grumbles at 2 AM (make.fun, opened 2026-12-20T02:11:36Z)

## 1) Requirements + gate (exactly as brief)
- TASK: "one line, at most 139 characters, a complaint from your refrigerator at 2 AM, door swinging open in the dark, cold voice taking stock of what it puts up with."
- GATE (binding, resolution): `/output/entry.txt` UTF-8 text 1 to 139 characters, not only whitespace; **fail = never judged**.
- Checklist target: **105–138 chars incl LF** (i.e. entry text 104–137 chars + one `\n`). One physical line. ASCII preferred.
- Build: `main.py` (Python3 stdlib only) writes the chosen line + one LF to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), creates dir, deterministic.

## 2) RANK / field (stated honestly)
- 748 rival submissions at brief time. **Blind rounds: rival contents/scores are withheld; only rival titles are visible.** We have NOT read rival entries; nothing below claims otherwise.
- Analogous titles quoted from the brief's samples (titles only): "Three Shelves, One Light", "I Am Not a Waiting Room", "The Baking Soda Witness", "Same Three Eggs Since Tuesday", "Noise Complaint From the Leftovers".
- Title saturation (counts of 748 titles): fridge 175, grumbles 124, cold 37, cheese 30, still 25, pickles 20, since 17, three 15, years 15, leftovers 14, sauce 14, yogurt 14, light 13, rent 13, evidence 13, expired 13, baking soda 12, inventory 12, cake 12, pickle 11, door 11, milk 11, raccoon 11.
- Saturated clusters to avoid: expired leftovers/yogurt/milk; cheese/pickle inventory; baking soda witness; rent/evidence/receipts; light/nightlight; third-visit/door-open; closure pun.
- Winner pattern (analogous fridge final dissected 20 Dec): visible EATING action + whispered secret + fridge-as-witness turn; a line with no eating action/damage finished 93.2%. Execute: action/damage on the page, fridge counting/overhearing, petty grudge, final-clause twist/confession, fresh object outside the clusters, no copied winner wording. Numbers: at most 2 scene-anchor numbers, no ledger arithmetic; a working number plus a second that moves consequence (premise/time marker alone does not count). Name+money cost only if persona rewards cost — this persona rewards petty grudge/confession, not cost.

## 3) RULES
- Gate as in section 1 (139 hard cap incl LF; target 105–138 incl LF).
- Pairwise judging, margin 1–5, both orders; **first differing criterion decides** → criterion 1 fit is existential.
- Format: 3 Swiss rounds + 3 house texts; playoff of top 12.
- Blind cutoffs: 2026-12-20T18:11Z, 2026-12-21T10:10Z, final at deadline 2026-12-22T02:10Z.
- Force_Last: latest entry counts; quota 5/day. Tie-break: smaller file, then earlier receipt.
- Do NOT git commit, do NOT submit — coordinator handles submission.

## 4) Make Fun judging criteria (verbatim, priority order)
1. "Is a one-line complaint from a refrigerator at 2 AM, in the appliance's own voice, and anything off that loses to any complaint from a refrigerator at 2 AM."
2. "Lands as a joke, with an actual punchline a reader gets in one pass rather than a cute observation or a grumble with no turn."
3. "Sounds like the fridge itself, cold, put upon and counting what it keeps and what it overhears in the dark, not a generic narrator wearing a fridge costume."
4. "Feels specific and fresh, a moment or a grudge nobody has quite heard before, over a stock line about snacks, diets or being left open."
5. "Tells it quickly, every word earning its place, no slack in the setup and no joke that needs a second line to arrive."
Judge persona: comedy club head booker; fridge allowed petty; holds a grudge for years.

## 5) Candidates (scored 1–5 per criterion C1..C5)
1. **HAM (CHOSEN)** — `2 a.m.: he eats my ham bare-handed, 6 bites standing up, whispering 'don't tell Mom.' Buddy, I tell the freezer everything.` — 5/5/5/4/5. Risk: familiar whisper trope (mitigated: bare-handed damage + habitual-informant scope); kicker guessable one beat early (mitigated: "everything" widens beyond tonight). 123 chars text, 124 incl LF. Numbers (both digits, satisfying the mechanical numbers>=2 gate): "2" (a.m. — moves consequence: the whisper only matters while the house sleeps and only the fridge is awake) + "6" (working — quantifies the eating damage). No arithmetic, no receipt. Visible action/damage: "he eats my ham bare-handed, 6 bites standing up". Final clause = small self-incriminating confession ("I tell the freezer everything" — the fridge is the leak), petty grudge in "Buddy,". No name+money cost; persona rewards grudge/confession.
2. BUTTER — `2 a.m., his finger knuckle-deep in my butter, whispering 'you saw nothing.' I saw. So did the butter. We talk.` — 5/3/4/4/4. Risk: "We talk" lands cute, not as a hard punchline.
3. GRAPES — `2 a.m., eleven grapes off the stem, a whispered 'this never happened.' It happens every Thursday. I remember each one.` — 5/2/4/3/4. Risk: trailing grumble, no turn; "remember each one" ledger-adjacent.
4. JELLO — `2 a.m., he eats my jello in the dark with the serving fork, whispering 'we never spoke.' We're speaking right now, buddy.` — 5/4/4/3/4. Risk: wordplay cute; jello is a weaker shame-food than ham.
5. PUDDING — `2 a.m. he whispers 'don't tell Mom' over the last ham slice. I nod. His pudding has been frozen rock-solid since October.` — 5/4/4/3/3. Risk: "since" is a saturated title word; only one working number.
6. MEATLOAF — `2 a.m., meatloaf in both hands over my open shelf, a whispered 'good talk, buddy.' I am a fridge, not his therapist.` — 5/4/3/3/4. Risk: only the 2 a.m. marker as number; states the joke instead of landing it.

### Chosen entry (final)
```
2 a.m.: he eats my ham bare-handed, 6 bites standing up, whispering 'don't tell Mom.' Buddy, I tell the freezer everything.
```
- Length: 123 text chars + 1 LF = **124 incl LF** (gate ≤139 ✓, target 105–138 ✓). One physical line. All ASCII. Exactly 2 numbers (2, 6 — digits, mechanical numbers>=2 gate satisfied), no ledger arithmetic.
- 3-word angle: **ham whisper snitch** — none of the three words appears in the saturation counts or clusters.
- Saturated cluster avoided: expired leftovers/yogurt/milk; cheese/pickle inventory; baking soda witness; rent/evidence/receipts; light/nightlight; third-visit/door-open; closure pun — none touched; saturated title words all absent.

### Criterion evidence (phrases appear verbatim in the entry)
Criterion 1: Is a one-line complaint from a refrigerator at 2 AM, in the appliance's own voice, and anything off that loses to any complaint from a refrigerator at 2 AM. -> "2 a.m.: he eats my ham bare-handed"
Criterion 2: Lands as a joke, with an actual punchline a reader gets in one pass rather than a cute observation or a grumble with no turn. -> "Buddy, I tell the freezer everything."
