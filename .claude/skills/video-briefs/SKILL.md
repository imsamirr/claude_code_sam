---
name: video-briefs
description: Write ComfortWear (or any brand's) video ad scripts/briefs from Notion Creative Strategy Tracker tasks or a reference ad, with StefanBrain writing every word. Covers reading the task + its Atria reference (comment on the page), getting the transcript cheaply, briefing StefanBrain, matching the mechanism to the angle's condition (bunions, neuropathy, plantar fasciitis…), the review checklist that catches what it gets wrong, the Notion page format, filling the tracker columns, and the WearOrtho ad-account and Atria learnings. Use for "work on these briefs", "write the script for these Notion tasks", "write this script for ComfortWear" + an Atria link, "give me 3 hooks", "how can we apply this angle", "adapt this reference", or any ComfortWear script/hook request. For yapper ads (one creator talking straight to camera like an organic video), use the yapper-briefs skill instead; it builds on this one.
---

# Video briefs (ComfortWear first; reusable for other brands)

**The one hard rule (Samir, 2026-11-18): every word of copy goes through StefanBrain.** You find the
references, pull the data, brief StefanBrain, review its draft and send fixes back in the same chat.
You never write or rewrite copy yourself, not even "small" wording fixes: either send them back to
StefanBrain or list them for the editor in the page's yellow notes box. No `[ ]` brackets in any copy.

**When Samir corrects you (standing rule, 2026-12-20), do three things in the same answer:**
1. Fix the work: send copy fixes to StefanBrain, steer the director, and update Notion.
2. Find the line in this skill, or the missing line, that caused the mistake, and say which one it was.
3. Write the new rule into this file where the mistake would happen next time, dated and in his words
   where possible. Then commit and push it.

Don't wait to be asked, and don't save these up for later.

**Yapper or not?** If the reference or concept is one creator talking straight to a handheld phone, telling her
own story like an organic video, switch to the **`yapper-briefs`** skill. It uses this skill's facts, offer,
claim rules, scripts and Notion steps, but has its own teardown card, outline-first workflow and review checks.
This skill covers everything else: mini-VSLs, podiatrist explainers, comparisons, song ads, skits and animation.

**When StefanBrain can't run (Samir, 2026-12-24):** "Stefanbrain must be used exclusively for writing scripts
unless I specify otherwise." When the plan allowance or API wallet is exhausted, the ask fails, or a run never
finishes, the script waits. Don't offer to draft it yourself, not even "this once": report the block with the
reset date and the top-up link (https://stefanbrain.com/settings/developers), save the prepared ask in the batch
folder, mark the Notion page "rewrite pending", and resend when credit is back. Only Samir can lift the rule,
for one named script, in his own words.

Read first, every time:
- `ads/brands/comfortwear/research/stefangeorgi_x_best_practices_2026-12-11.md`: Stefan Georgi's own
  workflow (outline first, stem hooks, the Double 80/20). Summarised in section 3d.
- `ads/brands/comfortwear/research/winning_patterns_for_briefs.md`: what wins in the account, the brief rules.
- `ads/brands/comfortwear/research/wearortho_deepdive_learnings.md`: the weekly account-review learnings.
- `ads/creative_playbook/CREATIVE_LEARNINGS.md`: Stefan Georgi + Jamil Rashid; the enemy mechanism (section D).
  Do **not** use the "lean StefanBrain project" approach.
- `ads/brands/comfortwear/research/condition_mechanisms.md`: **the mechanism for each condition**
  (bunions, neuropathy, plantar fasciitis, Morton's, swelling, arthritis, flat feet, knee/back, falls):
  enemy, hero feature, proof demo and claims to avoid. Read it for every brief that names a condition
  (section 2c).
- `ads/brands/comfortwear/research/mechanism_playbook.md`: **how to introduce the product.** It has the
  reference intro card, the eight devices, the feature map and competitor examples. Read it before every brief.
- `ads/brands/comfortwear/research/ComfortWear_brief_rules.md`: the facts and rules file to upload to
  StefanBrain with every brief. Uploads expire after 24 hours, so re-upload it each batch. Edit this file,
  not old batch copies.

Scripts in `scripts/` (run Python with `-I`):

| Script | What it does |
|---|---|
| `transcribe.py <mp4\|wav> <out.txt>` | Free local transcript (faster-whisper small.en, int8). No Atria credits. |
| `frame_sheet.py <frames_dir> <step_s> <out.jpg>` | Contact sheet of ffmpeg-extracted frames, with timestamps. |
| `sbfetch.py <run_id> <out.md\|->` | Status/answer/brief of a StefanBrain run via REST, without pasting it into context. |
| `waitfetch.sh <dir> <CODE> <run> ...` | Run in the background: waits for runs, saves `<CODE>_brief.md`. |
| `build_notion.py <dir> <notes.json>` | Notion-ready files with the yellow editor-notes callout, `$` escaped once. |

## 1. Read the task

- Notion task pages live in the **Creative Strategy Tracker** (`collection://34b23caf-f444-8135-a7cf-000bf1574806`)
  under ComfortWear Hub → Creative Tracker → Scripts 2026. Fetch with `include_discussions: true`: the
  **reference ad is in a page comment** (an `app.tryatria.com/ad/<id>` link). The page title is the ad
  code (COM4xx); the **Concept** property is Samir's idea. Check the body is blank before writing.
- **A reference video attached to the comment that can't be opened (Samir, 2026-12-22): don't write the brief.**
  Samir's words: "if you cannot open those videos, do not write the brief." Videos attached to a Notion comment
  show only as `video-attached-count`, and the API can't download them.
  - Skip that task and leave its page blank. Never brief it from a stand-in reference.
  - Ask Samir for an Atria or Ad Library link instead.
  - What caused the mistake: the line below ("No reference? Build on the proven skeleton…") was read as
    covering attached videos too, so I started finding stand-ins for COM583/585/586/602/630/631.
- No reference? Build on the proven skeleton the concept names (e.g. "We asked 500…" → COM284). This applies
  only when Samir gave **no** reference at all. When a task has no comment at all (e.g. COM629), ask
  Samir before using a skeleton.
- Same reference as an earlier task? Say so, reuse that transcript, and ask whether he wants a new take.

## 2. Get the reference transcript (cheapest first)

1. Already on disk? Check the scratchpad / earlier batch folders before calling Atria.
2. `inspo_ad_transcript_get` (Atria MCP; tool names were renamed in Nov 2026, use ToolSearch). It returns
   the transcript **and** `video_url`, so you rarely need `inspo_ad_get` too.
3. No transcript yet → curl the `video_url` and run `scripts/transcribe.py`. Never pay for
   `inspo_ad_transcript_generate` when a local transcript works.
- **Billing:** past the plan's MCP allowance, **every Atria MCP call costs 1 workspace credit** (the
  `_atria.billing` block says so). Tell the user how many credits each batch used and that upgrading the
  Atria plan includes more MCP calls. Make Atria calls one at a time when rate limits bite.
- YouTube downloads are bot-blocked here; X/Twitter videos work with yt-dlp. Third-party transcripts
  (masterclasses etc.) stay in the scratchpad, not the repo.

## 2b. Tear down the reference before briefing (Samir, 2026-12-03)

Samir: "StefanBrain is writing the same exact feature/benefit… the reference videos are not being analyzed
correctly." He was right. In 44 of 45 briefs, the reference's product introduction was replaced by our
stock "arch holds its shape + rocker takes the pounding + stretch-knit gives as feet swell + thumb press"
block. The block came from our own rules, not from the references. Across 22 references, "rocker" appears
twice, and "holds its shape", "podiatrist-recommended" and "stretch-knit" never appear. Evidence is in
`research/mechanism_review_2026-12-03/`.

**Read the whole transcript and fill the reference intro card** (template in `mechanism_playbook.md`) for
every task. Save it as `<CODE>_teardown.md` in the batch folder and send it to StefanBrain with the
transcript. The card records:
- the hook device;
- the enemy or reframe, quoted;
- **the product reveal**: % of the script, the device (test before features, named principle, enemy
  reframe, messenger, origin or founder story, single hero feature, analogy, ranked comparison) and who
  delivers it;
- the bridge sentence from enemy to product, quoted;
- the analogy or coined mechanism name, quoted;
- **the feature count and the reference's exact feature words**;
- the proof event shown on screen;
- the one-for-one map to true ComfortWear features, including what to do with features that have no
  equivalent.

For a format conversion (cartoon or claymation of an existing script), fill the card for the **copy
source**, and use the format reference only for visuals.

**Look at one or two competitor ads that use the same device.** Use `swipes_search_ads` /
`swipes_get_ad` (StefanBrain MCP, free), and quote only what's stored (transcript, read). Kept examples
are in `mechanism_playbook.md`, for instance the Stepprs ER story: "the problem was never the shoe, it was
what was inside it", then a podiatrist messenger, then three features, each tied to that enemy.

**Check your input before review:** confirm the transcript belongs to this task, and that multi-column
dialogue tables (Speaker | Line | Visual) were read in full.

## 2c. Match the mechanism to the condition (Samir, 2026-12-16)

Samir: "ensure that when you're writing scripts, they are relevant for the angle we are writing for:
Diabetic neuropathy will have a different mechanism than plantar fasciitis. Same for bunions."

He was right. Our rules gave every ad one enemy, "soft foam compresses, the arch collapses by afternoon",
and that's the plantar fasciitis mechanism. So StefanBrain wrote:
- COM531 (bunions): more arch lines than toe-box lines, and "squishy foam under your arch" as a sign;
- COM534 (neuropathy): "foam packing flat" as a sign;
- COM535 (neuropathy): an arch-collapse hero feature;
- COM500 (swelling): 27 arch mentions.

**Before briefing:**
1. Name the angle's condition, from the Concept, the angle or the hook.
2. Look it up in `research/condition_mechanisms.md`. Add the condition, its enemy, hero feature and proof
   demo to the teardown card.
3. If the reference sells a different condition, keep the reference's device, messenger, timing and
   feature count, and swap the mechanism. A plantar fasciitis reference adapted for bunions turns its arch
   lines into toe-box lines.

The heroes at a glance:
- bunions: the toe box, with stretch-knit over the bump;
- neuropathy: the toe box and no pressure spots, with no-tie laces as support;
- Morton's: the toe box;
- swelling: the stretch-knit upper;
- arthritis: the rocker;
- falls: the tread and a secure fit, with no rocker;
- plantar fasciitis, flat feet and knee/back: the firm arch.

**Revising a mechanism on request** (e.g. "add more mechanism so it supports diabetic neuropathy"):
- Send StefanBrain the condition's row from the map, its customer phrases and its off-limits claims.
- Ask for each feature line to say what the feature does to the part of her foot that hurts.
- Keep the filmed test or result lines unchanged.

## 3. Brief StefanBrain

`ask_stefanbrain` with `project: proj_59a994cdb82b45a4b43afb8ba51c357a`, `session: notion-COMxxx` (one
session per task; follow-ups go to the returned `chat` id). Send the user's words, the full reference
transcript, and facts StefanBrain can't see. Don't add frameworks or sample copy the user didn't ask for.
Always include:
- **Samir's standing direction:** follow the reference's **own voice, structure and length** (not our usual
  winner template), short and simple, spoken with contractions. When the reference is a conversational
  guide, keep it conversational (react, act out the guest, short verdicts, one plain product line).
- **Product facts** (a menu to pick from per the intro card, never a list to recite): Ortho Stretch Cushion
  Shoe; podiatrist-recommended anatomical arch-support insole; cushioned heel; rocker midsole; roomy toe box
  with a stretch-knit upper; slip-resistant tread; elastic no-tie laces + heel pull tab; 9 colorways (Black Purple, All Black, Black White, White
  Blue, Burgundy, Black Mint, Purple, Light Grey, Grey Pink). Walking/standing shoe (but on pickleball/court concepts, sell it as a court shoe, see below),
  **not** zero-drop, thin, flat or barefoot. Buyers and on-camera wearers are **women**.
- **Offer:** one offer only, always the current one. **Holiday sale (Samir, 2026-11-30): 60% off sitewide
  + free shipping, from now until the end of the year (Dec 31), with the 30-day money-back guarantee**
  (never 45 days). Notion Offer column: "Christmas Sale". (Before: Black Friday 60% off through Dec 5,
  free shipping unconfirmed.) Never stack with buy-2-get-2-gifts. Guarantee wording exactly "30-day
  money-back guarantee". Checkout codes and "sold out / in stock" scarcity: unconfirmed, don't promise.
- **Claim rules:** "podiatrist-/doctor-recommended" OK (lead with it where it lifts the ad); fictional
  doctor/podiatrist characters OK (first name only). No dollar price for our shoe; no cure, healing
  timelines, "tears/degeneration", nerve-treatment claims; no "orthopedic approved"; nothing that implies
  hands-free ("slip in without bending"); no "no questions asked / no hassle" (refund complaints).
  Competitors' numbers ("300,000 people", "2.4 million") and invented stats ("85% of nurses", "10x more
  likely") are not ours: unsourced stats get flagged, never presented as fact.
- **The reference intro card (section 2b), plus this instruction:** introduce the product with the
  reference's own device, messenger and timing; keep its analogy or coined name, re-pointed at a true
  feature; name no more features than the reference does, plus at most one.
- **The condition's mechanism (section 2c):** paste the angle's row from `condition_mechanisms.md`: its
  enemy, hero, support, proof demo, its customer phrases, and what not to claim for that condition. The
  foam-collapse / arch enemy is only for plantar fasciitis, flat feet and knee/back pain, and even there it
  is background, not a paragraph to recite. **Never send the old fixed "arch holds its shape / rocker takes the
  pounding / stretch-knit gives as feet swell" wording.** When a reference argues something we can't claim
  (barefoot, zero-drop, compression, proprioception), keep its device and rewrite just that sentence around
  a true feature. Don't sell the rocker when the enemy is tilting or wobbling.
- **Data the survey/account gives** (only aggregates, never raw rows): brands customers wear most are
  Skechers (323), Hoka (281), Brooks (129), New Balance (84), then Orthofeet (45), Crocs; On Cloud is rare
  (28). 1,804 nurses (502 with plantar fasciitis), 251 Morton's neuroma, ~390 flat-feet mentions.
  **Orthofeet:** its wearers rated us lower than average (79% gave comfort 1–2 vs 63% sheet-wide; the sheet
  skews to unhappy buyers) and some thought we *were* Orthofeet;
  if Samir names it, keep it to the reference's soft question framing and never imply a link.
- **Format:** Strategist's Note (reference link, angle, how to produce: casting, setting), 3 hooks each
  with an **in-scene headline**, then a two-column **Script | Visual** table with short visuals. **No
  timestamp column**, no compliance checklists, no audio-timing sections. In-scene headlines only on the
  hook row, ≤2 key beats and the offer row (too much on-screen text is a documented loser).
  **Exception: scripts made into videos in Video Director (drama ads and similar)** have **no in-scene
  headlines or callouts at all** (Samir on COM604, 2026-12-20: "Remove all overlays"). Keep the cold opens
  but without headlines, and tell StefanBrain so up front. Spoken captions and the end card are the only
  on-screen text.
- Hooks: base them on account hook winners (see `winning_patterns_for_briefs.md` and the learnings file),
  each must hand off into the body's first line; Samir often asks for "2 general + 2 plus-sized" hooks.

**Long transcripts:** upload them instead of pasting: `curl -sS -X POST https://stefanbrain.com/api/developers/v1/files -F "files=@<CODE>_ref.txt;type=text/plain"` returns an `upload_…` id (expires in 24h); pass it in `file_ids` and say in the message that the attached file is the reference transcript. Keeps transcripts out of your context.

Batches: send all asks in one message (parallel), save `chats.json` (page id, reference, chat, app_url,
run) in the batch folder, then start `scripts/waitfetch.sh` in the background. Use `sbfetch.py` instead
of `get_job_result` so full briefs and artifact URLs don't flood the conversation.

## 3b. Account learnings to apply (weekly WearOrtho deep dives, Nov 16–30; details and numbers in
`research/wearortho_deepdive_learnings.md`, refresh it from each new Monday report)

Pass the relevant ones to StefanBrain as facts and check drafts against them:
1. **Name the audience in line one** (plus-size + Disney, 60+ + Europe, nurse + 12-hour shift). Anonymous
   hooks get thumbstops but not sales (Kyro369v2: 62% hook rate, 0.79 ROAS).
2. **Podiatrist/doctor on screen by 0:03** (at latest ~0:16 after an identity hook), over real audience
   footage. Removing the expert killed COM374 (1.70 → 0.73). Say "podiatrist-recommended" out loud.
3. **Reveal ComfortWear early** (~0:15–0:45). Most top videos name it at 1:16–2:31 when 2–9% are left;
   early reveals double p50 retention (COM225 at 0:32, COM367 in frame 1). If the reference reveals late,
   keep its structure but flag the reveal timing in the editor notes, or ask for an answer-first cut.
4. **Prove it on camera** with the reference's own proof event (a clock test such as hour 1 vs hour 10, a
   ranked try-on, one shoe each on the same person for a shift, a messenger's check), or the demo that
   matches the hero feature. Use the thumb press only when the arch is the hero (it was in 31 of 45 briefs).
5. **One offer per ad**, the same in voiceover, text, headline and end card, **30 days everywhere** (the
   30/45 split is the #1 objection). Give a non-discount reason to buy now (FSA deadline Dec 31, gifting,
   trip date); COM408's FSA angle has the account's highest AOV.
6. **Real people, real footage.** AI-acted drama and storybooks lost ~$3k at 0–1.2 ROAS. Animation is fine
   for explainers Samir asks for, but flag it as a test.
7. **Nurse creative every batch** (carried Nov 23–29 at 1.51–1.85). **Plus-size Disney/60+ winners break at
   2–3x spend:** iterate proven scripts with a fresh situation/season rather than only writing new ones.
8. **Landing page must match the avatar** (Disney, nurse, HSA, 60+, Europe, gift pages; never "this
   summer"). Note the intended page in the Strategist's Note.
9. **Formats against fatigue:** real-actor relationship drama, talking product, comedy parody, song ads
   (no focus brand runs one), silent 6–10s loops. Avoid more BOGO-founder or "last chance" clones.
10. **Proof on screen** only from real sources: star rating, customer count and named reviews must be
    confirmed by Samir before use; never "500,000 nurses/women". Our $60 price only when Samir asks for it.
11. Keep the iterated winner's **core emotion** (bench vs fireworks; $530 regret; betrayed by the
    recommended shoe; FSA money vanishing).

## 3c. Samir's editor feedback (from #cw-dp-editors and editor DMs, Oct 24–Nov 30; full notes in
`research/video_editor_feedback.md`). Put these in every brief's "how to produce" and visuals:
- **End card:** "60% off with 30-day money-back guarantee, HSA/FSA eligible" (holiday); HSA/FSA works as
  a hook on nurse concepts. Guarantee is 30 days, never 45.
