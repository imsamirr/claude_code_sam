# DISNEY4 remake (v1)

Asked for in chat (no Notion card): "Can you remake this exact video (SAME b-roll scenes), but add the doctor AI avatar on the hook in the corner and use our winning ads editing style."
Source: `2026s_Favorite_Shoes_For_Disney_Trips_4_SOURCE.mp4` (Drive folder 1AwVt-kfz6Sj2BSa1MoplW_3I4XZuwX32) = our ad OCTWK4_VID4_JACK_GeneralOverweightParkDay_Hook2. Study: `reference/REF_breakdown.md`.

## How it is built
- **Voice:** the source's own voice track, kept (`edit/timeline.py`). Two stale phrases are cut out of the recording (StefanBrain's fix, chat_8a687eabb02b4889ae022e0709e4ee61): the offer line now says "It's 60% off, and you can use your HSA or FSA." Nothing was re-recorded.
- **Picture:** the source's shots in the source's order (`edit/edl.py`). Each shot comes from the caption-free original in the Drive library where one exists (`edit/libindex.py` -> `thumbs.py` -> `match_lib.py` -> `align.py`: in-point and framing matched to the source frame by frame), otherwise from the source frames with the old caption box pushed out of frame (1.34x punch-in from the top) or painted over.
- **Doctor:** the source's podiatrist as an AI avatar made from one clean still of her (`gen/keys.json`, cut out onto flat green with rembg), lip-synced to this voice track with Kie kling/ai-avatar-pro, one job at a time (`gen/make_doc.py`). Hook: cut-out bottom-left over the b-roll for 0-7.7 s. Body: full screen where the source has her full screen, and keyed in under the shoe animation where the source has her small.
- **Edit style (COM451 study):** hard cuts, white outlined captions that move off the subject, headline box + lower third in the hook, a red X on the rival pile, a tick and an arrow on our shoe, light flash into the reveal, zoom blur into the arch feature and the guarantee, sticker pop on the offer, offer card over the last scenes.
- **Words on screen:** headline = the source's own label; lower third, sticker, ribbon and end card from StefanBrain.

## Commands
    python edit/timeline.py            # voice track with the two cuts, word times
    python gen/make_doc.py             # avatar clips
    python edit/build.py plan          # shot table + captions
    python edit/build.py sheet 0 135 1.5 qa   # contact sheets
    python edit/build.py render && python edit/deliver.py

## Delivered (v1, 2026-12-07)
Drive folder https://drive.google.com/drive/folders/1AwVt-kfz6Sj2BSa1MoplW_3I4XZuwX32 : `DISNEY4_remake_v1_final.mp4` (1080x1920, 135.5 s, -15 LUFS), `DISNEY4_remake_v1.srt`, `DISNEY4_remake_v1_asset_sources.csv` (every shot: original or source).
- 30 shots (57 s) from Drive originals, 17 shots (42 s) from the source file, 21 s avatar full screen, 10 s animation + avatar, 2.5 s packshot.
- StefanBrain flagged the "Hokas, Brooks, or On Clouds are more foam than support" line (naming rivals); kept as spoken because the request is the same script and house_style.md names rivals. Its replacement: "Most cushioned sneakers are more foam than support."
- StefanBrain's alternative headline: "PODIATRIST: / PARK FOOT PAIN / IS NOT NORMAL". Its lower third was "Dr. Sarah Evans, DPM / Podiatric Footwear Specialist"; used surname only with the credential line of COM451/COM494.
- Cost: Kie 1,026 credits.

## Notion (2026-12-07)
Tracked as **COM505**: brief https://app.notion.com/p/42f23caff44481df8ffaf43e6a56e2a3 , board card (In Review) https://app.notion.com/p/42f23caff44481c193aecc9fd0d7e35a . The Drive files keep the working name DISNEY4.
