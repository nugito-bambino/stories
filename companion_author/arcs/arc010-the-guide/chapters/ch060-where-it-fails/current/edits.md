# Chapter 6: Where It Fails

> **Delta:** Scaffolded chapter. Delta wrote the questions and pulled the material from the repo's own records (the lint, the style guide, the lessons log, the pipeline's test log). Nugito saw exactly this and answered out loud.

## The tells

> **Delta asked:** The lint is a list of habits that make prose read as machine-written. Which of these bugs you most, and why does it bug *you*?
>
> **Material** (counted from `lint-voice.py`, 22 November 2026): 14 tics, 33 watchlist phrases, 3 repeated frames, plus 4 dictation leftovers for companion chapters. A sample, with the style guide's reasons:
> - **"Not X. Not Y. Z."**: knocking down options nobody raised.
> - **"It wasn't X. It was Y."**: what makes it read as machine-written is that both halves are abstract labels.
> - **"That was the thing."**: it announces an insight instead of having one.
> - **"The way X always did"**: a stock habitual ending, an affectation.
> - **Stock body language**: "hadn't known was clenched," "wasn't quite a laugh," "something moved behind his eyes."
> - **Machine vocabulary and default names**: delve, tapestry, testament to, palpable; Elara, Kael, Lyra, Seraphina.
>
> The lint's own disclaimer: "A clean report doesn't make prose good; a dirty one reliably predicts heavy markup."

<!-- answer -->

> **Delta asked:** Some of these come in floods. Why do you think a model leans on the same handful of moves?
>
> **Material** (from the pipeline's test log): one chapter's habitual "the way" went from 9 to 2 in a pass; another's tics went 9 to 0. A Pokémon scene had "something" 18 to 38 times per scene, "small" 21 times, and "Behind her" / "Beside her" openers 14 times each. One rebuild's lost words were mostly softeners: "very" 17 times, "quite" 4.

<!-- answer -->

## What your markup does

> **Delta asked:** Here's one of your passes. What were you doing?
>
> **Before** (DotF ch01, 2 November): "He didn't give Smaug the actual number, which was somewhere in the low nineties. A number would only have given Smaug something to haggle with, and the number wasn't really the point. The shape was."
>
> **After, your markup:** "...which was somewhere in the low nineties. Most of them weren't true 'cities' by the System's standards, but they housed a *lot* of people. He'd estimate across the underground caverns, there were hundreds of millions of inhabitants across the races..." and later, "the number wasn't really the point. The shape of it was."

<!-- answer -->

> **Delta asked:** And this one. Delta wrote a whole paragraph of Force reactions; you deleted it and let one line carry the beat. Why was the one line enough?
>
> **Before** (Youjo ch030, 10 November, cut): "At *god*, the Force round them both went still for an instant, and this time neither face moved. Lord Tirall's presence closed like a fist and opened again. The princess's went flat and hard, a soldier's stillness on a line she had held before."
>
> **The line that stayed:** "right at the word 'god', father and daughter both scrunched their faces into a look of disgust." Your note on the snapshot: disgust, not fear.

<!-- answer -->

> **Delta asked:** The lessons log keeps finding the same failure in different clothes: a line that *sounds* like it means something and doesn't. Why does that one keep coming back?
>
> **Material** (from `lessons/`):
> - ATLA ch01 (7 November): "The generated line *sounds* deep but doesn't resolve." You finished the thought: "That didn't mean anything" became "...That didn't mean it wouldn't."
> - Same file: "A flat closer is a dodge; name the implication."
> - Fate ch01 (17 November): "It came out like an accusation. It was one." You pushed past the quip: "...he belatedly realized. Perhaps not his wisest tone with so powerful a 'Servant' as the *Buddha of Victorious Fighting* must be."
> - Fate ch01 again: "The POV's expertise has to be *correct*, not flavored."

<!-- answer -->

## What it can't do

> **Delta asked:** These are the failures the records say keep happening even with rules against them. Which surprised you, and which did you see coming?
>
> **Material** (from `pipeline/test-log.md` and the lessons log):
> 1. A rule marked load-bearing in the plan "still drifts in generation."
> 2. A non-human POV (Digit) "took five rounds to land." Your three-line sample fixed what four briefs couldn't.
> 3. Your dictated lines drift, "even in bones mode." One rebuild cut six of your markup lines for word budget; the continuity pass caught it.
> 4. Passes 1 to 5 all missed a left/right error (which arm, which hand).
> 5. A famous canon speech was invented instead of looked up. "That cost a full rework."
> 6. Content limits: two first passes stopped on safety grounds.

<!-- answer -->

> **Delta asked:** Each fix became a version of the pipeline. Is patching rules the answer, or does it just move the failure somewhere else?
>
> **Material** (`pipeline/README.md`): 1.1 added the phrase watchlist (7 Nov). 1.9 made your additions "signals, not sacred" (18 Nov), after a pilot got only 11 frame beats under the old rule. 1.17 trims spoken "and"s (20 Nov). 1.19 broadened the "the way X always was" check (21 Nov). It's at 1.20 now.

<!-- answer -->

## Where the lint is wrong

> **Delta asked** (this one cuts against the system): the lint isn't always right, and neither are you. Where do you overrule it, and where has it caught you?
>
> **Material:**
> - "Went still" is a flagged tic, but the lint's own notes defend "Smaug went still to think. Julia went still to move." as a chosen contrast, and you kept it.
> - The test log: "Short-paragraph lint is miscalibrated for comedy." The Fate lessons: deliberate repetition as wordplay "is voice, not a tic."
> - Em-dashes: you like them; the guide bans them in Delta's writing only.
> - The other direction: an ATLA review flags one of *your* lines, "before the tears could fall," as stock. Still unanswered.
> - And one synced scene (the Dornish lady, "synced as-is, no polish") still has "something moved behind his eyes" and five "Not X. Not Y." hits today.

<!-- answer -->

## Delta's edit log
Scaffold: Delta, 8 questions, built 2026-11-22 from `lint-voice.py`, `style-guide.md`, `llm-phrase-watchlist.md`, `lessons/`, `pipeline/test-log.md` and `pipeline/README.md` (quotes spot-checked against the files). Answers: Nugito, not yet recorded.
