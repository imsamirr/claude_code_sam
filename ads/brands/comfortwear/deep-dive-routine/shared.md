# WearOrtho weekly deep dive: shared rules (every helper reads this)

You are one helper in the weekly WearOrtho creative deep dive. A coordinator session runs the week, and each
helper does one job in a fresh context. Then it writes its output files and replies to the coordinator
with **at most 6 short lines**: what it wrote, plus any problems. Never paste file contents into the reply.

## Paths
- `W` = the work folder the coordinator gives you (`<scratchpad>/dd/work`). Read inputs from it and
  write outputs to it.
- `D` = `<scratchpad>/dd`: the fetched skill files (`references/creative-strategy-playbook.md`,
  `references/report-data-schema.md`).
- Report JSON parts follow `D/references/report-data-schema.md`: block types, pills, `**bold**`,
  full URLs. A part file is `{"sections": [...], "flags": [...]}`.

## Account and scope
- Atria MCP (load with ToolSearch). Ad account "WearOrtho": Atria id a829d015648d481fb70eb471556cdb77,
  Meta act_471512623576169, CAD. Never use "WearOrtho V2" (it has no spend). Windows are UTC days, and
  presets end yesterday.
- **Last 7 days only.** The prior 7 days are only for new launches and week-over-week. No
  14/30/90-day or lifetime pulls, no Triple Whale (`tw_*`) pulls, and no reading the Bet Board.
- Be economical:
  - don't Read the same file twice
  - view contact sheets once
  - don't dump long API responses; ask only for the fields you need

## Naming
Refer to every ad by its **concept name**: the part after "|" in the Atria ad name, e.g. COM320_HO1,
OCTWK4_VID4_JACK_GeneralOverweightParkDay_Hook2, Kyro369v2 hook2, COM374_HO2. Never use ad-set/position
codes (JW1, NH3, HF7, MZ1, KW1…). Every reference ad gets its full link,
`https://app.tryatria.com/ad/<ad_id>`; a bare id is not enough.

## Creative strategy (2026-12-06 / 12-08: apply to every judgement)
Read `D/references/creative-strategy-playbook.md` (Denis Kim, Johnny Kam, Idan Frenkel, mapped to
ComfortWear). Skip its Triple Whale and long-window steps. The principles:
- **Creative is the targeting (Andromeda).** Same argument + same format = one ad. Judge an ad by the
  pocket of users it opens.
- **Two diversity axes:**
  - market: angles, mechanisms, ICPs, stages
  - executional: structures, styles, faces, languages

  Always say which one is thin.
- **Awareness ladder.** The more aware the stage, the easier the win, but the lower the spend ceiling.
  - Harvest with ranking, teardown, timeline and product-aware ads, then climb one rung per bet.
  - Unaware and drama openings must hand off inside the ad: to the cause (Foam Collapse), then the
    alternatives, then us.
  - New angles enter product- or mechanism-aware.
