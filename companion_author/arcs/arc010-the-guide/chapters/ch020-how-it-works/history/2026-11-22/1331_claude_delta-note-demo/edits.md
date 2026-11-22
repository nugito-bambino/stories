# Chapter 2: How It Works

Welcome to chapter two, dear readers.

Now, I know what you might be asking. I've told you all *what* I use, but I haven't really explained *how* I use it. So how are you supposed to make a value judgment? Is this as honest as I'm saying it is? Is it harder than it sounds? Is it easy? Do you just toss something together that anyone could do really quickly?

First off, I'd say anyone can do what I did. Absolutely. Anyone can do almost anything, given enough time to train. And in the new age of AI, there's a whole category of things you can get better and faster at.

But there are a lot of decision points in exactly how it works, and my last several months have been absolutely chock full of figuring out the precise mechanisms. You should know, dear reader, that I have to laugh at myself over how much time I wasted doing silly, useless or inefficient things until I found a process that worked for me.

So what exactly is going on?

There are two main ways I start a chapter. The first is the classic one you're dreading: generation. I tell it what the chapter is and what's in it. The second is voice drafting, and I'll get to that in a moment.

## Option one: generation

Generation, to me, is basically a long-form document, or a very long chat message. I type multiple paragraphs into a terminal line to state exactly what's supposed to happen.

Which, by the way, is a huge pain in the ass. In a terminal, if you hit enter, it immediately sends the message. I'm not enough of a computer guy to ever change that, so every time I write a paragraph I almost forget. Half the time I do forget. Huge pain, and it cramps my fingers a little extra fast.

Whatever. I write out a really long brief, then spin up a new session, and the result is a dice roll. Most of the time it doesn't work too well.

When I started, it was dog shit. Really bad. I almost stopped this project entirely, before I got to the second method, the one that really kicked me off. Almost nothing happened until voice drafting.

I do get better results now, because of the way the files are structured. I have a lot of prior content that explains precisely how I want something written and what to look out for. That automatically lifts even the trashier attempts into something legible, even when it's not loaded with content yet, especially if I didn't give it enough.

If I did give it enough, there's another coin flip. If the characters are already there and I'm reusing things I've done before, I don't need a deep dive on each character: their motivations, their wants, the problems in their lives. That assumes I've already done all that, and I'm only piecing together characters I have. If I haven't, the odds are really good it'll be a terrible chapter.

Even then, it still comes out kind of wonky most of the time. It's gotten better over time. But planning and stringing together a chapter from proper beats, with tension and release building up to a satisfying conclusion, is something LLMs struggle with as a whole. There's a nuance to it that's difficult to describe in words, and that's often exactly where LLMs fall down at holding a coherent argument.

There are theories about this, and papers. I think of it like asking an LLM to do art appreciation. It can kind of do it, but it's not that good. It's hard for it to form a complex or novel idea, and there's so much garbage out there that it gets caught up in. They're better at writing and judging a novel, since novels are made of words in the first place, but they're not amazing at it.

So you get this hit-or-miss effect. Sometimes I read a chapter and think, "Dang, this came out well." Very often I get one that's less good.

Given all that, what's a writer to do? Let me explain option two: voice drafting.

## How I got into writing

Let me start with my story of how I got into writing.

I've been a reader since I was a young child. I was the kid at the lunch table reading. I was a bigger kid, too, so it was kind of an unjust position. I played some sports at a very low level, but my love was reading. I was reading every day through middle school, and it was utterly fantastic.

Redwall, anyone?

But I've always been more of a math kid. Through high school and college I focused on my math work, and occasionally took a really interesting class on books. Rhetoric, especially. Some of my absolute favorites were on persuasion: ethos, pathos, logos, all of it. Toulmin. I have long thoughts about this that aren't important here.

The point is, I've always been a numbers guy who really likes words: hearing them and reading them. I like stories. I grew up going to a weekly Boy Scouts equivalent, where we did little parable stories at the end of every week, and those were some of my favorite parts of the week.

I love stories, but I have very little experience writing. I've never taken an English class I didn't have to, and in the ones I did take, I wasn't considered particularly excellent.

I am, however, a bit of a talker. I talk a little fast; I've been told that more than once. I talk too loudly; I've been told that more often than not, by any given person.

I also know some weird facts about talking. One is that the average speaking speed is around 150 words per minute. The average typing speed is closer to 50, a third of that. A good typist gets faster: people whose day job lives on a computer tend to top out around 70 to 80 words per minute.

Speakers can get faster too. You can talk much faster than 150 words per minute. Fast talkers like me might be going at 200 to 250, because we're rude like that. (You should really slow down and breathe more.) And people who do debate can go crazy fast. I forget the upper limits, but I know it gets close to the thousand mark, and some of the world champions might even breach it.

> **Delta:** Fact check. The commonly cited records top out around 600–650 words per minute, and competitive debate "spreading" runs roughly 300–500. Nobody's near a thousand. The average typist is usually put closer to 40 wpm than 50, which helps his point.

