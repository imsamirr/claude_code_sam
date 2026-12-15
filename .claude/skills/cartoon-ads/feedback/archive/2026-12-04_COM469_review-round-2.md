date: 2026-12-04 (notes written 2026-12-03)
task: COM469 v2 (H1, H2, H3), 14 review platform notes
source: review platform
quotes and the rule each becomes:
1. H1 0:06 / H2 0:05 / H3 0:04 "Remove the white background from my text. Let's keep the editing style consistent across the whole video"
   → One caption style from the first frame to the last. No boxed hook caption, even when the reference boxes its hook. (Overrides "copy the reference's hook box".)
2. H1 1:01 "These should be Hoka Bondi shoe designs. Make it clear with the logo as well." · 1:05 "Same hoka shoes should be flat and look worn out here." · 2:03 "should show Hoka shoes sole completely go flat instead" · H2 0:04 "Put close-up of the actual cartoon design of Hoka Bondi and Brooks Adrenaline"
   → When the voiceover names a competitor shoe, the cartoon shows that exact model's recognisable design WITH its logo (this replaces "cartoon competitor shoes without logos" in animation_kie.md). The same shoe returns in every beat about it (new, then worn flat), and the "foam goes flat" picture is that shoe's sole going flat, not an abstract cutaway.
3. H1 1:11 "Why is the custom orthotic floating here." · 3:52 "why is there a 3rd shoe that just appears here"
   → Objects that float, appear or multiply are glitches too. The 3 fps scan checks props and shoes, not only people.
4. H1 1:28 "Can you lower the text a bit here so we can see the cartoon a bit better. The text is covering her face"
   → The caption may move for a shot when it would cover a face or the subject. Never over a face.
5. H1 1:51 "The cartoon here should look discouraged here since she has the wrong shoes, not excited and happy"
   → A character's expression matches the line being spoken at that moment (problem lines: discouraged, pained; relief only after the product).
6. H1 2:18 "put the Ortho Stretch shoe higher here and focus on the premium arch support insole rather than the shoe. Maybe the focus should be an animation of the insole itself"
   → The arch-insole line is an animation of the insole itself, large in frame.
7. H1 2:23 "Should put the shoe higher here. Its a bit hard to see and Meta will definitely cut the bottom of this. Everything needs to be visible within 4:5 ratio on a 9:16 video."
   → 4:5 safe area: on 1080x1920 everything that matters (subject, product, caption, end card) sits between y = 285 and y = 1635. Check it on every shot before delivery (edit/safe45.py draws the guide).
8. H1 2:30 "Instead of pressing finger on the toe box, wiggle the toes here to show that theres enough room"
   → Toe-box room is shown by the toes moving freely inside the shoe, not by a finger press.
9. H3 0:04 "For the hook, can you put a scene of the Eiffel travel and the woman traveling, but struggling to walk"
   → A "trip to <place>" hook opens on that place's landmark with the persona struggling there.
scope: all (1, 3, 4, 5, 7), cartoon ads (2, 6, 8), travel hooks (9)

where each rule now lives in the cartoon-ads skill:
- one caption style for the whole video, caption never on a face, 4:5 safe area → SKILL.md gate 7; checks.md rows 9 and 15
- named rival = that model with its logo, the same shoe in every beat about it → already gate 4 and check 8 (COM469 v2 predated the skill)
- floating or appearing props → already check 3
- expression matches the line → SKILL.md gate 2
- insole line = animation of the insole itself; toe room = toes moving, no finger → SKILL.md gate 2 (feature line)
- landmark hook → SKILL.md gate 2
