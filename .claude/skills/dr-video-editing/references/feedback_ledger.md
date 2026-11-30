# Feedback ledger (every user note → the rule it became)

Last consolidated: 2026-11-30 (new notes since then are in ../feedback/*.md: read them too).

Read this before every edit. Newest first inside each block. Format: date · quote (short) · rule · applies to.

## Standing process rules
- 2026-11-30 · "figure out how to do all this without asking me for permission… my job will simply be to review" · No questions in deliveries: decide, do, state the decision in one line. Newest instruction wins and is applied to every ad it reaches. Only credentials, plan limits, PR merges and switched-off connectors go to the user. · all
- 2026-11-30 · "I want CLAUDE to watch the reference videos attached, do learnings, and also direct the scenes. Stefanbrain will write the copy." · Claude = reference study, learnings, hook design, scene direction, edit, visual QA. StefanBrain = copy only (hooks, VO, on-screen words, claims check). Supersedes the older "StefanBrain analyses/directs/QAs" rules below. · all
- 2026-11-30 · First review round (72 notes): see ../feedback/2026-11-30_ALL_review-round-1.md for the 15 rules (hook text small + 0:03, no redundant top text, subtitles never cover the subject, Pixar = 100 % Pixar + emotional story + unique scenes + 1080p, literal readable shots, Holiday Sale offer, learn from 45 %+ hooks). · all
- 2026-11-30 · "You can follow his unethical copy push. I want you to be an aggressive direct response video editor" · Aggressive by default (house_style.md "Aggressive DR"): villains, fear of loss, urgency, dramatized stories, every backed claim up front. Still no fabricated stats/reviews/cure claims presented as real (deceptive and gets ads disapproved). · all
- 2026-11-30 · "When you read the weekly ad account analysis, I also want you to be learning from our winners, competitor winners, and you go view our competitors editing to become better" · Weekly self-study: watch our top winners + 3–5 competitor winners frame by frame, log their editing in editing_library.md, promote proven techniques into house_style.md. · all
- 2026-11-29 · "Any note I provide you, you need to take this feedback and learn from it. Update your direct response video editing skill" · After every note: fix, log here, promote general rules to house_style.md, commit. · all
- 2026-11-29 · "I need you to make sure you can FULLY edit videos WITHOUT my permission… fully autonomously" · Never stop to ask for creative approval; decide, then report the decisions. Only stop for things that need the user's account (credentials, payments, a connector). · all
- 2026-11-29 · "Make sure to always use Stefanbrain to analyze the brief, analyze competitor/reference video, create shot-list, do QA" · StefanBrain in steps 2 and 6 of the pipeline, every task, no exceptions. · all
- 2026-11-29 · "Everytime the brand skechers is mentioned, you will need to blur their logo (ONLY their logo… Do NOT hide their shoes)" · references/skechers_blur.md; QA every Skechers shot frame by frame for missed logos. · all ads incl. COM429 v2
- 2026-11-29 · Board workflow: tasks with V-Editor "Claude" in To Do are mine; finished → In Review; when dragged to Ready to Launch → upload full files to the concept's Drive folder + link in the task comments. · all
- 2026-11-29 · Spanish translations: "keep the EXACT same video and scenes, but change the voiceover only + captions… same gender… must always sound like a real person… Keep the SAME editing" · references/spanish_translation.md
- 2026-11-29 · Cartoon/animation/Pixar tasks: "use Kie.Ai… best quality but most cost efficient model" · references/animation_kie.md
- 2026-11-28 · "Please make sure to use StefanBrain for everything, even QA'ing… Please continue to learn through Atria from competitors (all niches)" · Atria study of 10–20 competitor ads per angle before directing. · long-form
- 2026-11-28 · "Make sure to watch and understand the reference video… break it down fully, understand the hooks, the root cause, story, authority figure, product, mechanism" · reference/REF_breakdown.md with those headings, every task. · all
- 2026-11-28 · "Can you make the decisions for me?… You have my approval" · same as autonomy rule. · all
- 2026-11-27 · "use Stefanbrain to direct the ad. So which scenes to place for the brief line" · StefanBrain shot list per VO line. · all
- 2026-11-27 · "our ads perform best when theres UGC clips involved of the angle we are talking about. NYC means NYC organic scenes from UGC" · Source UGC of the exact place/persona/situation named in the line. · all
- 2026-11-27 · "You can also generate scenes you need… full animation videos, or AI doctor talking" (supersedes the 2026-11-14 "no AI" note) · AI allowed when the brief doesn't forbid it; the brief's editor note wins (COM369: "no AI"). · all
- 2026-11-14 · "source and download the tiktok clips yourself" · scripts/tt_pull.sh; never bypass YouTube bot checks. · sourcing

## Edit notes (craft)
- 2026-11-28 (COM458 v2 → COM459) · "slow down the transition of the scenes… analyze our top spending ads ($20,000+)" · Median shot 1.5–1.9 s, ≥ 1.2 s minimum, continuous takes, 4-frame dissolve; measure with scripts/pacing.py before delivery. · all
- 2026-11-28 (COM458 v1) · "The scenes are changing too abruptly" · same as above. · all
- 2026-11-28 (COM458 v1) · "The voiceover sounds too robotic… natural like a woman doctor talking" · ElevenLabs eleven_v3 (Sarah approved), one continuous take per body half, no TTS v2 turbo for presenters. · VO
- 2026-11-28 (COM458 v1) · "Make sure the voiceover doesn't break in certain spots" · Never splice sentences from separate TTS calls; check midsentence gaps > 0.55 s in the alignment report. · VO
- 2026-11-28 (COM458 v1) · "Make the hook text a bit bigger" · Hook card text ≥ 100 px red line / 78 px black (text376.hook_box auto-fits). · hooks
- 2026-11-28 (COM458 v1) · "Show the Hokas and Onclouds in the 'WHY NYC TOURISTS TAP OUT BY 2PM' after the initial new york scene" · When a headline names products, show those products within the next 1–2 shots. · supers
- 2026-11-15 (sciatica v2) · "use the full clips of the competitor brand scenes rather than cutting shoes out" · Never cut out/rotoscope products; use the full UGC frame. · competitor shots
- 2026-11-15 (sciatica v2) · "The text is still really small" · Captions at COM376 size (83 px at 1080 wide) or larger. · captions
- 2026-11-15 (sciatica v2) · "No headlines needed anywhere ('breathable' is example)" · Supers only on real beats (section titles, the quote, the offer), never feature words floating on every shot. · supers
- 2026-11-15 (sciatica v2) · "'DON'T buy your next pair' this needs to done similar to reference" · Recreate the reference's hook treatment literally (layout, size, timing). · hooks
- 2026-11-15 (sciatica v2) · "Follow EXACTLY how they do it. Down to the frame selection" · Match the reference's shot choice beat by beat before improvising. · all
- 2026-11-14 (sciatica v1) · text size not like reference; editing not like reference; glitches on competitor shoes; not enough animation; VO glitchy; headlines only when necessary; use the reference's background song · Measure the reference's text size; match its edit; no masking glitches; music bed like the reference. · all

## Decisions I made that the user should be able to see (not user notes)
- 2026-11-29 (COM369) · Real TikTok doctors used faceless only; narrator face = licensed stock actress. Better fix: shoot or use own creators (Drive New Content: e.g. "Dr. Steven Gilbert"; the account's on-camera podiatrist "Dr. Sarah Adams, DPM" from COM408).
- 2026-11-29 (COM369) · Hook card reframed to "THE WORST ADVICE I EVER GAVE MY PATIENTS:" + the quote (StefanBrain: a red "IT'S A WEIGHT PROBLEM" opener risks Meta personal-attribute policy and insults the viewer).

## Open items
- COM429 v1 showed Skechers logos unblurred (made before the rule). Fixed in v2: the two Skechers shots reuse the logo seeds measured for COM369.

## Self-review log (3 lines per finished task)
- 2026-11-29 COM369 · StefanBrain QA caught: product shown before its reveal, a Skechers in the NB section, clogs in the try-on close, nouns shifted one shot late. Next time: check "is OUR shoe on screen before the reveal line?" and "does each shot show the noun in its own VO words?" before QA. Logo marking by eye was slow; seed every 0.33 s and verify with logo_check.py first.
- 2026-11-30 COM471-473 (Pixar pilots) · StefanBrain QA caught: hooks that opened on tears and cut back to happy (non-linear), cutting away from the heel-bone character on its own line, ping-pong between animation and real footage, our shoe shown while the VO condemned "standard footwear", and a persona mismatch in the real footage. Next time: check story order in the first 5 s and "our shoe before the reveal" before QA. Close anchors silently dropped shots; run pixar3/lint.py on every cut.
- 2026-11-30 COM429 v2 (rebuild after review round 1) · What went wrong in v1: 142 of 206 shots came from 43 generated clips, so scenes repeated every few seconds; top supers repeated the subtitle; an AI presenter and text cards stood in for real footage. Rebuild: the owned senior library (`sciatica_v1/assets/misc/Seniors`, 103 clips with descriptive names) carries the body, each clip once; generated scenes only where no real footage exists (care-home corridor, orthotics); hook generated to match the reference's first frame. Mistakes this round: started the render before `textscan.py` (creator captions stayed on screen; 12 minutes lost) and queued a render on a nearly full disk. Next time: list the owned library by filename before generating anything, run `textscan.py` before `engine4.py`, check free disk (a 6-minute master is ~530 MB) before a render queue. An invented customer quote that StefanBrain had left in the script was cut from the recorded take at the sentence boundary rather than shipped.