What this tells you is that if you're trying to make a lot of words quickly, and you don't like sitting in front of a page typing slowly, like me, it's actually easy to just talk your chapter out loud.

"Ooh, shocking, Nagito. Is that the crazy insight? Really blowing everyone's minds. You mean speech-to-text, idiot?"

Right.

## Option two: voice drafting

So here's the thing. I've tried speech-to-text, all the way back in college, to take notes, write papers, do other things. It was terrible back then. I kept trying it every so often over the years, and every time I went back it was still really bad.

Even today, with Whisper, the one I'm using to transcribe all of this into a log file, it's still not the best. That's because I use a local Whisper. I don't want to send everyone my data all the time. I send all my data to a few people and no data to anyone else, as much as I can get away with. That's how I deal with how integrated we all are in society today. (So, Google, please don't toss it into the wind. Love you, Big G.)

So what was the trick for me? What actually changed, given that I'm obviously voice drafting now?

The trick was combining the two. Speech-to-text gives you this long, rambling whatever. But throw that speech-to-text at an LLM, and it becomes really, really good at making it a chapter. Way, way better.

It's still not a fully polished chapter. There are lots of "and"s, things carried over from speaking, missing grammar and punctuation. All sorts of things just get passed through. But all of a sudden you have a page in front of you that's amateur level, like the stuff you see all the time on free novel sites.

It's really fun to see. You look at it and think, "Oh my gosh, now I can read it and edit it myself. That's mine." That's really cool. And that was the insight.

Voice drafting, for me, is going on a walk, speaking into a thing, and flicking it from my phone over to my computer. Then I toss in the command that says, "Okay, yeah, I know what you want already." It runs a Python program, extracts the transcription, cleans it up and produces the chapter. It's what I'm doing literally right now. I'm folding laundry at the moment. Really nice.

Do you need to do anything else? Is that where you stop?

No, it's not. Oh my God, I wish so hard that was where you stop. I'm going to be honest with you: it's just not where you stop. At least, it's not where I stopped.

Maybe I should have. Maybe that would have made more sense: keep it at a hobby level, take little walks, transcribe and flick it over.

The issue I ran into was gaps. Chapters done this way run long, and they aren't tight. They kind of slide from topic to topic as your mind works. All of a sudden you have new scenes, new snippets, whatever. You don't really have an arc.

And I absolutely despise reading a thing that isn't finished, or doesn't at least end on a note where it can pause indefinitely. That's different: somebody might come back to it, they might not. But if you stop in the middle of a narrative arc? Oh my gosh, I hate that.

Which is why, my dear readers, anything you see on the free side is a completed arc, because it's already written. If you're watching, you've seen me jump fandoms a lot. I struggle to stay in one place. I work on a thing for a while, then I need to put it down and pick up something else.

Because I work that way, you might not finish the whole story, or the story as the source material goes. But you will finish a completed narrative arc: a set of author-level chapters broken up for you to read, around 25,000 to 50,000 words, with some variation, usually toward the upper end.

Okay, but voice drafting. We were talking about voice drafting, weren't we? Can you tell I'm voice drafting this as I go?

## Sanding it down

So what am I doing? I just told you: I don't go straight from the voice draft to what I tend to call the polish step.

Polishing takes something raw and rough and smooths it over into something grammatically correct and tighter. Really, though, it's more like sanding by that point. Any woodworkers out there know what I mean. You start at the lower grit, 100, then 200, then 300. You have to go up and up, ratcheting it up. It's like that.

So what happens? You take this content, either the kind of poor first draft from generation or the better voice draft (which really increases your odds again; results can be pretty good), and you toss it at about eight steps.

They change. I add and remove steps, and I keep renaming and renumbering them. I'm not going to upload all of my content, or exactly which LLM I'm using at any given time. But I will give you the general scope.

First is a gatekeeping check, to make sure the characters and everyone else are in line, and that things have been created for them.

Characters get their own pages, as separate notes, with links between them so the context can be loaded intelligently. For anyone who's up on the AI community, that's a retrieval step, which is pretty native to this already. Technically it's closer to graph retrieval, because it steps along the map based on where those links are. That's why I use a Zettelkasten style rather than just broad retrieval. Total aside. Don't worry about it.

The point is, there's a step that gatekeeps and stops everything unless the right info is in place. There's a way to shut it off, but the standard is that it's on.

That's step one, and things get filtered before anything is created. Then come the zettels: all those notes I was just talking about. There's a long list of all the characters, and it checks which ones are actually present in this one. Setting details, magic details, story details, overall details, and so on. Basically, anything that has ever happened in the story gets a proper, integrated note somewhere in a folder, and that folder gets checked to load the most relevant context for the scene.

Then the chapter comes through, either by extracting story beats from what I said (what it sounds like I actually wanted) or from what was just offhand.

Then it builds the bones. It takes the story beats and starts sketching them into general lines that expand out, as dry as possible. I really keep them super dry. I just want the actual facts of what's happening, no decision-making.