- **Hook scene** "like an aggressive YouTube scene": podiatrist/doctor over real target-audience footage,
  shoe shown early.
- **Real footage of our shoe**, never AI-recreated b-roll (AI only for avatars or fully animated ads; check
  every AI shoe for design flaws). B-roll = our shoe scenes + real TikTok/YouTube clips of the persona at
  work (nurses, teachers), not creators at home; travel ads list many destination scenes by name.
- **On-screen text** readable, never one word at a time; feature callouts use fixed wording
  (ARCH SUPPORT / WIDE TOE-BOX / NON-SLIP GRIP), and only for the features the script actually names.
- **Delivery:** 9:16 always (even from a 4:5 reference), text inside Meta's safe zone.
- **Reference fidelity:** "EXACT same style of ad as reference, BUT with our script + shoes", the
  reference's music; comparisons use real competitor shoes with logos blurred.
- **Casting literal to the persona** (e.g. plus-size woman, 40s, ~250 lbs; a nurse woman, never a man).
  Animation and AI-avatar work goes to Real; Michael is the main ComfortWear editor.

## 3d. Stefan Georgi's own practices (all formats; sources in `research/stefangeorgi_x_best_practices_2026-12-11.md`)

1. **Outline first for any story-led script** (skits, founder stories, customer stories, conversational
   guides). Ask StefanBrain for the beats first: opening, what happens, the turn, the product and the one
   thing it changes, the close. Approve them, then ask for the full brief. A broken story can't be fixed
   line by line. Straight explainers and ranked comparisons can go in one ask.
