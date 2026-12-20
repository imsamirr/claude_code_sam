# One concept file: `<output_dir>/LF<nn>_<angle>_<story>.md`

```markdown
# LF<nn>: "<Story title>" (<Angle>, <type: iteration | net-new>)

**Type:** iteration | net-new. One line on why this concept exists.
**Angle source:** the source ads with spend · ROAS · CPA (iterations), or the evidence (net-new: feedback counts, Reddit quotes with links, library long-runners with run days).
**What's kept from the winners:** the format, persona, every enemy and its failure mode (quoted), the mechanism lines, the features, the price inversion, the outcome lines.
**What's new:** narrator, setting, season, family situation, hook type, open-loop type.
**Format:** static image + long primary text (~N.Nk characters, measured)
**Headline:** the source winner's headline (or the hook line as headline for Orthora-style posts). Alternate: …
**CTA:** Learn More
**Landing page:** the source winner's page

## Images (4)
- **A (main):** one moment that matches the hook. **B / C / D:** other story moments (a failure, the mechanism prop, the payoff). See images/specs.json.

---

## PRIMARY TEXT

<Hook: 1–2 lines, specific scene, number or confession; the reader's "safe" behavior caused the disaster>
<2–5 lines that open the master loop and set up an object or line that pays off later>

Let me back up. <identity: name, age, job, years>

<life shrinking: 2–4 specific losses, each set up to be paid off later>
<failed fixes: every enemy with price and failure mode, in the winners' wording>
<rock bottom: time-stamped, witnessed by someone the narrator loves>
<messenger from the narrator's world; mechanism in dialogue; one household analogy; a free self-test>
<criteria list → product named at 50–65% (or held back to an EDIT); price inversion; skeptic beat>
<results: honest week one → each loss paid off by name → the opening image reversed>

---

<mirror line to the reader> <the enemy restated> <product and features, one line>
<live offer with its end date> <HSA/FSA etc.>
<confirmed guarantee wording>
<confirmed count>
<CTA line>

P.S. <self-test>
P.P.S. <second unit or gift, tied to the offer>
P.P.P.S. <share with someone>

---

## Offer swaps by date
**<Sale 2> (<dates>):** <replacement offer paragraph> (+ a seasonal P.S. if relevant)
**<Sale 3> (<dates>):** …

## Hook variants
**H2, <type>:** … **H3, <type, close to the top winner's hook>:** … **H4, <type>:** …

## Angle-fidelity check
| Winner element | Source ad | Where it appears |
|---|---|---|
| Format | … | … |
| Persona | … | … |
| Each enemy + failure mode | … | … |
| Mechanism | … | … |
| Features ↔ failures | … | … |
| Price inversion | … | … |
| Outcome lines | … | … |
| Offer, claims | brand.json | Close and swaps |
| Brand position | — | ~NN% |
```

**Checks before delivery:**
- no `[` placeholders
- the length and brand position were measured with `python ads/copy_length.py --brand-name "<brand>" --cell <cell>` (paste its line: chars, words, words per paragraph, short-paragraph %, words per sentence, grade, brand %, story and pitch chars) and nothing is flagged
- every fidelity row is filled
- the swaps follow the offer combination rules
