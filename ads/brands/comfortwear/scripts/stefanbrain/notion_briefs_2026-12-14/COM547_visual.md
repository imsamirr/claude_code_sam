# COM547 reference: visual + editing teardown

Reference: https://app.tryatria.com/ad/m1835627870821940 · Diabetic Relief Journal / ComfoFeet "Ultra Comfy" · 2:16 · 720x1280 (9:16), 30 fps
Samir: "focus on the way the editing is done in the reference." Most of this file is about the edit.
Frames and contact sheet: `/tmp/claude-0/-home-user-claude-code-sam/36efec24-4edc-56d3-b649-64b4625952cf/scratchpad/refs_1214/m1835627870821940/sheet.jpg` (one frame every 2 s), plus dense 3–5 fps strips in `dense/`.

## Speaker
- No on-camera speaker. It's a calm, authoritative, mid-paced **AI male voiceover**, in the third person ("he", "his"), with a documentary/case-study tone. It's fast at ~207 wpm, but evenly delivered with no music swells or pauses.
- The subject is an **AI-generated, heavy-set white man, 50s–60s**, grey hair, in a T-shirt and shorts. He's never on camera speaking, only acting the beats (walking, sitting on the bed edge tying laces, peeling socks off, frowning, rubbing his forehead).
- 1:12: a doctor character (grey hair, white coat) examines his foot on a holographic exam box. It's the only second character, and he's silent.