2. **Every line needs a reason to be said.** Why does this come up now? How does this speaker know it? A
   character explaining what they wouldn't know, or answering a question nobody asked, gets sent back.
3. **A recommendation isn't a pitch.** When a character recommends the shoe, keep it to the one thing that
   changed. Product detail belongs to the presenter or to the speaker's own research, never to a friend's tip.
4. **Use only the beats the material supports.** Skip a beat rather than invent an experience, a credential
   or a result to fill it.
5. **Strip conflicting voice instructions.** When the reference sets the voice, send our rules file as facts
   only, and don't add a second style. Stefan: remove instructions "that make the result sound unlike your
   reference".
6. **Read it aloud before review.** Listen for sudden questions, the same thing explained twice, big
   metaphors, phrases the speaker would never say, and a hook that doesn't lead into the body.
7. **Hooks come from situations, not wording.** For hook batches, use stem hooks (section "One-off requests").
   To iterate a winner, ask for **20 new situations with the same core emotion** (new characters, settings,
   events; a few sentences each), pick, then outline.
8. **Microvariants:** for scripts going to production, add 5–7 alternate openings for the same body on top
   of the 3 hooks.
9. **Batch mix (Double 80/20):** about 80% proven formats and 20% experimental. Within the proven share, about
   80% validated angles and 20% new or retested angles. Test new angles at the ad level before asking for
   new landers. Before calling an angle dead, check its execution: the hooks, the creator, the edit, which
   formats were tried and how many times.
