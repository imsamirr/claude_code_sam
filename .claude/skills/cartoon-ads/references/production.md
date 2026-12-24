# Tools and delivery (mechanics only; no creative rules live here)

## Generation (Kie.ai, key in env `KIE_AI`)
- `python ads/video/scripts/kie.py balance | jobs <jobs.json> <outdir> [--only ids] [--force]`. Jobs: `{"id", "kind": "image", "prompt", "refs": [files or urls], "res": "1K"|"2K"}` and `{"id", "kind": "video", "first": "@<image id>", "prompt", "model", "duration", "resolution"}`. The log in `<outdir>/_kie_log.json` records credits per job.
- Images: Nano Banana 2 (keyframes), Nano Banana Pro (character and product sheets). Use 2K for sheets and for any keyframe with a product close-up.
- Video: Veo 3.1 Lite (`veo3_lite`, 8 s) holds a cartoon face and outfit best of the models tested (2026-11-30: Wan 2.6 Flash and Grok drift toward a realistic face within a second; Seedance 2 Mini loses the face and the shoe). `wan/2-6-flash` failed or stalled on every job on 2026-12-02. Choose the model that keeps the shot on-model; cost is not a reason to pick a weaker one.
- When Veo keeps refusing a shot ("Audio generation failed" on close face shots survived three rewordings on COM485) or deforms a product close-up, use Kling 3.0 pro (5 s, about 101 credits): it passed first time there and held the shoe.
- Veo (Lite and Fast) also refuses a character facing the camera as if speaking ("Audio generation failed" five times on three clips, COM471 v3): go to Kling 3.0 pro. A bare-foot close-up was refused as "minors"; reframing with the adult's face in shot passed.
- A keyframe whose only references are square product photos comes back letterboxed with blurred bands: reference the 9:16 prop sheet instead.
- `kie.py` crashes if a keyframe references another non-master keyframe (`@K_x`) that is not made yet: order the jobs or run `--only` for x first. The log keeps the latest take per id only, so re-roll spend is not in the project total: report spend from the balance before and after as well.
- Kling 3.0 pro also fixed every COM507 clip where Veo changed a clock, a door, a shoe or a person between frames; write in the motion prompt what must NOT change. Re-roll single clips with `--only <id> --force`. Splitting the clip scan between two fresh checkers (half the clips each, 18-frame sheets against a per-clip brief: line, what must show, motion) found 16 bad and 23 partial clips before the first render on COM507.
- `kie.py` keeps the old clip when a keyframe is re-rolled under an unchanged motion prompt: pass `--force` for that clip id.
- Keyframe prompts: do not ask for "action in the upper two-thirds, floor continues to the bottom"; it makes waist-up shots look pasted behind a counter. Frame the shot the row needs and place the caption afterwards.
- Veo draws bare toes through a closed shoe if the motion prompt mentions toes: describe the shoe's toe box, not toes, when the shoe is on. Veo refuses shots it reads as featuring minors: keep children in the background and word them plainly.
- Veo refusals ("Audio generation failed", "third-party content", "Internal Error") cost nothing: retry with a shorter, calmer prompt ending "no speech, no voices".
- Reference images uploaded to Kie's file host expire within about a day: when you resume a project after a break, clear `_uploads` in `_kie_log.json` or every keyframe with refs fails.
- Veo refuses frames with a white-gloved cartoon hand ("third-party content"): keep gloved hands out of keyframes.
- `drive_deliver.py` skips a file whose size matches the one already in Drive: a re-timed SRT of the same length needs a forced re-upload (delete it in the folder first or change the script's check).
- Two runs of kie.py on one folder at once are safe (the log merges), but check that a prompt edit landed before paying for a re-roll.
- Song: Suno through Kie (`edit/song.py` in com480 or com478 is a working example); voiceover: ElevenLabs `eleven_v3`, speed about 1.0, no tempo filter.

- Kling 3.0 pro (Kie and Revana) often cuts to a closer framing near 2.8 s of a 5 s clip even with multi_shots false (8 of 13 clips on COM508). Scan for it; use the two halves as two angles of one line, never across the jump, and never use the tighter half as an extra angle on a shot that is already a close-up of a shoe (COM508 round 1: "This scene looks really zoomed in").
- An "only women" (or any cast-wide) line in the keyframe style text makes the image model add background figures of that kind to every shot, indoors too: add "nobody else in the picture" to every private or close shot (COM467: 8 keyframes and 2 clips re-rolled for strangers on a porch, in a living room and behind a first-person shoe shot).
- eleven_v3 ignores the `speed` setting (COM467: 0.88 and 1.0 gave the same length). Count spoken words per hook before recording ("68-year-old" is four) and re-pace the picked take with `atempo`, never below 0.85; a hook that still reads over 175 wpm goes back to StefanBrain for a shorter line (`com467/edit/pick_vo.py`).
- After editing a prompt, read the saved prompt back and confirm the edit is in it before starting a paid re-roll (COM467: one batch of six went out on the old prompts, 56 credits).
- Full-body walking shots are framed with the feet at or above 70 % of the frame height (or the picture is shifted up in the edit), so a two-line caption clears the shoes (COM467 retro).
- Skin tones: write "fair, lightly tanned" or "deep brown", never "olive" (rendered green on COM508).
- Revana (first in the generator order) is one balance shared by every editor: check get_balance right before each batch and send the hooks first.

## Edit
- `ads/video/projects/com480/edit/checks480v2.py` measures checks 1, 2, 6 and 13 of `checks.md` on a master; copy it into the project. Run the 3 fps glitch scan and the product sheet on the FINAL render, after the last reframing pass.
- A render that dies mid-way still leaves a playable, short master: assert the master's length against the timeline before delivering (com471 `edit/checks471.py`).
- Never move a master inside the repo outside the ignored `out/` path (a commit with media is rejected by GitHub).
- Start a project by copying the newest finished cartoon project's `edit/` tools (ads/video/projects/com480/edit: `engine4.py` with dissolve 0, `text376.py` captions, `scenes480.py` scene and prompt list, `edl480.py` shot list anchored to lyric or voiceover words, `checks480.py`). Copy the tools, not that ad's scene choices: its v1 was rejected for stills and continuity.
- Masters are 1080x1920; a 4-minute master is about 350 to 450 MB. Check free disk before rendering and commit before long renders.

## Review, Drive, board
- Review platform: https://claude.ai/artifact/SDqfxCRYqNgyitms2iK6ss. `python ads/video/scripts/review_copy.py <master> <AD-ID>` makes the small copy; upload with the Artifact tool (`asset: true`), one file per call; write the `ads/<AD-ID>` row with ArtifactData: `{code, title, version, video_url, notion_url, status: "in_review", added, review_folder}`. Storyboards and previews are rows too (`<CODE>-H1-v<N>-storyboard`, `-preview1`). Mark the previous version `superseded`. The platform plays a compressed preview; say so in the Notion comment.
- The platform's asset store holds 1 GB. When an upload is refused as full, do not delete anyone's assets: put the masters in Drive, set the Frame Link to the Drive folder, and name the block in your summary; the dispatcher clears superseded copies with the user's OK.
- The user's timestamped notes are in the `notes` collection (`status: "open"`); reply on each (`reply`, `status: "fixed"`).
- Drive: `python ads/video/scripts/drive_deliver.py "<CODE> - <concept> (in review)" <masters> <srt files>`; run it twice and confirm every file says "skip". On approval the dispatcher renames the folder.
- Board: To Do → In Progress when you start → In Review with the Frame Link `…#<AD-ID>` and a summary comment. Approved hooks are frozen.
- Several editors push to branch `claude/sleepy-goodall-a21k60`: touch your project folder and this skill only, `git pull --rebase` before each push.
- If a permission check refuses a step, do not work around it: finish the rest and name the step in your summary.
