# Candidates — One Line From Your Suitcase After the Trip

Slug: u-mellow-orca-60-1687-one-line-from-your-suitcase-9af31c1d
Gate: /output/entry.txt UTF-8, one line, 1-160 characters. $2, top 10.
Fee: FREE verified — kit download fee=null; `makefun fee show` HTTP 404
no_entry_fee "free to enter".

Judge criteria (RULES.txt / competition.yaml, in order):
C1 line spoken by a suitcase right after a trip, specific grievance only
   a suitcase would have; anything else loses.
C2 makes anyone who travelled with a suitcase feel accused immediately.
C3 deadpan, tired voice, no winking, no stage directions.
C4 compact and clean.
C5 avoids generic travel complaints with no twist, direct confessions
   with no suitcase voice, lines that need context.

Method (copywriter SKILL.md): 25 candidates written before choosing —
winners hide in 15-25, clarity over cleverness, 5-pass edit (structure,
cuts, clarity, voice aloud, power). Method (eval-frameworks SKILL.md):
criterion-sliced rubric C1-C5, head-to-head between finalists, never
aggregate-only.

## 25 candidates
1. You sat on me to close the zip, then left me unopened by the door for a week. The dirty socks are yours now.
2. Eight days by the door, still packed. Your souvenirs have seen more of this house than I have.
3. You packed four outfits for imaginary dinners and still sat on me to close the zip.
4. I carried the snow globe home in my ribs so you could leave me unopened by the door.
5. Nice trip. I saw the airport floor, the carousel, and now this hallway for a week.
6. You dragged me home on one wheel and left me packed by the door. Great teamwork.
7. The zip remembers your knee. The hallway remembers the rest of the week.
8. Still packed, still by the door. The dirty laundry and I are in a committed relationship now.
9. You needed three pairs of shoes, a snow globe, and my broken wheel to learn nothing.
10. Unpack me or don't. The damp swimsuit has already made its decision.
11. I held your souvenirs like a hostage negotiator and got left in the hallway.
12. Fourteen kilos of souvenirs, one broken wheel, eight days unopened. You're welcome.
13. You sat on me in the hotel, dragged me through two airports, and ghosted me by the door.
14. My wheel died on the carousel so your fridge magnets could live. Unpack them.
15. Still full of clothes you never wore. Still by the door. Still somehow my fault.
16. You packed for a version of you that irons. I carried her shoes home.
17. The airport threw me, security searched me, and you left me packed. I know who hurt most.
18. Open me before the wet towel starts charging rent.
19. I have been home a week and still haven't been unpacked. The souvenirs are feral now.
20. You zipped a week's dirty laundry inside me and called it dealing with it later.
21. One wheel, two airports, three snow globes, eight days by the door. Do the math.
22. Your clean clothes came home dirty and your dirty clothes came home sealed. I live here now.
23. I survived baggage claim to become hallway furniture with a zip.
24. Thanks for the trip. I especially liked being sat on, searched, and abandoned packed.
25. Unzip me. Whatever that smell is, it's been patient longer than I have.

## Head-to-head (criterion-sliced)
Finalists: 1, 3, 10, 20, 23.
- C1 specific suitcase grievance: 1 stacks two grievances only a
  suitcase has — sat on to force the zip shut (overpacking) AND left
  unopened by the door for a week (the judge persona's exact wound).
  3 has only the zip; 10 only the damp swimsuit; 23 is a metaphor,
  grievance implied; 20 has the laundry but no door/week.
- C2 accused immediately: 1 and 3 open with "You sat on me" — the
  traveller is the defendant in word two. 10/23 accuse nobody.
- C3 deadpan tired: 1 flat report + flat sentence. 10 slightly
  winking ("made its decision"), 23 winks ("furniture with a zip").
- C4 compact: 23/10 shorter, but C4 ranks below C1-C3; 1 at ~110
  chars is still clean, no padded word.
- C5 twist, not generic: 1's landing — ownership of what's sealed
  inside transfers to you — is the quiet part said out loud.
Winner: 1, after second-pass edit (see main.py): "dirty socks" ->
"whatever's fermenting in here" (broader recognition: everyone has
sealed laundry; fermenting is the tired, specific verb), and the
ownership punch kept as the last five words.

## 3x analysis
1. Criteria/judge: C1 hard filter — suitcase voice + specific
   grievance; C2 accusation; pairwise vs generic "I hate airports"
   lines, the double grievance wins C1 before style is weighed.
2. Winning pattern/differentiation: field will cluster on single
   beats (unopened-by-door alone, souvenirs alone, broken wheel).
   Stacking overpacking-force + unopened-week + sealed-laundry
   consequence in one deadpan report differentiates without length.
3. Build weaknesses: two-sentence line risks C4 vs shorter rivals;
   mitigated by cutting every non-load-bearing word (5-pass edit).
   "Fermenting" risks gross-out over deadpan; kept because it is
   reported flat, not performed.

## 3x file review (done before submit)
1. Compliance vs criteria/rules: one line, suitcase voice, 1-160
   chars, no explanation/stage direction in entry.txt.
2. Entry file contents: main.py run locally, /output/entry.txt
   byte-checked (length, one line, UTF-8, no trailing newline issue).
3. Package: README with 3 make.fun badges (competition/rank/reward),
   MIT LICENSE, CANDIDATES.md; fresh clone diff-clean vs local.
