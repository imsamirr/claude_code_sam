date: 2026-12-02
task: COM469 v1 (H1), chat + 5 review platform notes
source: chat and review platform
quote (chat): "The editing for the text needs to be changed. Its way too big and its hard to see some scenes because the text is blocking the scene" / "You need to learn how to transition the scenes properly" / "PLease watch and analyze frame by frame the Hike-Footwear ad I sent you in the reference. Learn everything you can about that ad. Its very importnat" / "I noticed a few glitches. Fix that"
quote (platform): 0:05 "theres a character that randomly disappears here" · 0:34 "The way the 68 flashes is not good" · 0:49 "The couple in the background randomly disappears. Not smooth" · 2:21 "Here should be animated scene of a really supportive insole" · 2:23 "the foot looks like its falling forward. Fix the back of the shoe so the heel doesn't look too thick"
quote (brief comment, 2026-12-01, which I had not read: I fetched the brief's comments only as a preview): "study it frame by frame. I want you to replicate this EXACT same style of ad but for our story. Follow the exact same editing style, and keep the voiceover the same accent, but make it a woman ... Understand the background music for each frame as well. Use our White/Blue shoes for this ad."

what I had wrong in v1 (measured against the reference at 2.5 and 5 frames per second, project reference/REF_breakdown.md "Frame-by-frame study"):
1. Captions. v1 used the house caption (bold 83 px in white boxes, 2-4 words). The reference uses small sentence-case text (about 38 px at 720 wide), white with a soft shadow and no box (black on white boxes only during the hook), one clause per caption, at about 56 % of the height.
2. Transitions. The reference is hard cuts only, but every cut lands on the first word of a clause and the caption changes on that same frame; a caption never runs across a cut, and every clause gets its own picture or a new angle of the same scene. In v1 the caption changed 2-3 times inside a shot and ran across cuts ("hurt.' She laughed and" sat over three pictures; "68" flashed on its own), so the cuts read as random.
3. Glitches. Background people popped out in two clips, and several clips ended in a drifting close-up or an odd pose (the last second of an 8 s clip).

fix (v2): edit/capref.py (reference-style captions planned per shot); h1c and p2a regenerated with "every background person stays visible"; an animated insole scene (p4m) and a level, upright cutaway (p4i2) replace the two pinned shots; in-points moved off clip tails; whole cut scanned at 3 fps.

rules:
1. Read every comment on the brief page in full (notion-get-comments on the Brief relation), not only the preview in the fetch. The user's instructions for the task live there.
2. The caption style comes from the task's reference, measured (font size as a share of the width, position, box or no box, words per caption, when it changes). The house caption is only for tasks whose reference uses it.
3. A caption belongs to one shot: it appears on the cut and is gone by the next cut. Plan captions per shot (one clause each), never from a free-running word chunker.
4. A scene change happens on the first word of a clause. A single word or number never gets a caption of its own ("68").
5. Generated clips: write "every background person stays visible the whole time, nobody appears or disappears, fixed camera" in each motion prompt with a crowd or passers-by, and never use the last second of a clip.
6. Before delivery, scan the whole cut at 3 frames per second for people or objects that pop in or out, not only at the cuts.
7. Mechanism lines ("supportive insole", "holds its shape") get an animated mechanism picture, as the reference does for each feature, and an anatomy cutaway stands level and upright.
8. The team's "White/Blue" shoe is the navy pair with bright-blue accents (brand.json).
scope: all (rules 1-6), cartoon ads (rule 7)
