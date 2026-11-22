# Notes: ch050c-same-chapter-two-systems (walkthrough kit: one chapter, two pipeline versions)

Source: Youjo `stories/ff_sw-youjo_au_max_tanya/arcs/arc020-naboo/chapters/ch120-the-compass`.

**How this chapter works:** the excerpts below are quotes from the record. They go into the chapter as labeled boxes (`> **Stage 2: after the scene pass (2026-11-08)**`), not as new writing. Your dictation is everything in between: you talk over each stage, the cleanup slots it under the matching box. Don't read the excerpts aloud in full; say "stage two" and riff. Two excerpts, a stats strip at the top, then a short close.

**Optional extras (decide while dictating):** a "spot the human" opener (show the final paragraph first, readers guess which lines are yours, then the stages reveal it); a screenshot of your editor's git colors on one of your markup passes.

**The kit itself** (built 2026-11-22 by three research subagents, quotes spot-checked against the files) is below the prompts.
## Talking prompts (Claude's, for you to riff on; not chapter text)
**Open:** 70 snapshots, 20 yours. Run 1 (pl-1.6, 2026-11-11) ended at 9,304 words; the rebuild (pl-1.14, 2026-11-19) cut it to 7,499; it's 9,059 now. *Why rebuild a chapter you'd already marked up and synced? What did eight days of system changes fix?*

