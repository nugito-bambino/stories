# Chapter 3: Sanding It Down

So what am I doing? 

I just told you: I don't go straight from the voice draft to what I tend to call the 'polish step'.

Polishing takes something raw and rough, then smooths it over into something grammatically correct and tighter. Really, though, it's more like sanding by that point. Any woodworkers out there know what I mean. You start at the lower grit, 100, then 200, then 300. You have to go up and up, ratcheting it up. Until you're wondering where the fuck the past two days just went and why this classical tobacco pipe you cut by hand has its stem broken. It's like that.

So what happens? You take this content: either the kind of poor first draft from generation, or the better voice draft, which really increases your odds again (results can be pretty good). Then you toss it at about eight steps.

They change. I add and remove steps. I keep renaming and renumbering them. I'm not going to upload all of my instructional content, or exactly which LLM I'm using at any given time. But I will give you the general scope.

First is a gatekeeping check, to make sure the characters and everyone else are in line, and that things have been created for them.

Characters get their own pages, as separate notes, with links between them so the context can be loaded intelligently. For anyone who's up on the AI community, that's a retrieval step, which is pretty native to an agentic code editor already. Technically it's closer to graph retrieval (GraphRAG!), because it steps along the map based on where those links are. That's why I use a Zettelkasten style on context notes rather than just broad retrieval from a general note structure. Total aside. Don't worry about it.

The point is, there's a step that gatekeeps and stops everything unless the right info is in place. There's a way to shut it off, but the standard is that it's on.

That's step one. Then comes what I call making a world (closer to a planet, really). Things get filtered before anything is created.

First you get the sun, and the sun is all those zettels I was just talking about. There's a long list of all the characters, and it checks which ones are actually present in this one. Setting details, magic details, story details, overall details, and so on. Basically, anything that has ever happened in the story gets a proper, integrated note somewhere in a folder, and that folder gets checked to load the most relevant context for the scene.

Then the chapter comes through, either by extracting story beats from what I said (what it sounds like I actually wanted) or from what was just offhand.

Then it creates the world. It takes the story beats and starts sketching them into general lines that expand out, as dry as possible. I really keep them super dry. I just want the actual facts of what's happening, no decision-making.

Then it starts going into the character details, the small things, whatever. These steps get progressively more precise. You're going from the sun, to the shape of the world, to the geography of the part of the world you're actually in. Then to the setting: the terrain, the weather, all of that, the animals interacting. Then down to what the drama is at that level. It polishes all the way through until you have a scene generated to proper spec.

That's one continuous step at the main level (when I say go: under the hood it's up to like eight steps or something? I think I mentioned it earlier. You get the point.), which sounds really nice, and is really nice. But note that it runs on average for maybe roughly 20 minutes. I don't think I've kept a log of every run, but the minimums are around eight minutes and the maximums have been around 28.

> **Delta:** Two checks on this stretch. The metaphor, per the pipeline's own documentation: building a planet. The sun is the context (zettels, canon, his decisions), then accretion (which beats exist at all), core (the bare facts), mantle (scene life), crust (structure), surface (texture and voice), ecology (the final polish plus his markup), survey (continuity) and atlas (the extras: images, music).
>
> The runtime, checked against the records: across 63 pipeline runs in the repo's history, the stretch from the first pass finishing to the continuity pass finishing took 8 to 65 minutes, median 16. That leaves out the setup checks and the first pass itself, so "roughly 20 minutes" holds up. The 65 was probably a run with a break in the middle; the snapshots can't say.

So you can imagine the sheer process going into that. And don't get me started on the whole data center energy debate. I have long thoughts. They start and end with solar, thank you. We won't dive into it here; that'll be another companion chapter (edited later: it's in the apocrypha folder!).

Anyway, the point is it runs for a real long time, uses a lot of tokens (like a *lot* of tokens. By quantity, I wouldn't be surprised if those ~5k words take a novel's length of processing), and then you get an output. It's a big step, and it creates the first polishable version of the chapter.

## Then the reading starts

And then, oh God, the reading starts.

The number of times you have to read a chapter before it's close to finished is kind of *crazy*. The early reads are back and forth. Is this segment right? Is that segment right? This line just doesn't make sense.

The number of things an LLM will say that are textbook LLM is *staggering*. My list of lint checks, and the exact writing rules I've had to tell it to look out for or use in very specific ways, has gone crazy. It's super annoying, each telltale sign, and it takes a reader out of the story they're in. I know, because I've read a lot of them, and it drives me up a wall.

~~Hello, em-dash, my old friend. I've come to murder you again.~~

Okay, so there you go. That's the core.

What you might call the first task: you take some kind of input, run it through the pipeline, get an output, and send it down the line.

The earlier steps are like cutting and shaping. Now the sanding metaphor really applies, because you're rubbing it down segment by segment. The AI is your power sander instead of your hand sander, which saves a lot of time. That's why I can write a fair bit.

