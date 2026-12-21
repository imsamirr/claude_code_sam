date: 2026-12-21
task: COM556 (v1, chat)
source: chat
quote: "You did not follow the reference video we attached. 1. The hook style is not similar to the reference. In terms of scene selection and the way the message is written 2. When you mention the competitor shoe brands, make sure thhat you are showing that brands specific shoe style 3. Study the type of scenes the reference video uses, the pattern of our winning ads scenes, and the background music as well 4. Remove the caption from the tiktok/youtube scenes you are using"
cause:
- Hook: I followed the brief's Visual line ("our shoe in frame 1", REF_breakdown.md "Three things this card changes") over the reference's opener, and swapped Kyro369v2's question + "RESULTS WERE EMBARRASSING" text beat for short labels. house_style.md "Hook text" copied only the box look; the COM572 "one hook exact" rule was only in feedback/.
- Rivals: house_style.md:89 already said "a named competitor type shows that shoe's recognisable design", but nothing checked it per shot; I filled the Nike Air Max lines with a silver Nike runner because the Drive folder had no clean Air Max clip.
- Music: house_style.md "Music" had no reference rule (the 12-01 ledger rule lived only in the ledger); gen/music.py was a mood prompt.
- Text: house_style.md:53 said to remove burned-in captions; I kept a "FLAT FOOT COLLAPSE" label on purpose and missed "New Park Shoes" and "NEW COOL MOM SHOES"; no OCR of the master.
fix (v2): H1 rebuilt as Kyro369v2's hook shot for shot (night street with suitcases, Sagrada Familia stairs, creator holding the shoe, question box then second beat) with StefanBrain's flat-feet wording; H2/H3 in the same scene pattern; Nike section with real Air Max footage (Air unit visible), Hoka Bondi/Clifton shots only, Skechers walkers only; every TikTok clip cleaned, master OCR'd; music measured from the reference and generated to its numbers.
rule: house_style.md "Hook gate for iterations" (Hook text section), "Rival model gate" (Story rules), "Text gate, no exceptions" (Captions), "Music gate" (Music); SKILL.md step 5 points to all four.
scope: all live-action iterations
