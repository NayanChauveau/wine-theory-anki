# Brief — quality review of a chapter

File to give an agent so it runs **the same pass** as Bordeaux
(`cards/c13-bordeaux.yaml`) on another chapter, for example Burgundy:

```
Read import/STUDY_CARD_QUALITY.md and apply it to cards/c15-burgundy.yaml.
Update import/quality-review.yaml. Do not commit until I ask.
make check at the end.
```

This is **not** a fact-check. A factually correct answer can still
fail. Do not touch `import/progress.yaml`.

Source of truth for **this** pass. The rest (`CONTENT_GUIDELINES.md`,
`AGENTS.md`, `import/AGENT_PLAYBOOK.md`) points here. Card-by-card tracking
is in [quality-review.yaml](quality-review.yaml).

## Five bars

| Bar | Question | Typical failure |
| --- | --- | --- |
| **ISOLATION** | Does the card stand on its own? | « cette variation », « ce mélange » (“this variation”, “this blend”), “those sites” |
| **CREDIBILITY** | Would a WSET 3 candidate really hesitate? | Carmenère vs Merlot; Alps; Chablis in Bordeaux |
| **LENGTH** | Does a glance at the length give the answer away? | 20-word key, three 4-word foils |
| **WHY** | Does the explanation add something? | Why = only the key copied again, card after card |
| **SENSE** | Does the French mean anything? | Calque, a word nobody uses about wine |

Rewrite **`en:` and `fr:` together**. Same number of choices, **same index**
for the right answer. Do not rename the `id`s.

## 1. Isolation

Each card is drawn at random in Anki. No “this / that / those / these”
(« cette / ce / ces ») pointing back to the previous card.

- Bad: *Comment les châteaux ambitieux atténuent-ils cette variation de millésime ?* (How do ambitious châteaux soften this vintage variation?)
- Good: *Comment les châteaux ambitieux réduisent-ils l’écart de qualité d’un millésime bordelais à l’autre ?* (How do ambitious châteaux narrow the quality gap from one Bordeaux vintage to the next?)
- Bad: *Pourquoi ce mélange de cépages fonctionne-t-il vraiment ?* (Why does this grape mix really work?)
- Good: *Pourquoi un assemblage Merlot–Cabernet fonctionne-t-il vraiment à Bordeaux ?* (Why does a Merlot–Cabernet blend really work in Bordeaux?)

Name the subject in the question (grape, AOC, bank, vintage).

**The key must not be in the stem.** An exception, an “apart from…”
(« hormis… »), or an adjective that previews the right choice
(« exceptions denses », « plus légers », « seulement… » — “dense exceptions”,
“lighter”, “only…”) gives the answer before the choices.

- Bad: *Hormis quelques exceptions denses (Haut-Brion), comment les
  rouges de Pessac se comparent-ils d’habitude au Haut-Médoc ?* (Apart from
  a few dense exceptions (Haut-Brion), how do Pessac reds usually compare
  with the Haut-Médoc?)
- Good: *Comment les rouges de Pessac-Léognan se comparent-ils d’habitude
  aux rouges du Haut-Médoc ?* (How do Pessac-Léognan reds usually compare
  with Haut-Médoc reds?) → the Haut-Brion / La Mission exception goes in
  the Why only

### Good stem (to copy)

A question tests **one** distinction, within **one** class. Not an AOC
treated as a list, not two facts glued together.

- Bad: *Outre l’AOC Saint-Émilion Grand Cru, quelle liste supplémentaire
  classe les domaines de tête ?* (Besides the Saint-Émilion Grand Cru AOC,
  which additional list ranks the top estates?) (the AOC is not a list)
- Good: *Outre la liste de 1855, quelles autres listes officielles classent
  les châteaux de tête à Bordeaux ?* (Besides the 1855 list, which other
  official lists rank the top Bordeaux châteaux?) → Saint-Émilion and Graves
  (foils = other **lists**: Pomerol/Fronsac, Crus Bourgeois,
  Crus Artisans — not “the whole Right Bank”)

## 2. Credibility of the foils

Wrong answers must be **pickable**: same class, same frame.

- Grape vs grape, AOC vs AOC, step vs step, climate vs climate.
- Inside the question’s frame. Bordeaux climate → cool maritime /
  continental / Mediterranean — not tropical monsoon or polar winter.
- The most planted or most examined foils must be there when that is
  the topic (Merlot **and** Cabernet Sauvignon **and** Cabernet Franc
  for “which black grape covers the most hectares” — not
  Carmenère / Petit Verdot in place of Cabernet Sauvignon).
- Fails if three foils are jokes: Alps, permafrost, seawater
  irrigation, apple as a legal grape, Chablis / Champagne / Tokaj
  as the chapter’s address, Cognac, “pour it all down the drain”.
- Fails if the candidate does not need to know the fact to eliminate.
- **Foil too obvious within the question’s frame.** The question asks
  *when rain spoils the harvest*: “during a dry heatwave”,
  “once the wine is already in barrel”, “in midwinter, vines dormant”
  can be thrown out without knowing the fact. Every foil must be a
  **moment / place / grape where this hazard could really cause
  trouble**. A half-truth (only at flowering / only at harvest) is
  better than a contradiction of the stem.
