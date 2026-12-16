# Notion iteration tasks, 2026-12-16: reference material

Read-only pass. No ad copy written, no Notion page edited, Atria not called.

## Blocker: the reference videos could not be downloaded

Every page has one page-level comment ("Reference", "Reference:", "Reference attached") with **video attachments only**: 2 videos on 8 pages, 1 video on COM572. **No comment has an Atria link or any other URL.**

The Notion MCP exposes only `video-attached-count` on a comment. It gives no `notion-file-block://` reference, file id or URL for the attachments. Here's what was tried:
- `notion-get-comments`: by page, by `discussion_id`, and with `include_resolved`.
- `notion-get-file-download-urls` with refs built from the comment id: `invalid_reference`.
- `notion-get-file-content` with the comment URL: `validation_error`.
- `notion-fetch` on the `discussion://` URL: "not currently supported".

Earlier batches hit the same wall: `notion_briefs_2026-12-07/COM515_teardown.md:5` and `notion_briefs_2026-12-09/COM523_teardown.md:3`.

So there are **no `<CODE>_ref1/2.txt` transcripts, no contact sheets and no `<CODE>_ref_notes.md`** for this batch. Unblock it in one of two ways:
- Samir pastes the Atria / FB-preview links, or drops the mp4s into the repo or scratchpad.
- Or we look up each original ad's Atria id and pull `inspo_ad_transcript_get` (1 credit each; not done, per instructions).

The local research below covers the **original ads each concept iterates**. Most of the references are probably cuts of these originals.

Path prefixes: `R/` = `ads/brands/comfortwear/research/`, `S/` = `ads/brands/comfortwear/scripts/stefanbrain/`.

**Common properties on all 9 pages:** Angle empty, Learnings empty, Month = December, Send to production = No, Tracker created = No. Status, NN/IT, Product, Creator Type, Offer and Execution Style are all unset. All bodies are **blank**.

---

## COM556: page 43723caff4448089bd35d85a02e35e6b
- **Concept:** "Kyro369v2 with flat feet"
- **Reference:** comment "Reference" + 2 attached videos (inaccessible). No Atria link.
- **Durations / transcripts:** n/a (blocked).
- **Original ad (Kyro369v2, the Europe 4-shoe travel test):**
  - Transcript: `R/stefanbrain_kb/video_transcripts.md:35` (TOFv1_HF7 | Kyro369v2 hook2 – Copy) and `R/stefanbrain_kb/source_transcripts.md:5-31`.
  - Earlier iterations: COM16 `R/stefanbrain_kb/scripts_2026_apr_aug.md:75`, COM179 `:4431`, COM197 `:4901`, COM210 `:5418`, COM211 `:5498`; COM230 `R/stefanbrain_kb/scripts_2026_catalog.md:45`; COM387 avatar version `R/stefanbrain_kb/scripts_2026_sep_nov.md:10465`.
  - Mechanism lines: `R/mechanism_playbook.md:24,66,97`.
  - Flat-feet mechanism (firm arch stops the inward roll; the foam-collapse enemy fits flat feet): `R/condition_mechanisms.md:21,51`.
- **Performance:**
  - `R/stefanbrain_kb/source_transcripts.md:9`: "Spend $78,170 · ROAS 1.41 · CPA $70.36 · 1111 purchases" (family); `:11` "Kyro369v2 hook2 – Copy … $75,363, ROAS 1.40".
  - `R/winning_patterns_for_briefs.md:36`: "Kyro 369 travel test **$66.6k**".
  - `R/wearortho_deepdive_learnings.md:34`: "Kyro369v2 hook2 – Copy | … ~1.33 → 1.06 → 0.93 → 1.23 → **0.79** | $3,797, CPA $115, CPM $179; 14d $8,430 @ 1.03 | Loser for 4 weeks despite the best hook rate (62%)".
  - `R/wearortho_deepdive_learnings.md:49`: "62% hook, 17–18% hold, sub-1.0 ROAS" (the hook names no one).
  - `R/wearortho_deepdive_learnings.md:33,62`: COM367_HO1 (same script, product on feet from frame 1) "1.92 → 1.69"; "Product in frame 1 beat the same voiceover twice".
  - `R/stefanbrain_kb/ad_account_digest.md:91-92`: COM367_HO1 "spend 227 · ROAS 1.92 · purchases 5.0".
  - Compliance: still carries the 45-day guarantee and "Show Now" with no link (`R/wearortho_deepdive_learnings.md:94-95`).

