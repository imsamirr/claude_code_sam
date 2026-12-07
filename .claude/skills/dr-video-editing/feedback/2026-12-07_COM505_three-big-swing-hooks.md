date: 2026-12-07
task: COM505 (DISNEY4 remake, v1 delivered with the source's own hook)
source: chat
quote: "For this one, can you also give me 3 different hooks based on what has worked well for us in the past in our ad account? You can combine multiple personas if needed. I want to take a big swing in the hooks here. Keep everything the same, only modify the hook."
fix: three hook versions (H1-H3). StefanBrain wrote each opening line and headline from the account's 45 %+ hooks (it got the hook-rate table as facts); only the opening sentence (0-7.7 s) changes, the body, its voice recording and its shots are shared. New lines are read by the ElevenLabs voice that measured closest to the source narrator, and the corner avatar is lip-synced again for each.
rule: A remake of a finished ad still gets three hooks when the user asks for a swing: change the opening sentence only, hand off into the unchanged next line, and send StefanBrain our own hook-rate table rather than asking for "hooks". When the body keeps its original recording, pick the hook voice by speaker-embedding similarity plus pitch (edit/voice_match.py in disney4) and say in the delivery that the hook is a different voice.
scope: remakes / hook tests on finished ads