- Stem *which fungus* → four fungi / rots, not raisining (passerillage)
  or “grey rot, which always ruins”. The doubt must be about noble vs
  grey vs sour rot vs powdery mildew.
- Stem *why vintages vary* → four weather hazards
  (rain, spring frost, heatwave, hail), not “the soils are identical”
  or “the AOC bans blending”. Those sentences are not even reasons
  for year-to-year change.
- Fails if the foil would shut the region down: “winter frost kills the
  vines most years” can be thrown out without the fact — otherwise the
  châteaux would have closed already.
- Stem *under which names generic rosé* → other real pink / regional
  AOCs (Côtes, Supérieur, Crémant), not “Médoc Grand Cru”
  or “Supérieur red only”.
- A yes/no where everyone knows the no (regional Bordeaux ≠ 30-year
  cellaring) with three far-fetched “Yes” answers fails. Recast: **what
  ageing / what style**, four pickable details.

## 3. Length of the choices

The right answer must not stand out because it is longer
or the only detailed sentence.

- Shorten the key, put the detail in the Why.
- Or lengthen the foils **of the same class** — not empty padding.
- Merlot vs Cabernet Sauvignon: OK (names). A 20-word key next to
  three stubs: not OK.

## 4. Why (explanation)

Do not **systematically** paste the right answer again. Naming it is
**not** forbidden.

- Fails: Why = the key copied again (often in bold), card after card.
- OK: saying **Pinot Noir** in the Why of a Pinot card. The word is not
  taboo. Better: mechanism + the name, not the name alone.
- Either an **extra** fact: mechanism, named example, exception.
- Or a **short** Why if there is nothing to add.
- Never “option B” / « la réponse B » (“answer B”).
- Do not graft on the fact of a **neighbouring card**. A rot card
  (wet September) is not explained by hail.

## 5. French sense

Read the stem, choices and Why **as French**, not as a translation.

- If a native speaker says « ça ne veut rien dire » (“that means
  nothing”), recast. A word-for-word calque that “matches” the English
  still fails.
- No *tutoiement* (informal “tu”). Wine register: *cépages*, *élevage*,
  *assemblage*, *pourriture noble* — not *variétés de raisins* unless
  that is the point.
- The Why answers the **French** question, not some other stem.

### Words and calques not to repeat

Found in the Bordeaux pass; search for them in the **whole** chapter.

| Avoid | Say instead |
| --- | --- |
| *assaisonner* / *assaisonnement* (of a grape) | *cépage d’appoint*, *entrer en appoint* |
| *seasoning* (EN, same idea) | supporting grape / stay in the background |
| *un taux de graves* | *beaucoup de graves*, *les graves*, *sol graveleux* |
| *sols de graves* | *les graves*, *un sol de graves*, *terroir de graves* |
| lowercase *graves* vs *Graves* | stones / soil vs the AOC |
| *quotidien* for an “everyday” wine | *de tous les jours*, *courant* |
| *millésime lent* | *millésime tardif* |
| *s’il verse à la vendange* | *s’il pleut fort à la vendange* |
| *mélange de cépages* (the wine) | *assemblage* |
| *Il l’allonge* (subject lost) | recast the whole sentence |
| *le calendrier est le principe, pas une promesse de calme* | say what happened (2022 late, lawsuit) |
| *le tour a glissé* (of a schedule) | *a pris du retard*, *a été en retard* |
| *bâti pour une cave* (of a wine) | *quelle garde*, *fait pour être bu jeune* |
| *on ne réduira pas chaque blanc à l’herbe* | a concrete exception (Pessac, Sémillon, oak) |

Do not invent AOCs or bend a name to fit the English.

## How to work

1. One `cards/cNN-….yaml` file only. Batches of ≤ 40 cards if a critic runs.
2. Read **all** the cards of the chapter, not a sample.
3. Fix EN and FR together. Index of the right answer unchanged.
4. Update [quality-review.yaml](quality-review.yaml) (not
   `progress.yaml`): `credibility` / `sense` / `length` / `why` /
   `isolation` where useful, `status: agent-fixed` or `agent-pass`,
   `human: pending`.
5. `make check`.
6. Do not commit `.apkg` files. Do not commit until the human
   asks.

## Critic rubric (paste)

```
You are a quality critic (read-only). Do not edit. Do not commit.
This is NOT a fact-check. Reread fr: and the aligned en: choices.

1. ISOLATION — does the card stand alone? (no this / that / ce)
2. CREDIBILITY — pickable foils, same class, same frame.
   Fail jokes / impossible foils even if the fact is right.
3. LENGTH — the key is not visibly the longest.
4. WHY — no systematic copying. Naming the key is OK.
   An extra fact, or a short Why. Never “option B”.
5. SENSE — does the French mean anything? Calques, words
   nobody uses about wine: see import/STUDY_CARD_QUALITY.md.

EXACT reply:
ACCEPT_ALL=yes|no
REVISE: id — ISOLATION|CREDIBILITY|LENGTH|WHY|SENSE — one line
```