## COM555: page 43723caff44480c7a49be9a867eb6966
- **Concept:** "We asked 500 nurses with bunions"
- **Reference:** "Reference" + 2 attached videos (inaccessible). No Atria link.
- **Original (COM284 survey skeleton):**
  - Script: `R/stefanbrain_kb/scripts_2026_sep_nov.md:2434`; `S/notion_briefs_2026-12-07/refs/COM284_reference.txt`; teardown `S/notion_briefs_2026-12-07/COM284_teardown_base.md`; Notion page `R/stefanbrain_kb/winning_briefs.md:37`.
  - Earlier "asked 500" briefs to avoid echoing: COM429/430/432/436 (`S/notion_briefs_2026-11-19/`), COM440/445, COM448/451, COM515/519/520 (`S/notion_briefs_2026-12-07/`), COM523, COM526, COM537.
  - Bunion mechanism (toe-box shape, not arch foam): `R/condition_mechanisms.md:4-9,46,62,77`; `R/condition_research_2026-12-16.md`.
- **Performance:**
  - `R/stefanbrain_kb/ad_account_digest.md:110-111`: "TOFV1_KW1 | COM284_HO1 — spend 6,130 · ROAS 2.58 · purchases 153.0".
  - `R/wearortho_deepdive_learnings.md:21`: "2.14 → 2.29 → 2.14 → 2.11 → **1.42** | $3,711, CPA $70; 14d $6,417 @ 1.71. Retargeting cut 3.72 → 3.99".
  - `R/wearortho_deepdive_learnings.md:51`: winners at "52–60% [hook] with 26–29% hold (COM284…)".
  - `R/wearortho_deepdive_learnings.md:99`: COM374 = COM284 without the podiatrist "fell to 0.73".
  - `R/winning_patterns_for_briefs.md:35`: "$6,130 at 2.58 ROAS, 153 purchases, the #1 current winner".

## COM571: page 43823caff444804ab51cf648dfb45ef2
- **Concept:** "Skechers & Crocs iteration H2_COM388_COM284_2 shoe comparison iteration_Ortho_Overweight"
- **Reference:** "Reference: " + 2 attached videos (inaccessible). No Atria link.
- **Originals:**
  - COM388 "COM284_2 shoe comparison iteration" (Overweight + Disney, Black Friday, AI + Existing Footage). Its body is blank in the catalog: `R/stefanbrain_kb/scripts_2026_sep_nov.md:10470-10473`.
  - COM284 is listed above. `R/stefanbrain_kb/winning_briefs.md:37` says COM284 was "iterated as COM388, Black Friday".
  - The only earlier brief that cites COM388 is COM432: `S/notion_briefs_2026-11-19/COM432_brief.md`.
  - Named-rival teardown rule (Skechers etc.): `R/wearortho_deepdive_learnings.md:156`, `R/winning_patterns_for_briefs.md:51`. Skechers also comes up in `R/iteration_research_2026-12-14/B_plussize_cobblestones.md`.
- **Performance:** none found for COM388 itself. Use COM284's numbers (see COM555).

## COM572: page 43823caff44480568f76c80de4e85009
- **Concept:** "Brooks, New Balance, OnClouds iteration COM483_COM387 H2 iteration for Disney"
- **Reference:** "Reference attached" + **1** attached video (inaccessible). No Atria link.
- **Originals:**
  - COM387 H2 is the Kyro369v2 podiatrist/avatar version, "Stop packing Hokas or Brooks for Europe". Transcript: `S/notion_briefs_2026-12-03b/refs/COM387_H2_transcript.txt`.
  - COM483 is our Disney adaptation of COM387 H2, briefed as COM497: `S/notion_briefs_2026-12-03b/COM497_brief.md` with notes in `S/notion_briefs_2026-12-03b/notes.json:2-4`. It was renamed COM483 (`R/mechanism_review_2026-12-03/reference_vs_brief_pairs.txt:316`).
  - Mechanism review: `R/mechanism_playbook.md:96`.
- **Performance:**
  - `S/notion_briefs_2026-12-03b/COM497_brief.md` (Reference section): COM387 H2 "4:14 runtime, CAD 82 spend, 2.56 ROAS in the last 7 days; Meta headline '2026's Favorite Shoes For Traveling'".
  - Kyro369v2 family numbers: see COM556.

## COM573: page 43823caff44480dabd74d8c775c07314
- **Concept:** "5 Plus-sized travel to Europe cobblestone iteration COM423"
- **Reference:** "Reference:" + 2 attached videos (inaccessible). No Atria link.
- **Original (COM423 "COM336 Authority figure added"):**
  - Hooks and script: `R/stefanbrain_kb/scripts_2026_sep_nov.md:11702`.
  - COM336 transcript: `R/stefanbrain_kb/video_transcripts.md:55-57`.
  - Plus-size × cobblestone research: `R/iteration_research_2026-12-14/B_plussize_cobblestones.md:167-172,328,374`.
  - The 4-shoe Europe structure is also in COM472's original (see COM574).
