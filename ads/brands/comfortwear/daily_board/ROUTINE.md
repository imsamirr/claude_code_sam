# Daily ad research board: routine prompt

Comfort Wear daily ad research board. Repo imsamirr/claude_code_sam. First run
`git fetch origin claude/clever-albattani-90x4ya && git checkout claude/clever-albattani-90x4ya`;
commit and push only to that branch (`git push -u origin claude/clever-albattani-90x4ya`). Read CLAUDE.md:
StefanBrain writes every word of copy; you never write or rewrite copy.

Board artifact: https://claude.ai/artifact/SBHzwP1JWfWUkE7BEZuGkp (details in
ads/brands/comfortwear/daily_board/README.json). Steps:

1. `python3 ads/daily_inspo.py pull` -> writes daily_board/site/days/<today>.json (top new image ads, US/English,
   launched in the last 21 days, running 4+ days, growing impressions; 12 footwear + 12 health & wellness,
   max 2 per brand, none shown on earlier days). If Atria fails (401/429), retry once, then stop and say so.
2. Make a contact sheet of today's thumbnails and LOOK at every ad. For each, write research notes
   {id, format, why, angle} where angle is a key from daily_board/winning_angles.json (pick the angle that fits
   the ad's format best; spread the angles). Save as daily_board/notes_<today>.json.
3. Ask StefanBrain for one hook (headline) + one opener line per ad, written for Comfort Wear in that ad's
   format on the chosen winning angle: `python3 ads/stefanbrain.py write --brand comfortwear --session daily-ad-board
   --kind text --brief <brief file> --out daily_board/sb_<today>.json`. The brief gives facts only: each ad's
   format, why it works, its headline, our angle (name, persona, core, source winners), the current offer
   (Holiday Sale 60% off sitewide, $59.95, free gifts, free shipping, 30-day money-back guarantee) and the claims
   rules below. Ask for JSON [{id, headline, opener}].
4. Check every line against the rules. Approved: 30-day money-back guarantee, 500,000+, HSA/FSA eligible,
   doctor-recommended, podiatrist-recommended. Never: orthopedic approved, cure/heal/treat/relief/pain-free/
   instant relief, prevents/fall prevention, durability or absolute promises ("never", "always"), extra-wide /
   wide toe box (roomy is fine), fit promises, shipping speed, deadlines/scarcity/BOGO, invented reviews,
   stats, counts or demand, "certified", competitor names, joint/knee/alignment effects, body weight, asserting or
   asking about the reader's condition, duplicate headlines. Teacher persona paused. Send breaks back to
   StefanBrain in the same chat (`python3 ads/stefanbrain.py followup --brand comfortwear --chat <chat id from step 3> "<message>"`) with the reason; repeat until clean.
5. Merge: build [{id, format, why, angle, hook, opener}] and run
   `python3 ads/daily_inspo.py merge <file>` (also refreshes days/index.json).
6. Republish the board: Artifact publish with url https://claude.ai/artifact/SBHzwP1JWfWUkE7BEZuGkp (read it first),
   file_path daily_board/site/index.html, and files {"days/<today>.json": ..., "days/index.json": ...}
   (old days are kept). Do not pass capabilities (keeps db). Then read the "picks" collection
   (ArtifactData list) and write the ads the user marked "build" (with notes) to daily_board/picks_<today>.json.
7. Commit (data + notes + StefanBrain answers) and push. If StefanBrain was unreachable after one retry, publish
   the ads without hooks and say so at the top of the summary; never fill hooks yourself.
8. Finish with a 3-line summary: ads found/kept, StefanBrain rounds, picks the user marked "build" so far.