10. **Copy is about 30% of a winner.** The editor, the creator's delivery, the opening shot and caption,
    pacing, music and the demo make up the rest. Put them in the Strategist's Note, and review cuts when they
    come back.
11. **Judge hooks by hook rate** (3-second views ÷ impressions). If the hook holds but the ad doesn't sell,
    look past the hook: the body, the offer or the page.
12. **Carry accepted fixes forward.** In multi-concept chats, tell StefanBrain to apply the corrections it
    already accepted (contractions, "30-day money-back guarantee", no hands-free wording, feature count) to
    the next concept, so the same fixes aren't sent every time.

## 3e. StefanBrain's updated copywriting rules (2026-12-19)

StefanBrain updated its copywriting skills. Its own account of the changes is in
`research/stefanbrain_skills_update_2026-12-19.md`. It now applies these by itself, so **don't paste them
into briefs**. Check drafts against them instead (section 4).

**What changed on its side:**
- **Hooks:**
  - No template openers ("So I just found out why…", "As a [specialist], the one thing I'd never do…").
  - At least a third of any hook batch is 8 words or fewer.
  - At most 1 in 4 hooks starts with "I" or "My", unless the modeled reference does.
  - Every hook in a batch uses a different angle and a different opening type. Two hooks on the same idea
    count as one.
- **Product in line 1:**
  - Authority/podiatrist and drama: no product in line 1.
  - Casual peer: about a third may name the product, as her own find.
  - Demo/UGC testimonial: the product may open.
- **Reference roles:** a reference is a **1:1 swipe** (keep its beats, proof order, close and length; add
  nothing), **Voice only** or **Idea only**.
- **Outline first by default:** it pauses after an outline unless the brief says "deliver finished copy in
  one pass".
- **Anti-AI voice:**
  - No em dashes, semicolons or connecting ellipses.
  - No triads ("Not X. Not Y. But Z.", three matching fragments).
  - No ad-speak or AI words ("game-changer", "elevate", "obsessed", "the reality is", "quietly…").
- **Continuity:** people, props and time move cleanly between beats. Every reveal says who knows it and
  how. Mechanism stays at a 6th–7th-grade sensory level.

**Send in every brief now** (and keep the rest out):
1. **The deliverable and turn mode:**
   - The exact count and fields.
   - For hooks: the body's first line and its speaker/format.
   - For scripts: "deliver finished copy in one pass", unless you want its outline first (section 3d).
2. **The format by name** (Authority Yapper, Casual Yapper, Drama, UGC Testimonial, Product Demo,
   Comparison, Song…) and who speaks.
3. **The reference role:**
   - Notion iterations of a COM winner are **1:1 swipes**: our own lines stay word for word where usable.
   - Competitor references are 1:1 in structure, with fresh lines.
   - Say "Voice only" or "Idea only" when that's what Samir means.