**What changed in the system** (the kit's five points, plain): a beat audit before any rewriting; every character has a want; your own lines get carried as KEEP by default; repetition and backstory rules (running jokes get escalate / hold / stop); length checks. *Pick the one that mattered most and say why.*

**Excerpt 1, the compass**
1. Run 1 (A): no compass at all.
2. Your direction (B): two paragraphs, "Where others merely felt, he *measured*."
3. Rebuild (C): the plan kept your two best lines word for word and cut the rest, including what made it a 3D compass. *The system protected your words without understanding them. How does that feel?*
4. Now (D): your markup put the reasoning back: "built it to be thorough." *This is why the human reads every pass.*

**Excerpt 2, Iego and the rude moon**
1. The "it's rude" gag got snappier in the rebuild (Max cuts Tanya off before she speaks), and the system capped it at twice. *Why cap a running joke?*
2. Your markup made it drier: "It's being quite rude."
3. Anakin's angel story shrank to one sentence, and about 300 words of household news moved to the next chapter. *Gained or lost?*

**Close:** *The system is versioned like software, and it'll keep changing. What do you want readers to take from that? Is anything "finished"?* Could set up the living process-changelog section.

---

# Kit: "The Compass" (ch120), one chapter through two pipelines

Unit: `stories/ff_sw-youjo_au_max_tanya/arcs/arc020-naboo/chapters/ch120-the-compass/`. All snapshot folders below are under its `history/`.

## At a glance

**The chapter in one line:** After Naboo, eight-year-old Tanya writes an after-action review of her own conduct that leaves out the real motive (Padmé), sleeps through a Force session on her father's knee while remembering the tank he pulled her out of, then follows his compass needle to Iego, where a healer named Fay touches her cursed cheek without asking and Max proposes on the spot.

**Snapshots** (70 in `history/INDEX.md`):

| Stretch | Snapshots | nugito's |
|---|---|---|
| Run 1, pipeline pl-1.6 (2026-11-11, `p1-bones` to `p6-continuity-fixes`) | 6 | 0 |
| Between runs (nugito's markup, compass sphere, spine wound, combat smile, pre-audit sync) | 9 | 3 |
| Run 2, pipeline pl-1.14 rebuild (2026-11-19, `p1-rebuild` to `conductor-p6-fixes`) | 6 | 0 |
| After the rebuild (music cues, saber school, Tanya beats, nugito's markup sessions to 2026-11-22) | 49 | 17 |
| **Total** | **70** | **20** |

**Word counts** (from the snapshots' meta.yaml):
- End of run 1 (`0427_claude_p6-continuity-fixes_pl-1.6`): 9,304
- After nugito's markup and targeted adds, the rebuild's input (`0154_nugito_sync-pre-beat-audit`): 10,021
- End of run 2 (`1904_claude_conductor-p6-fixes_pl-1.14`): 7,499. The new plan's target was 6,900–7,400.
- Current (`0106_claude_sync`, the same as `current/edits.md`): 9,059

**Lint** (the repo's own style checker; "tics" are flagged AI-sounding habits, "watchlist" a list of suspect phrases):
- pl-1.6: 1 tic and 1 watchlist hit at every pass, p1 to p6.
- pl-1.14: 1 tic at p1, then 0 from p2 on. Watchlist 1 (2 at p4, back to 1 at p5). The p3 check note reads "blocks>100 3->0; med-long 48->32; long 9->1", meaning paragraphs over 100 words went from 3 to 0 and long sentences from 9 to 1.
- Current: 0 tics, 2 watchlist hits, 5 soundtrack cues (0.6 per 1,000 words).

**What changed in the pipeline between pl-1.6 and pl-1.14, in five lines:**
1. **A planning audit now runs before any rewriting** (1.13, "pass 0.5, the beat audit"). Every beat in the plan has to earn its place. For this chapter the audit produced a beat-by-beat plan with lists of lines to KEEP and things to CUT, and it moved the household news into the next chapter.
2. **Every character now has a "want"** (1.13). The scene pass routes the scene through what the POV character is after, and people standing nearby do something instead of just reacting.
3. **nugito's own lines are protected** (a lesson from the ch01 rebuild, 2026-11-19). A script copied every sentence he had written into the plan as "KEEP by default". Since 1.9 they count as signals rather than sacred text, so they can be moved or merged, but they aren't cut to save space.
4. **Rules for repetition and backstory** (1.14). Running jokes get a call: escalate, hold or stop. Here Max's "it's rude" was set to HOLD, twice at most. A moment already shown in full in another chapter gets only a reference here. Character notes are "used, never restated."
5. **Smaller checks:** length is compared against the target. Soundtrack cues arrived in 1.10–1.11 and became a "running score" in 1.16, after this rebuild.

---

## Passage 1: The compass

Context: Tanya arrives for a meditation session in Max's cabin. In run 1 the compass was only implied. After reading it, nugito asked for a physical one: "Tanya explains Max's free-standing 3D compass (he measures what others feel)" (`1443_claude_compass-sphere`, meta.yaml).

### Stage A: pl-1.6 run, end (`2026-11-11/0427_claude_p6-continuity-fixes_pl-1.6`)

> The session was in Father's cabin, because it was the largest, and because the floor there had a mat on it that he'd had made for her years ago. It was blue, and it had been bigger than she was when she got it. She was very slightly annoyed that it still was.
>
> Contact time was negotiated, and had been for years. Some of it was meditation, which kept her genetics stable and helped her body fight the cold in her face. Some of it was other things, like being carried when she was too tired to walk, which she accepted as logistics. Father didn't touch her outside of it, not since she had been old enough to be asked. In her second life that would have been unthinkable courtesy. In this one it was simply how things were, and she had come to depend on it more than she would have said.
>
> He was already sitting when she came in. He sat cross-legged against the far bulkhead, in plain dark clothes, his buckler hung on its hook by the door. He had one hand flat on his knee, which meant he was still holding the needle.
>
> He'd been holding it for three days, making small jumps, dropping out to check the pull, and jumping again. There were no lanes where they were going.

### Stage B: nugito's direction, written in (`2026-11-11/1443_claude_compass-sphere`; unchanged through `2026-11-19/0154_nugito_sync-pre-beat-audit`)

Two paragraphs were inserted after "There were no lanes where they were going." nugito's markup pass (`1347_nugito_markup`) had already changed "logistics" to "logistical support."

> The needle itself stood on the deck beside him, because he would not have it anywhere else. Father had come up from under the Jedi Temple with nothing but a direction in the Force, a feeling that pointed at a person. Before they had left Naboo's system, he had built a way to measure it. It was a compass of his own make: a clear sphere the size of her head on a small free-standing base, with a slim needle floating at its center. The needle could swing any way at all, up and down as well as round. He had run the link through it, and now the needle pointed wherever his sense did.
>
> He didn't need it. Tanya knew that perfectly well. He could have flown the whole way on the feeling alone, as any Jedi would have. But it was one of the things she admired most about him, though she would not have said so to his face. He wanted to take the intangible and make it tangible. Where others merely felt, he *measured*. He had taken a link in the Force and run it through an instrument, so that he could check his own feeling against an external source his other instruments could read. If the two ever disagreed, he would want to know why. She found that more reassuring than anything a Jedi had ever said to her about trusting her feelings.

### Stage C: pl-1.14 rebuild, end (`2026-11-19/1904_claude_conductor-p6-fixes_pl-1.14`)

> The session was in Father's cabin, on the blue mat he'd had made for her years ago. It had been bigger than she was when she got it, and she was very slightly annoyed that it still was.
>
> Contact time was negotiated, and had been for years. Some of it was meditation, for her genetics and for the cold in her face. Some of it was other things, like being carried when she was too tired to walk, which she accepted as logistical support. Father didn't touch her outside of it.
>
> He sat cross-legged against the far bulkhead, one hand flat on his knee, which meant he was still holding the needle. He'd held it for three days of short jumps. The compass stood on the deck beside him, built before they left Naboo's system. It was a clear sphere the size of her head, its slim needle floating free at the center and pointing wherever his sense did.
>
> He didn't need it. Where others merely felt, he *measured*, and if the instrument and the feeling ever disagreed he would want to know why. She found that more reassuring than anything a Jedi had ever said to her about trusting her feelings.

### Stage D: current (`current/edits.md`, synced at `2026-11-22/0106_claude_sync`)

The first three paragraphs are unchanged from Stage C. The last one now reads:

> He didn't need it, but he had built it to be thorough. Where others merely felt, he *measured*, and if the instrument and the feeling ever disagreed he would want to know why. She found that more reassuring than anything the Jedi she had traveled with had ever said to her about trusting her feelings.

Both changes first show up in nugito's own markup snapshot, `2026-11-21/2222_nugito_light-markup-in-progress`.

### What to notice

- **nugito's idea survived; the extra words around it didn't.** The rebuild's plan (`gate.md`, beat 4) named the compass as a required item ("a clear sphere, a floating needle, the link run through it") and pinned his two best lines as KEEP: "Where others merely felt, he *measured*" and the "more reassuring than anything a Jedi" line. It also gave an explicit cut: "two long blocks on the sphere build and his method: one is enough." Both KEEP lines appear word for word in Stage C. The beat audit (new in 1.13) and the KEEP-lines rule caused this.
- **nugito's small wording change carried over too.** He changed "logistics" to "logistical support" in his first markup. The script listed that line under "NUGITO'S LINES", and the rebuild kept it.
- **What was lost:** "though she would not have said so to his face," "make the intangible tangible," the free-standing base, and "up and down as well as round." The last two are the details that made it a *3D* compass, which is what nugito asked for. "Floating free" stands in for them. The paragraph about the cabin also lost its second-life note on courtesy ("unthinkable courtesy"). The plan said "one sentence of what it's for." It looks like the "used, never restated" rule (1.14) at work, but that's an inference.
- **The Jedi Temple clause was cut on purpose.** The plan says "ch080 owns the sitting": the 1.14 rule of showing a moment fully in one chapter and only referring to it elsewhere.
- **nugito's later edits gave back some reasoning.** "But he had built it to be thorough" restores the *why* behind the compass that the cut removed. "The Jedi she had traveled with" makes the jab specific to people she actually knows. Neither edit was a pipeline pass; both are nugito's.

---

## Passage 2: Iego and the rude moon

Context: day four, a cloud of moons, and something on one of them tries to lure the pilot.

### Stage A: pl-1.6 run, with nugito's sphere direction (`2026-11-11/1809_claude_sync-compass-sphere`; identical in `2026-11-19/0154_nugito_sync-pre-beat-audit`)

> They dropped out of hyperspace again, and this time there were moons. There were dozens, then hundreds as the sensors caught up, strung across the dim glow of the nebula like beads on threads, all circling one dull planet. The scanner gave up and showed a cloud.
>
> Tanya looked at it, and something tugged at her memory. "Iego," she said.
>
> Father opened his eyes. "Hm?"
>
> "The planet of a thousand moons. It's not on any star chart. I didn't think it was real." She frowned at the viewport. "The Skywalker boy told the Queen about it, on Tatooine, when he thought she was a handmaiden. He asked if she was an angel. He said angels lived on the moons of Iego, and they were the most beautiful creatures in the universe." She paused. "She told me on the ship. She thought it was very funny. I thought it was a spacer's tale."
>
> "It is a spacer's tale," said Father. "That doesn't make it untrue." He tilted his head. "Something on one of those moons is trying to get my attention. Rather insistently."
>
> Tanya reached for it. She could feel it at once: something out among the moons, bright, pulling gently at anyone who looked. It pulled at the pilot most of all. It was very beautiful, and it wanted them to turn toward it.
>
> "Don't," Tanya warned.
>
> "I wasn't going to." Father sounded mildly offended. "It's rude. And it's not what we came for." He put the ship's nose down toward the planet, away from the moons. The pull out there faded behind them like a voice in another room. The needle didn't fade. In its sphere on the console, it had swung round and was pointing straight down.

In the pl-1.6 pass-6 version (`0427_...`), the last sentence was simply "The needle was pointing straight down." The sphere was added on nugito's direction.

### Stage B: pl-1.14 rebuild, end (`2026-11-19/1904_claude_conductor-p6-fixes_pl-1.14`)

> So it was the two of them now, everyone else sent on home ahead of them, with the beasts and the droids, and the full complement in hibernation in the back. Father never left much to chance, or to the Force. She approved.
>
> They dropped out again, and this time there were moons. There were dozens, then hundreds as the sensors caught up, strung across the dim glow of the nebula like beads on threads around one dull planet.
>
> "Iego," Tanya informed him. "The planet of a thousand moons. The Skywalker boy once asked the Queen if she was an angel from its moons. She told me on the ship. I thought it was a spacer's tale."
>
> "It is a spacer's tale," Father observed. "That doesn't make it untrue."
>
> Something out among the moons was pulling at the pilot, bright and very beautiful, wanting them to turn toward it.
>
> "I'm not going to," Father said, before she could speak. "It's rude." He put the nose down toward the planet, and in its sphere the needle swung round and pointed straight down.

### Stage C: current (`current/edits.md`)

A music cue now opens the section: `*[The needle: "Svefn-g-englar," Sigur Rós]*`, added in `2026-11-20/0450_claude_running-score`. The two changed lines read:

> "I'm not going to," Father said, before she could speak. "It's being quite rude."

and, earlier in the section:

> She was still working toward certification on his military-grade ships, which were built for long training and Force-assisted reflexes, or a pilot droid's decision speed.

Both first appear in nugito's markup snapshot `2026-11-22/0039_nugito_light-markup-in-progress`. In the very next snapshot, `0039_claude_needle-lean`, the arrival line a few paragraphs later changed from "the needle stopped pointing and simply arrived" to "The needle left the center of its sphere and pressed against the glass on the valley side, as if it wanted out." I can't tell from the record whether nugito asked for it.

### What to notice

- **The joke got faster.** In run 1 Tanya says "Don't" and Max, "mildly offended," says he wasn't going to. In the rebuild Max cuts her off before she speaks: "I'm not going to... It's rude." This was planned, not luck. The plan said to cut "the moon-siren pull... to two lines" and set the running "rude" bit to HOLD (twice at most). Those are the beat audit (1.13) and the escalate/hold/stop rule for running bits (1.14). nugito then made Max's line drier still with "It's being quite rude."
- **The backstory went from a speech to one sentence.** Anakin's angel line (from the film) took 60-plus words in run 1, including Tatooine, the handmaiden and "the most beautiful creatures in the universe." It's one sentence now, per the plan's "Iego/angels explanation to three sentences." The loss is Padmé finding it "very funny," a small warm detail about her. It was still in the rebuild's first pass (`1842_claude_p1-rebuild_pl-1.14`) but gone by the end of the run. I didn't trace which pass removed it.
- **The household news left the chapter.** Run 1 spent about 300 words just before this passage on news from home (Shmi finding faults in Tanya's droid list; Qui-Gon "learning to sit down slowly"). The rebuild has a bracket note: "Status update... moved to open ch13: arc 1 decision #8." Only one line of transition was kept ("it was the two of them now..."). The audit decided that, and the notes say decision #8 came from the arc-1 round that nugito answered.
- **nugito's compass carried through the whole run.** The sphere he asked for on 2026-11-11 is in the rebuild's version of the moon beat ("in its sphere the needle swung round"). The latest edit uses it physically, with the needle pressing against the glass. The rebuild cut the lovely "faded behind them like a voice in another room."