But you still need to read it, reread it, and read the changes. That's another reason I use a code editor: I can see the *exact* changes it made, on which line. So I'm pointing at lines and saying "this whole section is trash." Instead of sitting there trying to figure out why it's trash, I have it list the reasons it could be trash, then figure out which one was actually bugging me so much and making it trash.

It gets fixed, and we go back and forth until it settles. Once it settles, whatever the lesson was gets logged, so hopefully it happens less often.

Those things still come up again a little while later and halfway through. You've got to catch them repeatedly. They get buried in these long context files, so you have to be vigilant, but it's doable.

## Is that what gets posted?

Now you might be thinking, "So this is what you post?"

My God, I *wish* that was what got posted. Oh, how I wish. But no, that's not what I'm actually posting.

That's mostly what I'd call step one, and it doesn't move the chapter onto the "done" checklist. For a snippet to become a story, it needs at least one arc that clears its checklist. And an arc needs *more* than any of its chapters do on their own.

So what's needed next? The review step.

The review is a separate subagent that looks for a different set of things, and looks for them in the context of the surrounding chapters that have already been written. This usually happens after an arc has been written out, or when I'm struggling with a chapter and need to push and process something to figure out what's going on.

It searches everything, because the retrievals go deeper and run even longer than before. It starts comparing the global segments and continuity, not just at the chapter level but across chapters, with the reading content.

Then it gives me decision points. That's the decisions file, where I go in and figure out, "Hey, what exactly do I want to do with this?" These are the ones close to the line. It gives some options. Sometimes they're pretty fast, and sometimes I have to stop and add more detail. That detail gets pushed to the zettels, the zettels use it to update things in the future, and then you do it again.

It's a lot. It's a *lot*.

When all that's done, you make sure the arc level gets the same level of review, so that after all the chapters were reviewed, nothing got broken. Then you give it the stamp of approval.

That means you also run the picture inserts, from the prompts you're all seeing in the other companions, and the song selections, which I've listened to myself while reading that chapter. More than once, most likely.

All of that bundles up. Once one arc is complete, the whole story gets picked up and moved into the stories folder, and it's eligible for posting.

I have over a million words, but less than a fifth of them have met my mark for the stories folder. If you want an estimate of how much drag there is in the system, it comes very much around the end of the revision phase.

> **Delta:** Checked against the records (the repo's word counter, 2026-11-22). The million holds: about 1.01 million words of working drafts. "Less than a fifth" depends on the mark. About 532,000 of those words sit in the stories folder, so closer to half. Under the full done checklist, the number of finished arcs is currently zero.

But yeah, that's the high-level overview of how it works. I might be missing a couple of small things. There are Python scripts running checks. There are audit passes that check the counts, to see whether a chapter or an arc needs to be broken up. That stuff is a little more bog standard, pretty easy.

## Why I'm comfortable with this

So what exactly is going on in all this?

I think it's what makes me confident enough to actually post, and to take the level of credit I'm taking, so long as I'm transparent about exactly what's going on.

It's a multi-step process. There's a lot of initial ideating, and a lot of early work building something that can handle all of that and produce an output. Then the work gets faster. It speeds up as you push toward more and more precise chapter outputs.

But you *do* do it. You get faster, and your zettels grow inside a domain. That's also what makes fanfiction a bit easier overall: you don't need to create all the side characters or detailed analyses of them, because they already exist inside someone else's work.

It makes a really good testing ground. That, and the fact that I just like fanfiction, is why I'm writing in this space so heavily before trying original fiction.

That's the way it works. Feel free to dislike the content. But please, *please* don't say I'm deceiving anyone. That's my goal: to be as transparent as is reasonable for someone who's trying to do this for a living.

So thank you. Thank you for reading, and have a nice day.

## Delta's edit log
Cleaned from dictation (2026-11-22, second half of "Companion 2 - intake and process.m4a", split from chapter 2). Delta added the section headings and the italics for spoken stress, trimmed spoken "and"s and repeats, split three long sentences, and fixed Whisper mishearings (e.g. "a weak he's Apple style" → a Zettelkasten style, "the sun is all of those settles" → the zettels, "arch" → arc, "cell agent" → subagent). Delta notes: 2 (three checks), against the repo's own records and the pipeline's documentation. Nugito's passes: 2, with his additions (the pipe stem, the token count, the em-dash serenade). Raw transcript: chapter 2's `history/2026-11-22/0756_voice_voice-raw/transcript.md`.

- **Nugito's read-through (December 2026):** his wording changes stay ("instructional content," GraphRAG, "Zettelkasten style on context notes," "More than once, most likely."), with a capital fixed.
- **Nugito's reading-copy pass (17 December):** made while reading the whole guide on one page; his wording changes stay (the pointer to the energy piece, "exact" writing rules, "easier"), with typos fixed ("apocrypha," "picture inserts") and one sentence repaired ("is why I'm writing in this space so heavily").