4. **Only the facts this slot needs:** persona, SKU, the one offer, and that condition's row from
   `condition_mechanisms.md`.
   - Stop pasting long survey/learnings walls; StefanBrain says they make the copy stiff.
   - The rules file stays attached as the facts file.
5. **A target spoken length** (words or seconds), taken from the reference.

**Where Samir's rules beat StefanBrain's defaults.** Say these in the brief whenever they apply:
- **Layout:**
  - Samir's **Script | Visual table** (plus a Speaker column for several characters), not its
    `SHOWS:`/`SPOKEN:` blocks.
  - Ask it to keep each monologue beat as one continuous spoken passage inside its row, not chopped into
    single sentences.
- **No square brackets anywhere.** StefanBrain brackets unverified facts. Ask for a plain note after the
  script instead.
- **Competitors may be named** (Hoka, Brooks, Skechers…), with logos blurred on screen. StefanBrain's
  default avoids negative competitor mentions. Flag only untrue specifics.
- **Guarantee wording is exactly "30-day money-back guarantee"**, not "30-day full money-back guarantee".
- **Strategist's Note and in-scene headlines are requested output**, so its "script only" default doesn't
  apply.

**Tools:**
- `ask_stefanbrain` stays the main tool for hooks, outlines, scripts and reviews. There's no `review_copy`
  tool: ask it for a critique in the chat.
- `find_angles` is for upstream angle research, or for many variations of one proven hook or claim. It
  doesn't write final scripts.
- `swipes_research_brief` / `swipes_get_ad` pull competitor ads before briefing.
- `research_shortform` is for organic TikTok/IG only.

## 3f. StefanBrain's update of 2026-12-22 (checked before the COM583–635 batch)

Samir (2026-12-22): "Please make sure you have the latest version of stefanbrain before you write this."
Before a big batch, ask StefanBrain in a new chat what has changed since the last update, and save its answer
in `research/stefanbrain_skills_update_<date>_raw.md`. The Dec 22 answer is in
`research/stefanbrain_skills_update_2026-12-22_raw.md`. Dec 19 rules (3e) still hold. **What's new:**
- **Hooks:**
  - Each hook is modeled on one proven opening's sentence structure and tension, never a blend.
  - Line 1 commits to one open loop, with no stacked claims and no early mechanism name.
  - A script request gets **one** hook unless the brief asks for a batch, so **always ask for 3 hooks**.
- **Iterations of our winners: name the move in every brief.**
  - A **horizontal format remake**: the same big idea in a new format, with a new 20–30s opening built for it.
    Example: COM494 turned into a podcast.
  - A **1:1 beat-for-beat swipe**.
  - A **stacked V2** with all the fixes in one version.
  - A **front-splice or graveyard re-cut**.
  - Also say what stays **frozen** (offer, proof, body) and what's being tested.
- **Formats:**
  - A 1–3 min VSL goes failed fix → why it fails → one mechanism → fair test → next step.
  - A 3–5 min VSL spends the extra time on objections and brings the visual test back.
  - Casual yappers rotate four arcs: car debrief, contrarian verdict, self-discovery rabbit hole, reluctant convert.
  - A UGC testimonial opens on her lived result. A hidden-cause discovery is written as a casual yapper.
  - Comparisons test against a strong, realistic alternative under identical conditions, with one repeatable
    on-camera check.
- **Brief inputs:**
  - Project files aren't mounted in its workspace, so keep attaching the rules file.
  - Attach the full control transcript for iterations.
  - Say whether a podcast, interview or UGC piece is **staged** or uses real recordings.
  - Keep "deliver finished copy in one pass" in batch briefs.
  - Never send unconfirmed specs (B-width last, EU tooling, no half sizes).

**Where Samir's rules beat these defaults. Say these in the brief:**
- **Layout:**
  - Podcasts use our Speaker | Script | Visual table, not its `Time | Shot | Dialogue`.
  - No timestamp column.
- **No "Staged product demonstration" label in the script.** StefanBrain now adds one to staged podcasts and
  interviews, and Samir's internal team handles compliance (his lawyer directive). Ask for it as a plain note
  after the script if StefanBrain insists, and leave it out of the brief.
- **Competitors may be named** with logos blurred. StefanBrain says to "keep negative competitor names out
  per ComfortWear rules", which is wrong for us.
- **Guarantee wording:** exactly "30-day money-back guarantee". StefanBrain still writes "30-day full
  money-back guarantee".

## 4. Review checklist (StefanBrain reliably slips on these)

Send substantive fixes back in the same chat ("keep everything else as is, return the full revised
brief"); put small ones in the editor notes. Check for:
- **Drama and story scripts (Samir, 2026-12-20, COM604–608):**
  - **Name the shoes she already owns.** Where a character describes the shoes she bought, name the
    brands, e.g. "Hokas and Skechers" or "Hokas or Brooks", never just "sneakers" or "comfort shoes".
    Competitor logos are blurred on screen.
  - **Say "ComfortWear shoes" in dialogue**, never the full "ComfortWear Ortho Stretch Cushion Shoe".
  - **Make it read like a real story** that's easy to follow on one watch, with drama. Use one timeline
    and one reveal, no line repeated word for word, and nothing the viewer has to work out. COM607 v6
    failed this: its reveal happened at a courthouse and again at a credit union.
  - **Characters must be relatable to women 50+ on Facebook**: ordinary jobs and homes. Samir, on
    COM607: "not a $40m company ceo."
  - **Each competitor fact must be true of that brand.** Hokas are known for rocker soles (Hoka's
    "Meta-Rocker"), so never call them flat or fold one on camera. Fault their narrow front and tight
    laces instead, and do bend demos with Brooks or a store sneaker.
  - **Say competitor prices once or twice per ad**, not in every scene.
- **Mechanism vs the condition (Samir, 2026-12-16):**
  - The hero feature is the one the condition calls for in `condition_mechanisms.md`.
  - The enemy is that condition's enemy. Foam collapse or arch collapse in a bunion, neuropathy, Morton's,
    swelling, arthritis or falls script means send it back.
  - **Swap test:** put another condition's name in the product paragraph. If it still reads fine, it's
    generic: send it back.
  - Every feature line says what it does to the part of her foot that hurts (the bump, numb toes, the ball
    of the foot, the swollen instep, sore joints), not just what the feature is.
  - The condition's off-limits claims are absent. For neuropathy: no relief, ulcers, circulation,
    breathable, "diabetic shoe" or max-cushion hero.
- **Product introduction vs the reference (check first; this is what Samir flagged on 2026-12-03):**
  - Put the reference's product paragraph beside ours. Every one of our sentences should map to a
    reference sentence. Three or more unmatched sentences in a row means send it back.
  - Device, messenger and reveal timing match the intro card.
  - The analogy or coined name is kept.
  - Feature count is no more than the reference's, plus one.
  - Stock phrases ("holds its shape", "takes/absorbs the pounding", "gives as feet swell",
    "podiatrist-recommended", thumb press) appear at most once each. Three or more stock phrases fails,
    unless the reference names four or more features.
  - Nothing contradicts the script's own enemy (rocker vs a "don't tilt" enemy; "cloud-soft" vs a
    soft-foam enemy).
  - Run a phrase count against the last batch, so one batch doesn't reuse another's product lines.
