---
name: yapper-briefs
description: Write "yapper" video ad scripts/briefs for ComfortWear (or any brand), with StefanBrain writing every word. A yapper is one creator talking straight to a handheld phone like an organic video (a confession, a story told to a friend, a tip passed on), not a mini-VSL, podiatrist explainer, comparison, song or animation. Covers the yapper teardown card, StefanBrain's outline-first workflow, the four pillars (emotion, trust, quiet product intro, subtle CTA), the ComfortWear translation, the yapper review checklist and hook/situation banks. Use for "write a yapper", "creator talking to camera", "UGC confessional", "organic talking-head ad", a Notion task whose concept or reference is a creator telling her own story, or "write more yapper ads".
---

# Yapper briefs

A yapper looks like a woman filmed herself on her phone to tell other women what happened to her. It sells
because it doesn't look like an ad. Everything in this skill protects that.

| | Yapper (this skill) | Mini-VSL / explainer (`video-briefs`) |
|---|---|---|
| Who talks | One creator, as herself, to camera | Narrator, doctor, founder, VO over b-roll |
| Shape | A story: her moment → her day → what she found → the one thing it changed → a quiet ask | An argument: problem → mechanism → product → proof → offer |
| Product | Arrives through someone else's tip, late, with one hero point | Introduced by the presenter, with features and demos |
| Proof | Her life changing, noticed by people around her | Demos, tests, comparisons, reviews |
| Close | "I checked the site for you" | Offer stack, urgency |
| Look | Phone held at arm's length, real room or car, native captions | Edited b-roll, graphics, callouts |

**Shared rules live in `video-briefs` and still apply:**
- StefanBrain writes every word, and there are no `[ ]` brackets in copy.
- Product facts, the current offer, claim rules and Notion columns: sections 3, 3b, 3c and 5.
- Transcripts the cheap way and Atria credit reporting: section 2.
- Helper scripts are in `.claude/skills/video-briefs/scripts/`: `transcribe.py`, `frame_sheet.py`, `sbfetch.py`, `waitfetch.sh`, `build_notion.py`.

This skill replaces three parts of `video-briefs`:
- its intro card (2b), with the yapper card below;
- its single brief ask, with an outline step then a script step;
- its review list, which you run after the yapper checks here.

Read before every yapper:
- `ads/brands/comfortwear/research/yapper_study_2026-12-11/yapper_analysis_brief.md`: StefanBrain's 7-reference teardown (all TaoClean, a 50+ audience), the ComfortWear blueprint, and two worked scripts.
- `ads/brands/comfortwear/research/stefangeorgi_x_best_practices_2026-12-11.md`: Stefan Georgi's own yapper and hook workflow, with sources.
- The `video-briefs` "read first" list (brief rules file, account learnings, mechanism playbook).
- `ads/brands/comfortwear/research/condition_mechanisms.md` (`video-briefs` section 2c). In a yapper,
  her one product line still has to fit her condition. A woman with bunions notices the room over her
  bump, not the arch. A woman with neuropathy notices nothing pressing or pinching.

## 1. Read the task, get the reference

Do this the same way as `video-briefs` sections 1–2.

- Pull frames as well as the transcript (`frame_sheet.py`). Most of what makes a yapper work is visual: where she sits, what she holds, when the product enters the frame.
- Save `<CODE>_ref.txt` and `<CODE>_visual.md`.
- If there's no reference, use one of the study references in `research/yapper_study_2026-12-11/refs/` that matches the length and speaker you want.

## 2. Fill the yapper card (`<CODE>_teardown.md`)

Quote the reference for every line of the card. Send the card to StefanBrain with the transcript.

1. **Speaker and setting.** Who she is, her age, where she films (car after a shift, bed, couch, rug), what she's wearing, and whether the phone is handheld.
2. **Length.** Words, running time, and which tier it falls in: a long confessional (4–5 min, ~900–1,000 words), a hybrid (~2 min, ~330 words) or a short cut (1:00–1:40, ~200–300 words). Ours stays within about ±15% of the reference.
3. **The opening moment.** The exact situation in the first line, plus who it calls out ("If you're a nurse over 50…").
4. **The emotion sequence**, in order, quoted. The usual run is:
   - embarrassment ("apologize for your own mouth");
   - fear (what happens if this goes on);
   - disgust or betrayal ("I have been feeding the thing");
   - the graveyard of failed fixes, with prices;
   - **absolution** ("it's not because you're gross", "it wasn't your fault").
5. **Trust devices** used. Mark each one:
   - a real, ordinary setting;
   - named people (Heather from Bible study, Kelly on FaceTime);
   - an off-the-record frame ("she lowers her voice…");
   - her own skepticism, then a check ("Come on, Donna");
   - delayed results;
   - someone else noticing (husband at dinner, a church friend, the dentist).