Then it starts going into the character details, the small things, whatever. These steps get progressively more precise. You're going from the sun, to the shape of the world, to the geography of the part of the world you're actually in, to the setting: the terrain, the weather, all of that, the animals interacting, down to what the drama is at that level. It polishes all the way through until you have a scene generated to proper spec.

That's one continuous step at the main level, which sounds really nice, and is really nice. But note that it runs on average for maybe roughly 20 minutes. I don't think I've kept a log of every run, but the minimums are around eight minutes and the maximums have been around 28.

So you can imagine the sheer process going into that. And don't get me started on the whole data center energy debate. I have long thoughts. They start and end with solar, thank you. We won't dive into it here; that'll be another companion.

Anyway, the point is it runs for a real long time, uses a lot of tokens, and then you get an output. It's a big step, and it creates the first polishable version of the chapter.

And then, oh God, the reading starts.

The number of times you have to read a chapter before it's close to finished is kind of crazy. The early reads are back and forth. Is this segment right? Is that segment right? This line just doesn't make sense.

The number of things an LLM will say that are textbook LLM is staggering. My list of lint checks, and the specific writing rules I've had to tell it to look out for or use in very specific ways, has gone crazy. It's super annoying, each telltale sign, and it takes a reader out of the story they're in. I know, because I've read a lot of them, and it drives me up a wall.

Okay, so there you go. That's the core.

What you might call the first task: you take some kind of input, run it through the pipeline, get some kind of output, and then you send it down the line.

The earlier steps are like cutting and shaping. Now the sanding metaphor really applies, because you're rubbing it down segment by segment. The AI is your power sander instead of your hand sander, which saves a lot of time. That's why I can write a fair bit.

But you still need to read it, reread it, and read the changes. That's another reason I use a code editor: I can see the exact changes it made, on which line. So I'm pointing at lines and saying "this whole section is trash," instead of sitting there trying to figure out why it's trash. I have it list the reasons it could be trash, then figure out which one was actually bugging me so much.

It gets fixed, and we go back and forth until it settles. Once it settles, whatever the lesson was gets logged, so hopefully it happens less often.

Those things still come up halfway through. You've got to catch them anyway. They get buried in these long context files, so you have to be vigilant, but it's doable.

## Is that what gets posted?

Now you might be thinking, "So this is what you post?"

My God, I wish that was what got posted. Oh, I wish. But no, that's not what I'm actually posting.

That's mostly what I'd call step one, and it doesn't move the chapter onto the "done" checklist. For a snippet to become a story, it needs at least one arc that clears its checklist. And an arc needs more than any of its chapters do on their own.

So what's needed next? The review step.

The review is a separate subagent that looks for a different set of things, and looks for them in the context of the surrounding chapters that have already been written. This usually happens after an arc has been written out, or when I'm struggling with a chapter and need to push and process something to figure out what's going on.

It searches everything, because the retrievals go more deeply and run longer. It starts comparing the global segments and continuity, not just at the chapter level but across chapters, with the reading content.

Then it gives me decision points. That's the decisions file, where I go in and figure out, "Hey, what exactly do I want to do with this?" These are the ones close to the line. It gives some options. Sometimes they're pretty fast, and sometimes I have to stop and add more detail. That detail gets pushed to the zettels, the zettels use it to update things in the future, and then you do it again.

It's a lot. It's a lot.

When all that's done, you make sure the arc level gets the same level of review, so that after all the chapters were reviewed, nothing got broken. Then you give it the stamp of approval.

That means you also run the pictures, from the prompts you're all seeing in the other companions, and the song selections, which I've listened to myself while reading that chapter.

All of that bundles up. Once one arc is complete, the whole story gets picked up and moved into the stories folder, and it's eligible for posting.

I have over a million words, but less than a fifth of them have met my mark for the stories folder. If you want an estimate of how much drag there is in the system, it comes very much around the end of the revision phase.

But yeah, that's the high-level overview of how it works. I might be missing a couple of small things. There are Python scripts running checks. There are audit passes that check the counts, to see whether a chapter or an arc needs to be broken up. That stuff is a little more bog standard, pretty easy.

## Why I'm comfortable with this

So what exactly is going on in all this?

I think it's what makes me confident enough to actually post, and to take the level of credit I'm taking, so long as I'm transparent about exactly what's going on.

It's a multi-step process. There's a lot of initial ideating, and a lot of early work building something that can handle all of that and produce an output. Then the work gets faster. It speeds up as you push toward more and more precise chapter outputs.

But you do do it. You get faster, and your zettels grow inside a domain. That's also what makes fanfiction a bit faster overall: you don't need to create all the side characters or detailed analyses of them, because they already exist inside someone else's work.

It makes a really good testing ground. That, and the fact that I just like fanfiction, is why what I'm writing in this space is so heavy on it first.

That's the way it works. Feel free to dislike the content. But please, please don't say I'm deceiving anyone. That's my goal: to be as transparent as is reasonable for someone who's trying to do this for a living.

So thank you. Thank you for reading, and have a nice day.