- **Reason to be said / read-aloud (section 3d):** a speaker knowing what they wouldn't, an unprompted
  explanation, a friend's tip that turns into a feature list, the same point twice, a timeline that doesn't
  add up, a payoff that implies healing instead of a moment in the shoes.
- **Old briefs come back (Samir, 2026-12-22, COM476: "revise this brief so that it matches close to the
  reference, but we will still focus on nurse demographic").** COM476 was written on 2026-11-30, before the
  intro-card rules of 2026-12-03, and had the three classic drifts: the reference's body self-test (pull your
  big toe back) became our thumb-in-foam demo, the reference's reframe was dropped, and the two-feature
  product paragraph became the stock five-feature list. Rules: (1) a reference's self-test stays that
  self-test, never swapped for our thumb press; (2) when the reference names two things the product
  delivers, we name two; (3) when Samir sends back any brief dated before 2026-12-03, rebuild it from a
  fresh teardown card in the task's existing StefanBrain chat, 1:1 in beats and length, and tell him which
  other unproduced briefs from before that date still carry the stock block, so he can decide whether to
  redo them before they're shot.
- **Drift from the reference:** extra beats, feature dumps, lecture-mode explanations, longer than the
  reference, the survey/open loop set up in the hook but never paid off.
- **Hands-free wording** ("slide right in without bending down", "step in", "tongue tab") → "no laces to
  tie, just pull the heel tab".
- **Missing contractions** ("you are", "do not") and awkward ones ("there're", "shoes that're").
- **StefanBrain's own new rules (section 3e).** Run `python3 -I scripts/copy_lint.py <file>` (add `--hooks`
  for a hook batch). It flags:
  - em dashes, semicolons, ellipses, brackets, AI/ad-speak words, triads and missing contractions;
  - for hooks: template openers, the 8-words share, the I/My share and repeated openings.

  Then check by eye:
  - the hook hands off into the body's first line with the same speaker and doesn't answer the loop early;
  - no product in line 1 of an authority or drama hook;
  - continuity (people, props, time);
  - every reveal explains who knows it and how.
- **Medical overreach:** "tears/tearing", "completely off your plantar fascia", "stops the nerve pinching",
  "relief" in headlines, healing timelines, balance/fall-prevention promises.