6. **The messenger.** Who hands over the tip, why it came up in that moment, and how that person would know.
7. **Reveal.** The % into the script where the product is named, and the % where it's shown.
8. **The hero point.** The one contrast the ad hammers (TaoClean: 40,000 vs 8,000 strokes). Note also the extras named and the reference's exact words.
9. **Price anchor.** What it's compared against (the $300 brush she already wasted money on).
10. **Close devices.** "I checked the site for you", the life-stage line, the official-link line, and whether there's a guarantee.
11. **Beat map.** Map the reference onto the 5 or 10 beats in section 3. Note which beats it skips.

## 3. Outline first, then the script (Stefan Georgi's workflow)

Stefan's own checkpoint for yappers is the outline, not the script. If the story doesn't make sense as five short notes, no line will save it.

**Ask 1, the outline.** Use `ask_stefanbrain` with project `proj_59a994cdb82b45a4b43afb8ba51c357a` and session `yapper-COMxxx`.
- Upload the transcript and visual notes (merged into one file if you're near the 10-file limit), the card, and `ComfortWear_brief_rules.md`.
- Send Samir's words, the card and the facts.
- Ask for **the outline only** in the reference's own beats, and tell it to wait for feedback.
- Where the reference doesn't set its own structure, Stefan's beats are the fallback:
  - **5 beats:** the opening moment → how the problem shows up in her day → how she came across a different approach → the product and *the one thing* it changed → one ask, and why now.
  - **10 beats (long confessionals):** hook → incident → turning point → why the usual fixes failed → discovery → her own research → decision → early days → later progress → CTA.
- Use only the beats the story supports. **Never invent an experience, a credential or a result to fill a beat.**
- Don't send writing frameworks, sample lines or a second "voice". The reference sets the voice; our brief rules give facts only. Stefan: remove "conflicting voice instructions that make the result sound unlike your reference".

**Review the outline (section 5a).** Send fixes beat by beat: "Keep beats 1–2. Beat 3 feels forced because… Return the revised outline."

**Ask 2, the script.** Once the outline connects: "This outline works. Write the complete spoken script with the corrections we agreed on, in our brief format." The format is:
- **Strategist's Note:** reference link, angle, casting, setting, how to film, landing page.
- **3 hooks**, each with its in-scene headline. Each hook is a different opening situation that leads into the same story.
- **Script | Visual** table, with no timestamp column.

Yapper visuals:
- Mostly her, to camera, phone at arm's length.
- B-roll only where she points at something (the shoe pile, the parking lot, the shoe in her hands).
- Captions as native subtitles.
- In-scene headlines on the hook row and the offer row, plus at most one more beat. More text makes it look like an ad.

Batches: one session per task. Send the outline asks in parallel, then the script asks. Save `chats.json`, and run `waitfetch.sh` in the background for each run.

## 4. The four pillars: what the script must do

From the 7-reference study. Quotes and examples are in the playbook.

**1. Emotion: make her feel seen, then forgiven.**
- Start in a specific, slightly humiliating moment she'd only tell a friend:
  - sitting on the bench while the family walks on;
  - gripping the nightstand to take her first steps;
  - shoes off in the car after a shift.
- Then the failed fixes, with real prices: Hoka ≈ $165, Brooks ≈ $140, $300 custom orthotics, gel inserts, frozen water bottles, night stretches.
- Then the **absolution**: it was never her feet or her age; the soft foam was flattening under her by afternoon. The enemy is the tool, never her.

**2. Trust: she's a person, not a spokesperson.**
- She films in a real place and names real people in her life.
- Someone passes her the tip quietly and off the record.
- She doubted it, and the result took a while.
- Someone else noticed the change before she said anything.
- Let her ramble a little and correct herself ("it was a Tuesday, no, Wednesday"). Polish kills it.

**3. Quiet product intro: someone else's tip, one hero point.**
- **The messenger names it**, never self-discovery and never a Google search: a charge nurse, a podiatrist (first name only), a friend on a trip.
- The tip has a reason to come up: she was seen wincing, or she complained first.
- The messenger only says what that person would know.
- **The tip stays short.** Product detail moves into her own later look ("when they came, I pressed the insole…").
- **One hero point**, plus at most the reference's extras plus one, and each extra tied to her story: the toe box for swelling at the end of a shift; no-tie laces for stiff mornings.
- The price is anchored against what she already wasted, without a dollar price for our shoe.
- Reveal where the reference reveals it, which is usually 40–60% into long cuts. This conflicts with the account learning to reveal early, so say so in the editor notes, and have the Strategist's Note offer an answer-first cutdown (see section 7).

**4. Subtle CTA: a favour, not a pitch.**
- "I went back to their site this morning because I'm ordering a second pair in Burgundy for my sister…"
- Then: 60% off sitewide plus free shipping through Dec 31; the 30-day money-back guarantee ("wear them on your real shifts for a month"); HSA/FSA funds before Dec 31.
- Then "use the link below so you land on the official ComfortWear site."
- A life-stage line is allowed ("at our age, our feet aren't something to gamble on").
- No countdowns and no "hurry".
- No facts about knockoffs or copies, unless Samir confirms they exist.

## 5. Review

### 5a. Outline and script checks (yapper-specific; run these first)

- **Reason to be said.** For every line, ask why this comes up now and how this person knows it. A friend suddenly explaining arch mechanics, unprompted, fails.
- **Recommendation vs pitch.** Find the line where she starts reciting the product page. Cut it back to the one thing that changed for her, or move it into her own research.
- **The payoff happens while she's wearing them.** No barefoot out-of-bed miracle and no "my heel healed". The proof is a moment in the shoes, such as the garden walk redone or the drive home after a shift, noticed by someone else.
- **No invented beats or numbers.** No "half his patients", no "thousands of nurses", no knockoff facts, no credential she doesn't have.
- **Read it aloud.** Listen for sudden questions, the same thing explained twice, big metaphors, phrases she'd never say, missing contractions, and words from our brief ("exact 30-day", "anatomical" said three times).
- **The hook leads into the story.** The first body line continues the hook's exact situation, and the open loop pays off.
- **The timeline adds up.** Months of pain → the tip → first wear → payoff, with no contradictions.
- **Length** is within about ±15% of the reference, and the reveal % is near the reference's.
- **Consistency:** one colourway per script across the note, the b-roll and the table; the persona's age and job match the casting.
- **No reuse:** product lines aren't copied from the last yapper batch. Run a phrase count against the previous batch.

### 5b. Then the `video-briefs` section 4 checklist

Claims, offer wording, hands-free wording, stock phrases, competitor prices, and so on.

Send substantive fixes back in the same chat ("keep everything else as is, return the full revised brief"). Small ones go in the editor notes.

## 6. Notion, report

Follow `video-briefs` sections 5–6, with these yapper settings:
- **Execution Style:** "UGC" (or "UGC + Existing Footage" with real persona b-roll).
- **Creator Type:** the persona (for example a nurse woman 50+).

Editor notes always include:
- **Casting:** one real woman matching the persona, who can tell a story unscripted.
- **Filming:** handheld phone in the stated setting, no studio light, one take per section if possible.
- **Captions:** native style, inside Meta's safe zone, 9:16.
- **End card:** "60% off with 30-day money-back guarantee, HSA/FSA eligible".
- **The cutdown:** an answer-first version (see section 7).

## 7. Scaling yappers (Stefan's hook and situation workflow)

- **Stem hooks.** For a new batch, ask StefanBrain for 30 or more stem hooks, the ideas behind openings, before any scripts. Each is tied to an **outside trigger**: a recognisable moment, object or situation (the nurses' station at 3 a.m., the bench at the botanical garden, the closet shelf of $165 shoes).
  - Judge the situation before the wording: can you picture the moment, is it a different story from the others, is the product link clear?
  - If the batch repeats itself: "These keep focusing on X. Revisit the product page and customer testimonials, show me the situations we've missed, keep the strong ones and replace the rest."
  - Pick stems first, formats second (yapper, faceless narrator, song).
- **20 situations, same core emotion.** To refresh a winning yapper, keep its emotion (shame at the bench, a betrayal by the shoe) and ask for 20 new characters, settings and events, a few sentences each. Pick, then outline.
- **Microvariants.** For a script we're producing, add 5–7 alternate openings (different situations, same body) on top of the 3 hooks, so the editor can cut several hook versions.
- **Cutdowns.** Every long yapper gets a ~60–90s answer-first cutdown with the product named in the first 15–30s, for the account's early-reveal learning and for retargeting. StefanBrain writes it in the same chat.
- **Execution matters as much as copy.** Stefan: "A winning creative is only 30% about copy". The creator, her delivery, the edit, pacing, captions, opening shot and footage make up the rest.
  - Review every cut that comes back.
  - Never call a yapper angle dead until you've checked how it was executed (hook, creator, edit, formats tried, how many times).
- **Hook rate** is 3-second views ÷ impressions. If the hook holds but the ad doesn't sell, look past the hook.
- **Batch mix (Double 80/20).** About 80% proven formats and 20% experimental. Within the proven share, about 80% validated angles and 20% new or retested angles.