## Setting / look (the whole ad is one visual system)
- **100% AI-generated 3D, in a "medical X-ray hologram" look.** The man, his feet and shoes are rendered as a glowing **orange thermal-wireframe body** (a mesh grid over the skin) inside a **dark navy void with neon-blue wireframe rooms**: a holographic door frame, a bed, a shoe rack, a front door. Floors are glossy black with grid lines and mirror reflections.
- The old shoes are **blue/grey sneakers with a visible New Balance "N"** (the logo isn't blurred). They're often drawn as **translucent blue glass shells**, so you can see the orange toes crammed against the toe cap.
- **The problem is shown as red glow:** pulsing **red concentric rings / sonar ripples** on pressure points, red hot-spots on the tops of the toes, a red blister dome that swells and brightens over a held shot (1:04–1:07), and a darkened, infected toenail (1:14–1:16).
- **The solution shoe is shown as glowing orange mesh too.** The same thermal material as his body, so shoe and foot look fused. It's never shown in a real photo until the end card.
- The colour logic: blue = the old, wrong shoe; red = damage; orange = the body and the good shoe. In the solution section (1:17–1:40) the toes inside the translucent blue shell **lose the red glow** and spread out.

## Editing (the brief for the editor)
**Cut rhythm**
- **About 70–110 shots in 136 s, so a cut every ~1.2–2.0 s** (~0.5–0.85 cuts/s).
  - ffmpeg scene detection finds 69 hard cuts at threshold 0.3, and 114 at 0.15. The 0.15 count includes some red-pulse flashes. A hand check of 0–8 s at 3 fps shows 5 shots in 8 s.
  - The longest shot is ~5 s (the face push-in on "lose a toe, or even his entire foot", 1:08–1:12).
  - The shortest are ~0.3 s.
- The pace stays **very even across the whole ad**:
  - 0.76 cuts/s in the hook;
  - 0.91 in months 1–3;
  - 0.85 in the numbness/infection beat;
  - 0.85 in the solution;
  - 0.72 on the offer.
- There's no fast-cut montage and no slowdown. The rhythm comes from **cutting on every clause of the VO**: one new image per caption phrase, and the image literally illustrates the words ("He buys another insole" = a hand sliding a blue insole into the sneaker; "collecting dust" = the old sneakers by the front door, a slow dolly).
- **Shot pattern per beat: wide → medium → extreme close-up.** First the man in the room (walking or sitting on the bed), then the shoe on the foot, then a macro X-ray of toes inside the shoe with the red ring. This repeats for each "month" chapter.

**Camera moves / zooms**
- **Every shot moves.** Nearly all are a **slow push-in (digital zoom/dolly-in)** or a slow tracking dolly:
  - a wide walking shot that tracks back as he walks toward the lens (0:00–0:02);
  - a low-angle dolly down his legs to the sneakers (0:02–0:03);
  - a push-in on the toe X-ray (0:03–0:05);
  - a push-in on his worried face (1:08–1:12);
  - a slow dolly along the old sneakers by the door (1:46–1:49).
- No whip pans and no handheld shake. The moves are smooth and "medical/documentary".
- **Within-shot animation does the work a zoom would:** red rings pulse outward, the blister grows and reddens over the shot (1:04–1:07), and the red hot-spot on a toe brightens.

**Transitions**
- These are mostly **hard cuts**.
- There's one **red flash/red-tinted frame** at the first time marker ("After the first month", ~0:05): the wireframe room flashes red, then returns to blue. Use it at chapter turns.
- No wipes, no zoom transitions, no glitch effects.

**On-screen text**
- **Only captions**, burned in. They're white, bold, rounded geometric sans (Montserrat/Poppins Bold style), small (~5% of frame height), with a soft drop shadow and no box. They're **centred at about 60–68% of frame height**, so they sit over the subject's shins or toe box, inside the Meta safe zone.
- **Typewriter reveal with a white block cursor (▌):** each caption types on letter by letter in sync with the VO, then holds. There are 1–2 lines and about 3–7 words per caption.
- Captions are **mostly lowercase sentence fragments** ("this is what could happen", "to a man over 50 with diabetes"). The VO punctuation isn't shown.
- **There's no headline, no hook text box, no feature callouts, no price/offer graphic, no stars, no logo bug** during the video. The month markers ("after 2 months", "after 3 months", "by month four") are just typed captions; there's no title card.
- The product name appears only as a caption at 1:58 ("that's ComfoFeet Ultra Comfy"), and the offer only as captions ("along with a 30 day money back guarantee").

**B-roll sources**
- **All of it is AI-generated** in the one hologram style, with no stock footage, no UGC and no real product footage. It's likely image-to-video clips (Kling/Veo style) from a consistent character, with matching style prompts.
- The only real asset is the **end card (2:12–2:16)**: a white background, the ComfoFeet logo (top left), a real product photo of the grey knit sneaker, and a red rounded "SHOP NOW" button.
- For ComfortWear, the brief rules say to use real shoe footage and allow AI only for fully animated ads. This is a fully animated ad, so an AI hologram treatment is allowed. Still, plan the **end card and at least one solution shot with real ComfortWear product footage** (or a hologram-styled version built from real product photos) so the shoe on screen is our real shoe.

**Sound design**
- The VO starts at frame 1 (-16 dB in the first 0.6 s) and runs wall to wall with no breaths left in: never a silent gap of more than 0.3 s at -40 dB.
- There's a **low, continuous music/ambient bed** under it. It sits at about -31 dB on the end card after the VO stops, which is roughly 14 dB under the voice. It has noticeable low-end energy (a soft cinematic/ambient pad), with no beat drop or stinger audible in the levels.
- SFX (whooshes on cuts, a heartbeat or pulse under the red rings) can't be confirmed from the levels alone. **Editor: listen to the reference in Atria and match the bed. If there's a pulse/whoosh layer, copy it.**
- There's no musical change at the product reveal. The tone stays even and clinical to the end.

## Timeline / beat map
| Time | Beat | Visual |
|---|---|---|
| 0:00–0:05 | Hook: "This is what could happen to a man over 50 with diabetes that wears the wrong shoes." | Wide walk toward the lens → dolly down legs to New Balance sneakers → X-ray toes with a pulsing red ring |
| 0:05–0:22 | Month 1: toes pressed; up a size → heels slip; "extra wide" still presses; back to old sneakers, loosened laces | Red flash; translucent shoes with toes crammed; heel lifting; tying laces on the bed; red rings on the toe tops |
| 0:24–0:36 | Month 2: red marks on the tops of the toes; "that's just how shoes fit"; another insole, "nothing changes" | Sock peel; red dots on the toes; close-up of a contented face; insole slid in |
| 0:37–0:58 | Month 3: irritated spot, "like sandpaper"; he doesn't feel it, "his toes might be too numb to feel the damage" | Toe macro with red ripples; walking; translucent shoe with a red spot |
| 0:59–1:15 | Month 4: blister → "could break open and get infected" → "could lose a toe, or even his entire foot" → see a doctor | Blister dome swells red; leg wrapped in blue bandage; face push-in; hologram doctor exam; dark toenail |
| 1:17–1:40 | Solution criteria: wide toe box, soft flexible upper, cushioning | Translucent blue shoe shells with relaxed orange toes; red glow gone; a "narrow front" contrast shot with a red big toe |
| 1:40–1:58 | Result: "first shoes he grabs every morning"; old sneakers "collecting dust" | He picks the orange pair by the bed; wide walk; old NB sneakers by the front door |
| 1:58–2:10 | Name + offer: "That's ComfoFeet Ultra Comfy… up to 60% off… 30-day money-back guarantee… sold out in hours… link doesn't work… too late" | Orange hologram product shots on a black floor, rotating pairs, a stack of shoes |
| 2:12–2:16 | End card | White, ComfoFeet logo, product photo, red SHOP NOW |

## When the product appears
- **The solution shoe is first shown at ~1:17** (57% of the running time, 59% of the words), described only by its features. It isn't named.
- **It's named at 1:58** (87% of the time, 90% of the words).
- **The real product photo appears only on the end card, 2:12** (97%).
- Before 1:17, every shoe on screen is the enemy (the blue/NB sneaker).

## Music
A low ambient/cinematic pad under the VO for the full length. It's neutral and clinical, with no lyrics and no build. See Sound design.
