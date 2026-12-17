# COM555 "We asked 500 nurses with bunions" (iteration of COM284_HO1), v1

Card: https://app.notion.com/p/43923caff44481d88eb5f2b27f83f29b · Brief: https://app.notion.com/p/43723caff44480c7a49be9a867eb6966 · Reference: our COM284_HO1 (Atria analytics ad 120250163666800335), study in `reference/REF_breakdown.md`.

- **Format:** live action, dr-video-editing skill, the reference's layout: survey call-out hook with a 3-line headline, the podiatrist cut out bottom-left over real nurse b-roll with a name lower third, the podiatrist full frame holding each rival as she names it, literal b-roll, reveal by a typed title + the podiatrist holding our shoe, offer sticker, end card (the parent had none). 3 hooks, one body, about 3:11.
- **Copy:** StefanBrain wrote every word (`edit/sb/COM555_script.md`, project "Comfortorthowear Launch", chat chat_b4e680969b1544ec9b29dd0f7045f789, 1 turn). Persona: the 12-hour shift nurse with bunions (avatar_personas.md personas 1 + 9).
- **Presenter:** Dr. Sara Adams, DPM, the brand's AI podiatrist character (named by the brief and by the user's comment "ADD AI Doctor (Dr. Sarah Adams) in the corner and in the ad"; spelled "Sara" as the brief and COM514 have it). No new generation: her COM514 clips (Revana OmniHuman, no shoe, for the corner; Kie Kling avatar clips holding the Skechers, Hoka, New Balance and our shoe) re-mouthed to our VO with Kie `volcengine/video-to-video-lip-sync` (lite), one job at a time (`gen/mk_lip.py`, `gen/lip_seq.sh`). Corner cut-out by rembg u2net_human_seg with the exam-chair back removed (`gen/pip.py`). Brooks has no clip of her holding it, so she is the corner cut-out over the Brooks box.
- **Voice:** ElevenLabs eleven_v3 "Jessica", the voice of Dr. Sara Adams on COM514 (picked there by measurement), speed 1.0. Hooks 159-178 wpm, body ~150 wpm. Whisper check: every word read as written.
- **Footage:** owned Drive library (`edit/pull1.txt`, 60 clips: walking nurses in a hospital corridor, nurse pain b-roll, the four rivals, our shoe features, the bunion animations), TikTok creator clips for the hospital hallway shots (`edit/sourcing_tt.json`: @scrubsgonewild, @itscori, @kleyrdlee; licences needed before launch).
- **Edit:** `edit/build.py` (COM514/527 builder + corner presenter, the reference's white outlined caps at 86 px, 16:9 fit insert, typed title, drawn end card, automatic split of shots over 2.5 s with a 1.22x punch-in on the same take) + `edit/edl555.py`. Median shot 1.8 s.
- **Skechers:** logo blurred on the presenter's Skechers (template tracking) and on the library "180 degrees" clip (hand-read boxes, `build/logo_tracks_sk180.json`); Hoka, Brooks and New Balance logos stay sharp.
- **Music:** Suno via Kie, light acoustic bed (the reference never drops under -35 dB), two takes crossfaded, -20 dB.

## Rebuild
`python edit/libindex.py` -> `python edit/pull.py edit/pull1.txt` -> TikTok clips from `edit/sourcing_tt.json` (scripts/tt_pull.sh) -> presenter sources: Revana ids in `../com514/gen/doc/batch.json` (get_video_link) and Kie URLs in `../com514/gen/doc2/tasks.json` into `gen/docsrc/` -> lip-sync clips from the URLs in `gen/doc/_log.json` -> `python gen/pip.py dH1 dH2 dH3 d4` -> `python edit/logos.py` -> `python edit/build.py render H1|H2|H3` -> `python edit/finish.py H1 H2 H3`.

## Delivered (v1, 2026-12-17)
Drive "(in review)": https://drive.google.com/drive/folders/15Xjy88FKjY5HdtLgdNMH5pPjA4tNUZz- (H1 3:11, H2 3:14, H3 3:15, 1080x1920, -15.1 LUFS, SRTs, licence sheet). Review rows COM555-H1/H2/H3-v1 (in_review) carry Drive links: the review artifact's 1 GB asset store is full (upload refused; nothing deleted). Card -> In Review, Frame Link set, comment posted.

## Presenter spans (blocker)
Kie volcengine lip-sync answered "server busy" to 6+14 retry rounds, then the shared Kie balance fell to 28.72 (402 "Credits insufficient"); Revana $0.05, VidLab $0. Lip-synced: dH1 (H1 corner), dH2 (H2 corner), d2 (Skechers). Fallback in v1 (`edl555.py` DOCS/HAVE, switches back automatically when a clip exists): d3 Hoka, d5 New Balance, d6 reveal = closed-mouth freeze of her COM514 clip holding the shoe (real logo) with a slow push-in; dH3 (H3 corner) and d4 (Brooks corner) left out. To finish: re-run `gen/lip_seq.sh` (IDS d3 d4 d5 d6 dH3; quote 40+32+16+24+16 = 128 Kie credits at 8/s), `python gen/pip.py dH3 d4`, re-render, re-deliver as v2.

## Offer audit
VO P10-P12, sticker, end card: Holiday Sale 60% off sitewide + free shipping, 30-day money-back guarantee, HSA/FSA eligible (live site 2026-12-17). No end date (Dec 31 dropped), no 45 days, no Black Friday, no shipping speed. Doctor name: Dr. Sara Adams only (named in the brief and the user's comment; brand AI character).

## Spend
Kie 100 credits (lip-sync dH1 32, d2 32, dH2 24; Suno music 12); failed lip-sync jobs not charged. Revana $0, VidLab $0. ElevenLabs ~3,300 characters (6 takes). StefanBrain 1 turn. Atria 2 credits (MCP call fees).

## v2 (2026-12-17, after the Kie top-up; dispatcher raised the cap to 1,000)
Volcengine lip-sync still answered "server busy" (not charged), so the five missing spans (d3 Hoka, d4 Brooks corner, d5 New Balance, d6 reveal, dH3 H3 corner) were made with Kie kling/ai-avatar-pro (`gen/make_avatar.py`, keyframes `gen/doc2/<key>_1080.jpg` = closed-mouth frames of her COM514 clips with the real logos, K0 for the no-shoe corners): 376.4 credits (d3 114.7, d4 82.5, d6 72.3, dH3 59.6, d5 47.3), quote 376. Jump scan clean on all five (max diff 3.2-6.5). Corner cut-outs dH3, d4 by `gen/pip.py`. All three hooks re-rendered (-15.1 LUFS); Drive masters, SRTs and the licence sheet replaced in place with `edit/drive_replace.py` (same file ids and links). Review rows COM555-H*-v2 in_review (Drive links, the asset store is still full), v1 rows superseded. Card stays In Review, Frame Link -> #COM555-H1-v2, comment posted.
Spend total: Kie ~476 credits (volcengine 88, Kling 376.4, music 12).
