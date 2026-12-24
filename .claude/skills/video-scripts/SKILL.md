---
name: video-scripts
description: Write Meta video ad scripts for DentalPULSE from a Notion brief (the "November Scripts"-style monthly boards, DEN### pages) or an inspiration script. StefanBrain writes every word. Claude reads the brief, gathers facts and data, briefs StefanBrain, checks claims and the house style, sends bad lines back, then pastes the script into the Notion page and sets its properties. Use for "work on this brief", "write DEN###", "adapt this inspiration script", "make hooks for…".
---

# DentalPULSE video scripts

The copy rule in CLAUDE.md applies: StefanBrain writes every spoken line, SUPER and hook. Claude never writes or rewrites copy. Paste StefanBrain's lines verbatim. If a line breaks a rule, send it back in the same chat with the reason.

## Sources to read first

- `ads/brands/dentalpulse/video_script_style.md`: the owner's house style (plain words, less technical, hook checklist). It is also on the StefanBrain product.
- `ads/brands/dentalpulse/masterclass_lessons.md`: lessons from the copywriting masterclass the owner shared (9 beats, bridges, accommodation, proof ladder, offer framing) and its checklist. Use this checklist too in step 4. Also on the StefanBrain product.
- `ads/brands/dentalpulse/brand.json`: approved claims, claims to avoid, offers.
- `ads/brands/dentalpulse/research/voc/`: survey refresh, Reddit, Amazon and YouTube voice of customer, and the 60-day Atria video performance digest.
- `ads/brands/dentalpulse/stefanbrain_method.md`: StefanBrain's updated copywriting method (Dec 2026): reference roles, brief inputs, hook rules, its pre-ship checklist. Steps 2 and 4 follow it.
- StefanBrain project `proj_9ba354c8bfc94079b53e4c1347b0bd1e` (product "Dentalpulsepro" holds all the files). Use the session label `dentalpulse-video-scripts`, so every script stays in one chat. Product files are **not** mounted in new chats. Upload `video_script_style.md` and `brand.json` and pass them as `file_ids` on the first ask of every new chat.

## Steps

1. **Read the brief.** Fetch the Notion page with `include_discussions: true`. The owner attaches the **reference ad in a page comment** ("Reference: https://app.tryatria.com/ad/m…"), and a plain fetch shows the page as blank. If there's a reference, get its transcript (`inspo_ad_transcript_get`, free) and video URL (`inspo_ad_get`), and have StefanBrain model that ad's structure, beats and pacing closely, in our own words, with none of its claims. References are often competitor (Zima) ads. The concept title is the angle. If there's no reference, the brief is the concept title alone. Look at 1–2 sibling briefs on the same board with the same angle for the team's format and current offer.
2. **Brief StefanBrain in the shape it asks for** (its Dec 2026 update; details in `stefanbrain_method.md`):
   - **Reference role**, stated in words: "1:1 adaptation" (the reference's beat order, hook pattern, proof order, close and word count are the spec, and nothing is added) or "Voice/Idea reference only" (only the rhythm or premise carries over). The default is 1:1 when the owner attaches a reference.
   - **Reference media:** a transcript, or `ref.mp3` plus a frame contact sheet (`sheet.jpg`) when the reference uses cutaways, SUPERs or a whiteboard. StefanBrain can also run `transcribe_video` / `analyze_video` itself on a public link, and `get_meta_ad` on an Ad Library link.
   - **Target length:** runtime plus spoken words (about 130–160 words a minute, e.g. "~86s / ~230–260 words"), and the SUPER length.
   - **Persona**, appliance, execution style (default "AI + Existing Footage" unless the brief or user says otherwise).
   - **The belief this ad has to change** (owner, 24 Dec 2026: "We are trying to change the customer's belief about ultrasonic cleaners and cleaning dental appliances in general"). Name the one old belief the concept goes after, from the belief bank in `video_script_style.md` section 6 or the brief itself, with the customer's own words from the VOC files. This is the main job of the ad, ahead of listing claims.
   - **Claim bank, not a checklist.** Pass the approved claims as facts StefanBrain *may* use, and say plainly that it should pick only the ones that serve the belief shift. **Don't put the 6-of-7 lab test or the bundle offer in every brief** (owner, 24 Dec 2026). Mention the lab test only when the concept is about comparing pods or "which one actually works", and the bundle only when the concept is a gift or bundle. Never list claims as "mandatory". The older "keep the claims present, aggressive" direction still means: be bold, and don't soften or cut claims StefanBrain chose. It doesn't mean every claim in every script.
   - **Offer facts** (40% OFF at $99.95; 120-day money-back guarantee; 1-year warranty; Pod Denture Bundle $99.95 with 3 free gifts; Ultimate Cleaning Bundle $169.95; no named sale event unless confirmed). StefanBrain chooses how much of the offer the close needs.
   - **Vary across a batch.** When briefing several scripts at once, check that they don't all lean on the same proof, offer stack or close. Give each brief a different belief or a different way into it.
   - **Competitor naming:** say whether Zima/Sonic may be named for this concept, and pass the competitor facts.
   - **Body Line 1** must work after every hook (a short neutral bridge is allowed).
   - **"Deliver the full finished script in one pass"** plus the board layout, so it doesn't stop at an outline.
   - Relevant data points (e.g. night guard buyers who expected set-in yellow to vanish rate about 2.8★; comparison/test formats drive our ROAS).

   Don't dictate angle, tone or sample lines. Don't paste the masterclass beat list ("pain point, open loops, mechanism, alternatives, authority, product, benefits, CTA") as a must-hit list. It makes StefanBrain force extra beats. Let the reference's beat map carry the structure, and use the owner's DR elements as a reading lens in step 4.
3. **Format the team uses:** HOOK 1/2/3 (each with [visual direction], a short SUPER and a spoken line), then one SHARED BODY with [visual notes] for the editor. Name the persona each hook is for.
4. **Check before pasting:**
   - **Owner direction (24 Dec 2026): no repeated proof and offer blocks.** If a batch of scripts all end up with the lab test, the bundle offer or the same close, send the repeats back and ask StefanBrain for a different proof or close that fits that ad's belief shift. Don't check a script for "all claims present".
   - **Owner direction (4 Dec 2026): "Keep the claims present. We're going to be aggressive in the copywriting."** Don't send StefanBrain's claims back to be cut or softened. That includes medical-grade, competitor comparisons, "100% risk-free", lab-test framing and mechanism claims. Only list them in the report, in one short line, when they state a checkable fact the owner should confirm (a price, a test description).
   - Still hold: no competitor brand names unless the owner asks for them, the offer exactly as given, and always a 5-minute cycle.
   - **StefanBrain's pre-ship checklist** (`stefanbrain_method.md`, section 4):
     - **Reference lock:** beat order, proof order and close match; no added beats or jokes; naming stays identical from hooks to end card (e.g. don't call competitors "pods" and then sell "the Pod").
     - **Hooks:** one idea per hook; a concrete object or moment; three genuinely different angles; read each hook straight into Body Line 1; no hook spoils a stat the body pays off later.
     - **Logic:** every open loop pays off (each numbered reason must answer the loop's promise); the VO and the visual make the same point in each beat; one plain mechanism a viewer can restate.
     - **Voice:** read-aloud at the 60+ buyer's level (8–14 words per spoken sentence, contractions, no 5-claim run-ons); no em dashes, semicolons, symmetrical three-part lists, template openers ("If you're tired of…") or carried-over reference phrases that don't fit dentures.
     - **Facts:** competitor facts come from the brief. Invented mechanisms go in the report for the owner to confirm, not back to be cut.
   - **Style:** the checklist in video_script_style.md. Plain words ("smell", not "odor"), no warm-up lines, hooks open on the appliance/person plus one concrete problem, and the three hooks differ in angle. Style edits must never drop a claim.
   - Send fixes back to StefanBrain in the same chat, and paste only after they return. For a second opinion, ask it in a plain message for a "pre-ship critique, issues and line fixes only". There's no separate review tool.
5. **Paste into Notion** with `insert_content` on the blank page, using the board format: escaped brackets `\[ \]`, escaped `\$`, `<b>` labels. Start with one italic line: "Script written by StefanBrain…" plus the offer. End with short strategy notes. Set properties: Angle, Creator Type, Offer, Execution Style, NN/IT, Status "Ready to Review". Don't touch Strategist or V-Editor unless asked.
6. **Report** to the user: the link, the hooks (one line each), the style fixes made, any facts to confirm, and any assumptions (offer, execution style) to confirm.

## Learning loop

When the owner edits a script in Notion, fetch it, diff it against what was pasted, and add the pattern to `video_script_style.md`. Then re-upload that file to the StefanBrain product: POST to /api/developers/v1/files via curl (the proxy adds auth), then `manage_products` update `files.add`, and `files.remove` the old copy.