- **New-customer efficiency beats ROAS alone.** 90-day baseline (prospecting, to 2026-12-03; fixed,
  label it "90-day baseline", never present it as this week's numbers):
  - account NC CPA CA$81
  - cheap:
    - COM284_HO1 $54
    - COM225_Kyro390 Spanish nurse ranking $64
    - Kyro390v1_H5 nurse page $64
    - Aging/balance/mobility angle $72 (YTD $63), on only 4% of spend: underfunded
    - Plus-size women $74
    - ranking/scorecard $72 (vs comparison test $81)
  - expensive:
    - COM408_HO1 $121
    - AUGWK1 TeacherTested $95
    - AI skit/drama $107
- **Baseline spend shares** (90 days to 2026-12-03):
  - angles: Travel & walking days 51%, Work shifts 36%
  - formats: B-roll + VO 39%, AI avatar 34%, UGC 16%, AI skit/drama 2%
  - structures: comparison test 37%, ranking/scorecard 17%
  - ICPs: Travelers 33%, Nurses 25%, Plus-size women 16%, Seniors 60+ 7%
- **Every loser is a wrong bet** (good hook and hold, no conversions) **or weak execution** (weak hook or
  hold).
- **Iteration levers.** Use exactly one lever and change one variable:
  - A retell: format, narrator, story or audience
  - B recut: opening, hook (first ~25%), lead with the peak-hold section (cite p25/p50), or a new editor
  - C swap: face, location, voice, or EN↔ES
- **Horizontal scaling ("Battleship").** Move one transfer at a time across:
  - execution
  - ICP ("500 plus-sized women" → "500 nurses" → "500 women over 65")
  - mechanism (foam collapse / arch / toe box / stretch knit / no-tie laces)
  - market (Disney → Christmas markets → cruise)

  Favour the cheap cells.
- **Opportunity map.** Work from DTC-wide structures (skits, AI/Pixar song ads, timelines, "we lied"
  reverse psychology, yappers, ranking, oracle-character drama), to the category, to at most 5
  focus-competitor formats. Name the ones we haven't unlocked.
- **Timeline / goal-gradient script.**
  - Hook: "A [persona] who [pain] tried ComfortWear for 30 days. Here's what happened."
  - Day 1: payoff + an objection
  - the mechanism line
  - Day 7: a belief flip + a failed alternative
  - Day 15: benefits
  - Day 30: the transformation + a belief reversal
  - the offer

  Brief it as 3 hooks × 1 body (standard / friend recommends / stakes). Close every escape route.
- The only acceptable weekly outcomes: winners or acquired intelligence.

## Hero mechanism and learnings
Soft foam collapses under body weight by afternoon, so heel and arch take every step. Our arch support
holds its shape, and the rocker sole takes the pounding.

Helpers writing ideas or concepts also read
`git show origin/claude/wonderful-lamport-6gir04:ads/creative_playbook/CREATIVE_LEARNINGS.md`
(after `git fetch origin claude/wonderful-lamport-6gir04`) and apply it:
- each idea names its angle, how it traces to the hero mechanism, its core emotion and one dominant
  pain point
- iterations keep the winner's core emotion and change the spokesperson, situation and location
- note format fatigue

## Claims (2026-11-24: "as aggressive as possible")
- Lead with "podiatrist-recommended" / "doctor-recommended" and the 30-day money-back guarantee wherever
  they lift the ad. Doctor/podiatrist experts on camera may recommend the shoe outright.
- No medical or cure claims, and no "orthopedic approved". One offer per ad.
- Animated or third-person stories are dramatisations, never presented as real reviews.

## Copy rule (2026-11-18): all new copy comes from StefanBrain
Any new hook line, caption or primary text comes from StefanBrain:
- Load the `stefanbrain` MCP tools with ToolSearch "stefanbrain".
- Call `ask_stefanbrain` with project "proj_59a994cdb82b45a4b43afb8ba51c357a" and session
  "wearortho-deepdive-<date>".
- Send one angle per request. Give the reference, what it does, our parent winner, the persona, the
  objection, the awareness stage, the beats for timeline concepts, and the claims rule.
- Ask for situational, specific, open-loop hooks with no AI tropes, plus 1 alternate. Send generic ones
  back with "make them weirder, 10X less generic".
- Poll `get_job_result` (family mcp_ask).
- Paste lines verbatim, marked "copy: StefanBrain".
- If it's unreachable, write "needs StefanBrain" and add a flag.

Personas and objections:
- `git fetch origin claude/clever-albattani-90x4ya`
- `git show origin/claude/clever-albattani-90x4ya:ads/brands/comfortwear/research/avatar_personas.md`
- `git show origin/claude/clever-albattani-90x4ya:ads/brands/comfortwear/research/voc_synthesis.md`

## Privacy, credits, safety
- The customer feedback sheet has names, emails and order numbers. Use aggregates and anonymised phrases
  only, anywhere.
- Never create, pause or edit ads. Spend Atria credits only where your role file allows it. Count the
  credits you spend and put the count in your reply.
- Focus competitors: only the 11 brands in `research.md` (plus their publisher pages).