- **Leaked brief words:** "exact 30-day…", "4-way stretch" (it's "stretch-knit"), internal survey data said
  on air ("our travel customers name…").
- **Unverifiable specifics:** competitor materials ("rigid leather"), "narrower than On Cloud", inflated
  competitor prices (check: Asics pickleball ≈ $90–160, Hoka ≈ $165, On Cloud ≈ $180, Brooks ≈ $140,
  Skechers ≈ $90), placeholder stats/quotes/citations, "Voted…" awards.
- **Story honesty:** founder/Shark Tank stories, "one woman in our community", doctor characters, results
  lines are scripted; real customer lines (e.g. Emily RN's) must not be shown as attributed quotes;
  testimonials in animations are placeholders for real women's reviews.
- **Offer:** single offer, the current end date (holiday sale: Dec 31), exact guarantee wording, nothing unconfirmed promised.
- **Wardrobe/brand risk:** no Disney cast-member look or logos. Shark Tank pitches: see the rule below.
- **Shark Tank pitch ads (Samir, 2026-12-21: "make ours more of a shark tank but a bit generic set as well"):**
  make it feel like the show: the panel are "Sharks", a dim blue-lit tank-style stage with a row of leather
  chairs, the founder's walk-in, an ask ("X for Y% of my company"), "I'm out" lines, a counter-offer and
  "you've got a deal". Keep the set generic: no show name, network logo, real Sharks or lookalikes. Swap
  the reference's features for ours one for one. (Before, this line said "no real Shark Tank set", and I
  read it as "no Shark Tank feel at all", which made COM599 a bland investor panel.)
- **Pickleball and court ads (Samir, 2026-12-21: "you will need to use your copywriting skills to make our
  shoes a court shoe"):** sell ComfortWear as a court shoe worn during play, not as a shoe for the hours
  around the game. Map true features to court benefits: roomy stretch-knit toe box (toes don't jam on
  quick stops), firm arch insole (arch doesn't sink after an hour on hard courts), cushioned heel (hard
  surfaces), slip-resistant tread (grip on the court), no-tie laces + heel tab (nothing comes untied
  mid-game). Still never claim zero-drop, barefoot, lateral/ankle stability, a non-marking outsole or
  injury prevention. (The old "not a court shoe" product line and the COM436 "position it around the
  game" precedent caused COM584/587 to dodge the court.)
- Same character names across briefs (Sarah, Brenda) are fine but note them.

## 5. Notion page + columns

1. Build: `python3 -I scripts/build_notion.py <batch_dir> notes.json` (notes = the review flags, plain
   language). Check `brackets: 0` and `double-escaped: 0`.
2. Set properties (one `update_properties` per page): **Angle** (short, specific), **Creator Type**,
   **Execution Style** (UGC, UGC + Existing Footage, AI + Existing Footage, AI for animation, …),
   **Offer** "Christmas Sale" for the holiday sale (was "Black Friday"), **NN/IT** "Net New" unless it iterates a COM winner,
   **Product** "Ortho". Leave **Strategist** and **V-Editor** empty.
3. Insert: delegate to a general-purpose subagent (keeps 40k+ chars out of context): fetch → confirm blank
   → `insert_content` verbatim with `allow_async: false` → never insert twice (fetch before any retry) →
   re-fetch and verify callout first, table present, last row present. Notion stores `**bold**` as `<b>`,
   merges double-space line breaks into `<br />` and autolinks domains: expected, not errors.
4. Notion markdown: `$` must be `\$` (else inline math); `<br />` inside table cells; `\|` for a pipe in a
   cell; callout children indented with a tab.
5. Commit the batch folder (`ads/brands/comfortwear/scripts/stefanbrain/notion_briefs_<date>/`: briefs,
   `notion/`, `chats.json`) and push. The stop hook asks for commit+push whenever files are untracked.

## 5b. Making the video in Video Director (Samir, 2026-12-20, COM604–608)

Use this when Samir asks to "make" a brief with StefanBrain's drama ad generator or another Video
Director format.

**Starting the video**
- Call `director_start` with these settings:
  - format `drama-ad`, video_model `wan_4`, 720p, 9:16, styles `realism`;
  - minutes_limit 5, project `proj_59a994cdb82b45a4b43afb8ba51c357a`;
  - product `e5fa84f6-6ec9-4a2c-b24e-60fe2a0e1f60`. Its description says "500,000+", so tell the
    director not to use that.
- Attach the brief as an upload, and test 1 ad first.
- The prompt must say:
  - Follow the table word for word and use Cold Open 1.
  - **No headline or callout overlays at all.** Captions on in clean_pop style.
  - End card: "60% off with 30-day money-back guarantee, HSA/FSA eligible", Shop Now and
    comfortorthowear.com.
  - Say "ComfortWear shoes".
  - The competitor shoes show no logos. Their prices are fine to say; never give a ComfortWear price.
  - **One real colorway per character, the same in every shot.** COM605 came out navy with blue dots,
    which isn't one of ours.
  - **A bridge shot at every change of place or time.** Samir, on COM605: "they transition the scene from
    the clinic to inside the house really suddenly." Examples: the outside of the clinic, an
    establishing shot of the party, a "days later" shot.
  - Cast real-looking characters who stay consistent, with any persona detail spelled out (e.g. a
    plus-size woman).
- Record the director chat ids in the batch's `chats.json`.

**Checking progress**
- `director_videos_read` returns 100k+ tokens. Only ever call it from a subagent.
- `director_download_clips_ordered` returns S3 links that expire in 10 minutes. It also says "not ready"
  until a final cut exists.
- Schedule checks with `send_later` rather than polling.

**Reviewing the final**
- Download it, then run ffprobe and `transcribe.py`.
- Make a contact sheet.
- Find the scene cuts with ffmpeg's `select='gt(scene,0.30)'`, and look at frames on both sides of every
  change of location or time.
- Check that every spoken line has a caption on screen.
- Check the end card and that the shoe is a real colorway.
- Compare the words to the script.

**Delivering it**
- Set the Notion Status to "Ready to Review" and add a "### Delivered (…, in review)" section at the top
  of the page.
- Make a Drive folder per ad under `1xLpFrc2HlXBFSF7LQpJmrpio-jtw8eCL`.
- **The Drive connector can't upload files over about 7 MB** (finals are 110–190 MB), and Notion's limit
  is 20 MiB. Send Samir the MP4 with SendUserFile, and tell him in the same message that it needs dropping
  into the Drive folder by hand. Don't claim it's on Drive. Drive's `sha256:` file references don't work
  for these files either (tried 2026-12-21).
- **Create a card on the ComfortWear Creative Board for every finished video (Samir, 2026-12-21: "ensure
  that you have also created a task in our ComfortWear Creative Board as a task with the link to the FINAL
  drama ad files").** The board is data source `collection://fc6096bb-6bca-4768-8e0d-b62435082e48`.
  - First check that no card exists for that code.
  - **Task:** the brief's Naming Convention, i.e. Code_Concept_Product_Angle_Offer_ExecutionStyle (spaces
    removed)_NN/IT_CreatorType_Claude_Samir. The formula can't be read through the API, so build it from the
    brief's fields.
  - **Stage** "In Review", **V-Editor** "Claude", **Strategist** "Samir".
  - **Brief:** a relation to the tracker page. **Frame Link:** the ad's Drive folder.
  - **Revision Round:** the number of fix passes.
  - **Body:** the final file name, length, size, the Video Director chat link and open notes.
  - Then tick **Tracker created** on the brief, so the "Send to production" automation doesn't make a
    duplicate card.

**Hook variants on a finished video (2026-12-21, COM604–608)**
- Send one director_steer message per video: three 3–6s hook clips, each spliced in front of the approved
  final at a named line, one new final per hook, with the approved final left untouched.
- Check after about 30 minutes, using a subagent:
  - One video never started (idle, no hook clips), so nudge it.
  - Another built its H1–H3 finals with the captions step dropped. Ask for clean_pop captions on every new
    final.
- Raise the per-video minutes limit (5 → 8) on videos that already had fix passes, so they don't stall.
- VD sometimes saves fix passes only as workspace files (outputs/…mp4) without making a new version.
  `director_download_clips_ordered` can't serve those, so ask the Director to deliver each file as a
  final version, with no re-render.
- **Hook continuity (Samir, 2026-12-21, on COM604: "not smooth at all. The transitions do not make any
  sense").**
  - What caused it: the first bullet above only said to splice a hook clip in front of a named line.
    So StefanBrain's hook visuals went to new places ("cutting straight to the porch", a kitchen, a
    clinic). I also picked a cut-in mid-action (0:01, mid-spin), which dropped the slow dance that
    explains "Stop, stop, don't turn me". My hook review then skipped the scene-cut check under
    "Reviewing the final".
  - The hook plays in the opening scene's own place, time and wardrobe, either on camera or as a VO
    over new shots of that scene. A hook in another place only works when the next line names that
    place, and it still needs a bridge shot.
  - Cut in at the start of the opening action (the dance, the fall, the walk), never mid-action, so the
    viewer sees what causes the first line.
  - Ask StefanBrain for hook visuals that stay in the opening scene, and name that scene in the ask.
  - Before delivering, review every hook final with frames on both sides of the splice. A jump in
    place, time or action means it goes back to Video Director.

**Samir's review of COM624 V2 (2026-12-22): four rules the VD section was missing**
- **Voice delivery.** Samir: "The voiceover towards the end of the COM624 sounds robotic." The checklist under
  "Reviewing the final" covered words, captions, colorways and cuts, but never the voice. Listen to the whole
  final, above all the long direct-to-camera close, and send any flat or robotic read back to the Director for
  a warm, natural re-voice before delivering. Say "natural conversational delivery" in the director_start
  prompt.
- **Prices as numerals.** Samir: "make sure the prices are in numeric on the text rather than words. Like $160
  instead of hundred sixty." StefanBrain spells prices out ("hundred-sixty-five-dollar") and the captions copy
  the script. Ask StefanBrain for numerals in every script ($165, 60%), and tell the Director that captions
  show prices as numerals.
- **Dialogue that sounds like people talking.** Samir: "make the dialogue sound like a proper conversation, not
  a technical one." Section 4's drama rules checked the story, not the lines. The mechanism scene (slicing the
  shoe, the build) came out as a spec sheet. Before accepting a drama script, read the dialogue aloud: every
  line must be something that character would say to the person in front of her, with reactions. Send
  spec-sheet lines back to StefanBrain.
- **White captions.** Samir: "Instead of yellow color for the text, can we do white?" The clean_pop style
  highlights words in yellow. Ask the Director for plain white captions, no yellow highlight, in every
  director_start prompt and every re-render.

**Story premises are Samir's call (2026-12-24, COM588).** The COM588 teardown added a rule of my own, "never show
ComfortWear shoes on Amish feet or imply Amish endorsement", and the brief was written around it, which left the
story without a reason for "not for sale". Samir then set the premise himself: the Amish wear the shoe, made by an
ex-Amish maker who sells online and at the markets, where it's always out of stock. Don't invent restrictions on
fiction (who may wear the shoe, founder or origin stories). A scripted premise goes in the editor notes as
"scripted story, per Samir"; the only things to flag are real-world facts that are false or unknown.

**Samir's review of COM524 V2 (2026-12-23): four more rules for Video Director ads**
- **Voice quality, not just delivery.** Samir: "the voiceover sounds like she's talking on the phone." The
  COM624 rule above only covers flat or robotic reads, so a thin, narrow-band, phone-like narration passed
  review. Listen to the narrator with headphones: it must sound close-mic'd and in the room, full and warm,
  no telephone filter or compression. Say "studio-quality, close-mic, in the room, never phone-like" in the
  director_start prompt and send any thin read back for a re-voice.
- **The presented pair is White Blue.** Samir: "change the shoe colors to our White Blue shoes when her
  sister is presenting the shoes." Section 5b said "one real colorway per character" and left the pick to me
  (I chose Grey Pink). Unless Samir names a colorway, the pair a character presents or demos on camera is
  White Blue; a second character's pair can be any other real colorway.
- **Product macros show the part the line names, with no artifacts.** Samir: "there's a weird hole in the
  shoe… if she's talking about room up front, make sure she's showing the toe-box area." The review checklist
  only checked that the shoe is a real colorway. For every product close-up, check two things: the frame
  shows the part of the shoe the line is about (toe box for "room up front", outsole for "tread", heel tab
  for "pull the heel tab"), and the shoe has no AI defects (holes, missing panels, merged laces). Spell the
  shot-to-feature mapping out in the production brief and send a wrong or defective shot back.
- **Relationships in the dialogue and the read.** Samir: "Make it sound like a natural conversation between
  sisters, not strangers." The COM624 rule catches spec-sheet lines but not strangers' manners between
  people who know each other. Before production, ask StefanBrain to write every two-person exchange in the
  voice of that relationship (sisters tease, interrupt, use shorthand); in the Director prompt describe the
  relationship for each pair of voices and ask for a familiar, overlapping read; on review, listen to the
  exchange and ask whether these two sound like they've met before.

**Minutes**
- A 5–6 minute drama has used about 2 Video Minutes, and a fix pass about 1.3–1.6.
- `account_status` doesn't show the Video Minutes balance, so give estimates and say they're estimates.

## 6. Report to the user

Per task: link, concept, how it's built (one line). The columns set. The decisions only they can make
(fictional stories, unsourced stats, unconfirmed offer elements, placeholders). StefanBrain chat links
(or where `chats.json` is). Atria credits used. Keep it short; the briefs are in Notion.

## One-off requests

- "Write this script for ComfortWear" + Atria link: check whether a task already used that reference;
  deliver the spoken script in chat (hooks first, then the script as plain paragraphs), save the brief in
  the repo, Notion untouched unless asked.
- "Give me N hooks":
  - **Brief StefanBrain with:**
    - the competitor hooks from `research/hook_bank/hook_bank.json` that fit the audience, verbatim, with
      days live and copies (refreshed daily);
    - the account hook winners;
    - the body's first line, its speaker and its format.
  - **Run `scripts/copy_lint.py --hooks`** on the batch. Send back:
    - template openers ("As a podiatrist, I've…", "If you're a…" twice);
    - two hooks on the same idea;
    - too few short hooks.
  - **Return to Samir:** each hook with its in-scene headline and the winner it's modeled on. Recommend
    one, and flag script lines that break the rules (unsourced stats, offer elements, claims).
- "New concepts / a hook bank" (stem hooks, Stefan's workflow): ask StefanBrain for 30 or more stem hooks,
  each an underlying idea tied to an outside trigger (a recognisable moment, object or situation), with
  speaker, situation and the story it leads into. Judge the situation before the wording: can you picture
  it, is it a different story from the others, is the product link clear? If the batch repeats one pain
  point, follow up with: "Revisit the product page and customer testimonials, show me the situations we've
  missed, keep the strong ones and replace the repetitive ones." Pick the stems first, then the format for
  each (yapper → `yapper-briefs`; narrator, song, skit → this skill).
- "How can we apply this angle": transcript first, then StefanBrain for adaptations + outline + hooks;
  add your own analysis of what makes the reference work (hook device, open loop, villain, structure) and
  what we can't borrow (mechanisms our shoe can't claim).
