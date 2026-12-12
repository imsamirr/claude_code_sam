date: 2026-12-12
task: ALL
source: chat (user, in the dispatcher thread, right after switching this thread to claude-opus-5-5)
quote: "We will transition all video editing to Opus moving forward."
fix: board_workflow.md create_session line and usage_budget.md now set model "claude-opus-5-5" for editors and study sessions; replaces "Fable 5.2 (medium)" of 2026-12-08.
dispatcher's readings (not the user's words): effort stays "medium" (the last level the user set); editors already running on Fable keep their model; new editors and any restarted ones use Opus.
scope: all video editing sessions
