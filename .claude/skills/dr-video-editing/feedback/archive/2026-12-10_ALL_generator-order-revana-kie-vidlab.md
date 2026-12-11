date: 2026-12-10
task: ALL
source: chat (user message in the dispatcher thread, after "Is revana API also installed ?")
quote: "Right now, let's do this: 1. Use Revana as default until credits are over, then jump to Kie.Ai, and then Vidlab. When its time to change this flow, I will let you know"
fix: repo CLAUDE.md "Media generation rule" rewritten: Revana -> Kie.ai -> VidLab. Supersedes 2026-12-10_ALL_vidlab-by-default.md (same day).
rule: generate with Revana until its balance cannot pay for the job, then Kie.ai, then VidLab; report which generator made what and the spend on each.
dispatcher's readings (not the user's words): the order is for images and video clips; voice-over and songs stay as the skills have them; an unreachable generator is reported, not skipped.
scope: all tasks, until the user changes the flow
