# StefanBrain's updated copywriting method (Dec 2026)

Source: StefanBrain's answer on 19 Dec 2026 (chat 359e6b40, session `skills-update`, DentalPULSE project), when asked what changed in its copywriting skills for video scripts. These notes describe how it works, so we brief it and review its output the same way. They aren't ad copy.

## 1. What changed

- **Reference roles are kept apart.**
  - *1:1 adaptation:* the reference is the spec. Beat order, hook pattern, proof order, close and spoken word count stay faithful. Nothing extra gets added: no new angles, jokes, claims or beats.
  - *Voice* or *Idea* reference: only the rhythm or the core premise carries over, and the beats are built fresh.
- **The layout matches the format.**
  - Single-speaker talking-head formats (creator, specialist, UGC testimonial, founder) are written as continuous spoken paragraphs with contractions.
  - Multi-character scenes and voiceover-edited listicles and demos stay in `[Visual]` + `VO` beats.
- **Hook standards:**
  - one curiosity loop per hook;
  - anchored on a concrete visible object or moment;
  - no technical spec dump in line 1, unless it's a visual demo from second one;
  - the three hooks differ in angle and structure, with no template openers;
  - some hooks are short (about 8 words or fewer, where the reference allows).
- **Hook-to-body joining:** each hook is read straight into Body Line 1 to check that the transition works.
- **Continuity checks:**
  - who knows what, and how they learned it;
  - which props are in frame;
  - how time passes;
  - **naming stays identical** from hooks to end card (product, offer, guarantee, enemy labels).
- **Read-aloud and anti-AI pass:**
  - no em dashes, semicolons or symmetrical three-part lists;
  - no brochure phrasing;
  - 8–14 words per spoken sentence, at the buyer's reading level.
- **Outline first by default** for fresh scripts with no strict 1:1 reference. Writing "Deliver the full finished script in one pass" in the brief skips the outline pause.

## 2. What it wants in a brief

**Keep sending:**
- The reference audio or transcript, plus a frame contact sheet (`ref.mp3` + `sheet.jpg`) when visuals matter. This also works for YouTube links that block fetchers.
- The reference role in words: "1:1 adaptation" or "Voice/Idea reference only".
- The target runtime and spoken words (about 130–160 words a minute), plus any SUPER length limits.
- The exact persona, SKU, offer, approved and avoid lists, and whether competitors may be named for this concept.
- "Deliver the full finished script in one pass", plus the board layout (HOOK 1/2/3 → SHARED BODY).

**What gets in the way:**
- **Style file vs. aggressive-claims rule with no priority.** The fix is to list the mandatory claims for the ad apart from optional ones, and to say that the owner's "keep claims present" rule overrides the style file's "one simple mechanism line". Without that, scripts either drop specs or cram them into breathless run-ons.
- **Project files aren't mounted in new chats.** Attach `video_script_style.md` and `brand.json` as `file_ids`, or put the non-negotiables in the prompt.
- **Masterclass beat lists in single-script briefs** ("pain point, open loops, mechanism, alternatives, authority…"). These push it to force extra beats. Let the reference's beat map carry the structure.
- **An unanchored Body Line 1.** Say whether it's locked to Hook 1 or can use a short neutral bridge that works after all three hooks.

## 3. Tools and modes

- There's no separate review tool. For a critique, send the script in a plain message asking for a "pre-ship critique", and say whether you want issues plus line fixes or a full rewrite.
- **Reading references:**
  - `transcribe_video`: spoken words only.
  - `analyze_video`: on-screen text, cuts and framing.
  - `get_meta_ad`: an Ad Library link, giving primary text, headline, CTA and transcript.
  - StefanBrain runs these itself from a link in the message.
- **Competitor research before briefs:** `swipes_research_brief`, `swipes_search_ads`, `swipes_get_brand`, `swipes_get_ad`. Use them to see what Zima, Sonic and others are running.
- **Our own account:** `meta_ads_insights` / `meta_ad_copy`, for top-spend winners and hook/hold rates.
- **Angles and voice of customer:**
  - `scrape_social_comments`: buyer language from specific links.
  - `find_angles`: kinds `research`, `from_claim`, `variation`.
  - `research_shortform`: organic TikTok/IG trends and creators.
- **Prompt-level modes:** "1:1 adaptation", "Voice/Idea reference only", "Deliver the full finished script in one pass".

## 4. Pre-ship checklist (use it in our review step)

1. **Brief, reference and naming lock**
   - The script matches the reference's beat order, hook grammar, proof order, close and word count.
   - No extra beats, jokes or unrequested claims.
   - The mandatory offer details, prices, guarantee and topics are present.
   - No naming drift across hooks, body and end card.
2. **Hooks and the first 25%**
   - One dominant idea per hook.
   - A concrete object or lived moment opens the loop, and the explanation is held back until the turn.
   - Each hook reads cleanly into Body Line 1, with no jump, contradiction or spoiled payoff.
   - The three hooks test genuinely different triggers.
3. **Story, cause and effect, visual logic**
   - Skeptical-stranger test: cut or clarify any line that makes a cold viewer ask "what does that mean?"
   - Every promise in the hook or Beat 1 pays off. Each numbered reason must answer the loop's promise.
   - The VO and the visual or SUPER make the same point in each beat.
   - There's one plain-English mechanism a viewer can restate after one watch.
4. **Voice and AI tells**
   - Spoken paragraphs for talking heads; `VO`/`[Visual]` beats for edited voiceover ads.
   - Read aloud at the 60+ buyer's level: contractions, plain words ("smell", "get rid of"), short sentences, no stacked run-ons.
   - No em dashes, semicolons, three-part symmetrical lists, template hook starters or hedged closers.
   - No phrases carried over from the reference that don't fit the product (e.g. "how your feet feel" turning into "how clean your dentures feel").
5. **Claims and platform safety**
   - Every number, study and competitor claim comes from the brief's facts.
   - For DentalPULSE, the owner's 4 Dec rule still applies: keep claims and be aggressive. A mechanism StefanBrain invents goes in the report for the owner to confirm. It isn't cut.

## How we apply it

`.claude/skills/video-scripts/SKILL.md`, steps 2 (brief) and 4 (check), follows this file. First applied to DEN410 on 19 Dec 2026.