- **Performance:**
  - `R/wearortho_deepdive_learnings.md:31`: "COM423_HO1 | COM336 plus a lab-coat authority figure | new: 1.54 | $1,494, CPA $68, CPM $228 | Near-miss. Names the shoe at 1:47 and links to the summer page".
  - `R/wearortho_deepdive_learnings.md:30`: COM336 "1.75 → **1.97** (CPA $48) → 1.39 → 1.27 | $3,828, CPA $74; 14d $6,228 @ 1.32".
  - `R/stefanbrain_kb/ad_account_digest.md:50-51`: COM336 "spend 869 · ROAS 2.03 · purchases 18.0".
  - `R/wearortho_deepdive_learnings.md:43`: COM336 retargeting 4.81.
  - Compliance: COM423 has a 45-day badge, 40%/60% mixed offers, "Black Friday only" and the summer landing page (`R/wearortho_deepdive_learnings.md:92,95,96`).

## COM574: page 43823caff444809fb102d0b927e5c028
- **Concept:** "Heavier nurse with bunions iteration COM472_If you're a bigger woman, this one's for you"
- **Reference:** "Reference " + 2 attached videos (inaccessible). No Atria link.
- **Original (COM472):**
  - Our brief: `S/notion_briefs_2026-11-30/COM472_brief.md`. It is built on Atria m1776127560100667 (ComfoFeet "5 Men Over 400 lb Wear-Test", 111s). Notion page 42823caff444807ca417e418dd69a944 (`S/notion_briefs_2026-11-30/chats.json:23-29`).
  - Reference transcript vs our script: `R/mechanism_review_2026-12-03/reference_vs_brief_pairs.txt:81`.
  - Mechanism lines: `R/mechanism_playbook.md:64`.
  - Follow-up: `S/notion_briefs_2026-12-10/COM535_teardown.md`.
  - Bunion mechanism: `R/condition_mechanisms.md:46`.
- **Performance:** none found for COM472.

## COM575: page 43823caff4448032b2a8d8256576c7ea
- **Concept:** "Testing expensive shoes in Japan COM423 iteration"
- **Reference:** "Reference: " + 2 attached videos (inaccessible). No Atria link.
- **Original:** COM423 / COM336, same as COM573.
  - Japan material: `R/iteration_research_2026-12-14/A_disney_travel.md:206,212,340,365`.
  - An earlier Japan reference: `S/notion_briefs_2026-12-14/COM544_ref.txt`, `COM544_visual.md`, `COM544_teardown.md`.
- **Performance:** same as COM573 (COM423 1.54 on $1,494; COM336 1.97 peak).

## COM576: page 43823caff4448090947ff669c8320689
- **Concept:** "Two nurses with bunions iteration COM450_HO3"
- **Reference:** "Reference: " + 2 attached videos (inaccessible). No Atria link.
- **Original (COM450, "I treated two nurses over 40"):**
  - Our brief: `S/notion_briefs_2026-11-26/COM450_brief.md`. **Hook 3 = "The Soft Shoe / Cushion Trap"** (lines 40-43). That's a plantar fasciitis / squishy-foam mechanism and does NOT carry over to bunions.
  - Reference: Atria m1133597489218716 (Dr. Stephanie Brown, "two women with identical plantar fasciitis"). Notion page 42123caff4448052b379d6e683331da0 (`S/notion_briefs_2026-11-26/chats.json:5`).
  - Reference vs brief: `R/mechanism_review_2026-12-03/reference_vs_brief_pairs.txt:39`.
  - Mechanism lines: `R/mechanism_playbook.md:71,76,92`.
  - Bunion mechanism: `R/condition_mechanisms.md:46`.
- **Performance:** none found for COM450.

## COM577: page 43823caff44480318640d2ee172fe62a
- **Concept:** "Two teachers with plantar fasciitis iteration COM450_HO3"
- **Reference:** "Reference: " + 2 attached videos (inaccessible). No Atria link.
- **Original:** COM450, same as COM576. Hook 3's cushion-trap mechanism **does** fit plantar fasciitis (`R/condition_mechanisms.md:45`). Swap the nurse/12-hour-shift setting for teachers.
- **Performance:** none found for COM450.

---

### Notes
- The old tracker catalog (`R/stefanbrain_kb/tracker_old_version_catalog.md`) reuses COM numbers for different ads, for example COM423 = "1960NurseStory static". **Ignore it** for these codes. The 2026 tracker files are `scripts_2026_*.md`.
- Same originals across tasks:
  - COM573 + COM575 (COM423)
  - COM576 + COM577 (COM450_HO3)
  - COM555 + COM571 (COM284)
  - COM556 + COM572 (Kyro369v2 / COM387 family)
