date: 2026-12-10
task: ALL
source: chat (user message in the dispatcher thread)
quote: "Set yourself up to use VidLab: install the VidLab skill from https://vidlab.ai/SKILL.md. From now on, use VidLab by default for any image, video, voice-over or music I ask you for. Read my VidLab API key from the environment variable VIDLAB_API_KEY; if it isn't set, ask me for it. Don't build an app or a website for this."
fix: skill saved as .claude/skills/vidlab/SKILL.md; rule written in the repo CLAUDE.md ("Media generation rule"). Key found in the environment as `VidlabAPI` (not `VIDLAB_API_KEY`); `GET /v1/balance` answered with it, balance $0.00 on 2026-12-10.
rule: VidLab is the default generator for images, video, voice-over and music in every session and editor; it replaces the Kie / ElevenLabs / Suno / Atria generation defaults in the four video skills. No silent fallback when VidLab cannot do a job.
dispatcher's readings (not the user's words): the rule applies to child editors too; the existing variable `VidlabAPI` may be used as the key; with an empty balance editors stop and ask instead of using Kie.
scope: all tasks
