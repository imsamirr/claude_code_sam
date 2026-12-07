# How to write a reference teardown (Dec 7 batch)

You're analyzing reference ads for ComfortWear video briefs. **You don't write any ad copy.** StefanBrain writes every word later. Your job is to study the reference closely enough that the writer can reproduce what makes it work.

## Read first
- `/home/user/claude_code_sam/ads/brands/comfortwear/research/mechanism_playbook.md`: the intro card, the eight devices, the feature map and the claim limits.
- `/home/user/claude_code_sam/ads/brands/comfortwear/research/ComfortWear_brief_rules.md`: product facts, offer and claim rules.
- `/home/user/claude_code_sam/ads/brands/comfortwear/scripts/stefanbrain/notion_briefs_2026-12-07/tasks.json`: each task's concept (Samir's idea) and comment.
- The reference files in `.../notion_briefs_2026-12-07/refs/`:
  - `<adid>_transcript.txt` (timed);
  - `<adid>_visual.md` (format notes);
  - `<adid>_sheet.jpg` when it's there. Contact sheets for most ads are in `/tmp/claude-0/-home-user-claude-code-sam/36efec24-4edc-56d3-b649-64b4625952cf/scratchpad/refs_1207/`, and you can Read them as images.

## Write one file per task: `.../notion_briefs_2026-12-07/<CODE>_teardown.md`

Quote the reference verbatim wherever the card asks for a quote. Use timestamps.

1. **Reference:** ad id, brand, product sold, length, format (from the visual notes).
2. **Why it works**, 5 to 8 bullets. Be specific:
   - the hook device and its exact words;
   - the open loop;
   - the villain;
   - the emotional arc;
   - the rhythm (sentence length, repetition, callbacks);
   - the proof;
   - how it handles price and the offer;
   - the close.
3. **Structure map:** the reference beat by beat, with timestamp and percentage through. Each beat gets its function (hook, stakes, enemy, discovery, reveal, proof, offer, CTA) and a short verbatim quote. Count the words in the whole transcript.
4. **Reference intro card.** Fill every field of the template in `mechanism_playbook.md`:
   - hook device;
   - enemy or reframe, quoted;
   - product reveal: % through, who delivers it, and which of the 8 devices;
   - bridge line, quoted;
   - analogy or coined name, quoted;
   - the features named, with the count and each in exact words;
   - the proof event;
   - the one-for-one map to true ComfortWear features (use the feature map in the playbook);
   - what we can't claim, and how that sentence should be handled;
   - the hero feature for our script.
5. **Adapting to Samir's concept.** Map the concept onto the reference's structure: which beats carry over unchanged, which get swapped, and where the concept's specific situation goes. Examples of situations: Target store aisle, one nurse finishing her shift vs one calling in sick, plus-size Disney with 3 parks vs 1, European cobblestones, neuropathy, back-to-back 12s, ELI5, heavier women with knee pain, knees/hips/back "jammed".

   Also list:
   - what in the reference is **not transferable** (product type, socks vs shoes, compression, barefoot, nerve claims, stats, prices, guarantees, customer counts);
   - the safe replacement for each.
6. **Account fit.** Which of these apply, and how:
   - audience named in line one;
   - podiatrist or doctor early;
   - reveal timing vs our early-reveal learning (keep the reference's structure, but flag a late reveal);
   - the proof event on camera;
   - a non-discount reason to buy now (Dec 31 FSA deadline, gifting, New Year, a trip);
   - the landing page.
7. **Competitor examples.** Load `mcp__stefanbrain__swipes_search_ads` and `mcp__stefanbrain__swipes_get_ad` with ToolSearch. Find 1 or 2 long-running comfort-footwear, insole or sock ads that **introduce their product with the same device** as this reference. Give their ids and what the stored transcript or read shows, quoting only what's stored. If the search returns nothing useful, say so. Don't spend more than about 4 searches per task.
8. **Length target:** the reference's word count, and the matching target for our script (±15%).

Keep each file under about 1,200 words. Don't open anything outside `/home/user/claude_code_sam` and the scratchpad path above.
