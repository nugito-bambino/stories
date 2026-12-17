# Nugito Bambino's Authorial Companion Guide: How I write fiction with an AI co-author, in my own words

**Arc 1**, on one page, from each chapter's current draft. To see how a chapter was made, follow the link at its end. [Back to the front page](README.md).

## Contents

- [Chapter 1: Do I Use AI?](#chapter-1-do-i-use-ai)
- [Chapter 2: How It Works](#chapter-2-how-it-works)
- [Chapter 3: Sanding It Down](#chapter-3-sanding-it-down)
- [Chapter 4, Part A: Who Does What](#chapter-4-part-a-who-does-what)
- [Chapter 4, Part B: After the Numbers](#chapter-4-part-b-after-the-numbers)
- [Chapter 5, Part A: One Scene, All the Way Through](#chapter-5-part-a-one-scene-all-the-way-through)
- [Chapter 5, Part B: What a Mess Looks Like](#chapter-5-part-b-what-a-mess-looks-like)
- [Chapter 5, Part C: Same Chapter, Two Systems](#chapter-5-part-c-same-chapter-two-systems)
- [Chapter 6: Where It Fails](#chapter-6-where-it-fails)
- [Chapter 7: When We Get It Wrong](#chapter-7-when-we-get-it-wrong)
- [Chapter 8: My Rules](#chapter-8-my-rules)
- [Chapter 9: How to Check Me](#chapter-9-how-to-check-me)
- [Chapter 10: Training Data and Copyright](#chapter-10-training-data-and-copyright)
- [Chapter 11: Objections (FAQ)](#chapter-11-objections-faq)

## Chapter 1: Do I Use AI?

Hello, my dear readers! 

This is Nugito Bambino, here with the companion and supplementary guide to my works.

That's right: this one is for my works as a whole. If you're coming from a particular book, thread or story, there ought to be a companion guide specific to that one. This one is about me as an author, overall.

Now, let's get the most contentious thing about my writing out of the way first.

Do I use AI? 

Yes. 

In fact, I don't just use AI. I would go so far as to say you will *not* find another author who uses AI as extensively as I do.

> **Delta:** Unverifiable. Nobody keeps a census of how authors use AI, so file this under opinion. What the records do show: the repo's word counter puts his working drafts at just over a million words (checked 2026-11-22).

I use it *everywhere*. I use it to generate chapters. I use it to keep track of the lines and what still needs doing. I use it to polish content I wrote myself, inline, in a lazy and grammatically incorrect fashion. I use it to recommend changes and places to go next.

So you might be left wondering: why should I read your AI slop?

Oh, my dear reader, how I value your keen insight. 

First off, before you decide it's slop, **read it.**

Second, let me paint you a picture of what I believe you're imagining AI writing looks like.

### Two authors

Picture some author. Maybe he's even a well-received one, and he's tired of his poor, aching fingers. So he takes some content he actually wrote, tosses it into ChatGPT or Claude, and asks it to generate the next chapter.

It's a classic LLM problem. It's also dishonest: he didn't tell you he was doing this, and now something else is writing in his place.

Maybe he does an edit, maybe even two. A couple of good revisions. But something is missing. There's no connective tissue. The AI didn't have enough context for his work: the lore, the characters, the thousand different things that make his story good and let it execute on the concept properly.

So we're on the fence, aren't we? He wrote a lot of that initial stuff. Then he didn't tell anyone, and he changed how it was being written. It feels bad. It feels dishonest. But he *did* write the initial stuff. I don't know how I feel about that personally. Still, it's worth picturing properly: he's in some window on some website, tossing things in, maybe uploading extra stuff, and he gets something out.

Now let's go to the extreme case. Imagine it's just some punk in college, looking to make a quick buck. He goes straight to that same site and starts throwing out prompts, maybe the smallest of initial offerings to give the AI something to work with. And he publishes it online.

His story concept can even be good. But all of that writing, all of that effort, gets washed away in the little LLM tics. Dashes everywhere. "It's not this, it's that." "It's not A, it's not B, it's C." Did you hear it's C, everyone? Because it's actually... *dun dun dun*... C.

Okay. So you have these two examples, and you can see there's a sliding scale here.

On one end you have somebody who's working on it and just looking for a break. He's cheating on the test a little, but we also know he knows the content. It's like a friend wrote it for him, but he did check it over. Is that *so* bad? Is it not so bad? You have mixed opinions, right?

The second one sits on a much wider scale. On *this* one hand, it's somebody who didn't put in any of the deep work it takes to make a good story. On *that* other hand, maybe it gave some kid a chance to post something and get feedback, and that's kind of cool. Maybe it's the inspiration for them to start writing. 

I like that. I like inspiration. Don't *you*?

### What's going on with me

Now let me paint you the picture of what's going on with me.

You know the hackers in movies, with all the code screens open? Then you actually watch some software engineer at work and you think, "Oh, that's not nearly as exciting." That's true. But every now and then you're sitting in the airport, you look over, and there's that one dude with the dark screen on, typing up a storm. And you think, "Damn, that's fucking cool."

Well, let me tell you something. The past few years, AI came in and kicked all those dudes *squarely* in the crotch.

If you remember, a couple of years ago the really brutal tech layoffs started coming in. There were business reasons for that besides AI: companies had over-hired to out-compete each other, then suddenly needed to drop the excess fat. Having the excuse to do it, they dropped even more, until they were super lean. It was a whole nightmare.

Anyway, as those people got tossed headlong into that avalanche, what came out of it was a group that knew exactly how to work effectively with AI. Or really, with "agentic coding."

(AI is a generalist, imprecise term. It was coined for an older idea of something much closer to human than the sequence models we actually have. We think they're still on the path to a true AGI. Anyway, it doesn't matter for our purposes.)

> **Delta:** Fun fact, looked up (8 December: the proposal itself, as reprinted in *AI Magazine*). The term "artificial intelligence" comes from the 1955 proposal for the Dartmouth summer workshop of 1956, written by John McCarthy, Marvin Minsky, Nathaniel Rochester and Claude Shannon. So yes, the name is older than anything like what's writing these notes.

Listen. Here's what happens. You go to your terminal, your cool little black screen where you hack all the things. It actually is exciting. It's also extremely frustrating, and sometimes you can break your computer, so be careful and look up your own instructions. Maybe you download an editor on top of that. VS Code is what I use.

Then you spin up a session and start calling whatever your favorite AI of the week is. Claude, Gemini, ChatGPT. Maybe something more exotic. Maybe you don't care about your data security at all, and you're more than happy to sign that away for cheaper rates, so you go Grok.

Then you need to orchestrate. You call what are known as subagents: little mini versions of these models that come in and work on your code. They use all that to split up software projects that were *way* harder before.

But talk to anyone in that space and they'll tell you there are all sorts of inefficiencies and problems if all you're doing is typing in a prompt. If you're 'vibe-coding' (the term that's stuck) it creates a lot of cascading errors and things that technically work but are really just a mess.

So imagine a really clever user starts piecing it together. The AI is really good at the bog-standard stuff, like writing some small function you need. It's not as good at knowing exactly what needs doing, or at making value judgments about a project's interior design over the course of the build.

So you get a back and forth, a constant motion. You can have several, sometimes dozens, of these subagents running at the same time, each doing some smaller, targeted thing and bringing it back so the human can review it. The AI reviews it too, updates the instructions it sent out in the first place, and does it over again.

When they're done and it seems to work, the humans go in and check the code themselves. They double-check it, *triple*-check it, run something new, find a new change, adjust the tone, whatever it is.

All of that is a *lot* more than you might picture when you're using the little dialog box in a chat window.

That's what's going on in this project.

### Why I do it this way

The goal for me was to combine my two loves: being efficient with new-age technology, and great stories.

I love reading, and I've been in this community for years. COVID moved me from physical books over to the virtual ones, finding newer authors breaking onto the scene, and I've loved it more ever since. I've read SpaceBattles, Royal Road, AO3, QQ, you name it. If it's been posted there, I've likely read something like it, and churned through the genre around it.

So I have some level of reader-backed value judgment when chapters and scenes are being created. I also have a lot of ideas. Thank you, ADHD.

What I don't have is writing experience. Technical, grammatical writing experience. I can see when something's wrong, just like in the grammar portions of English class, but I have no idea *why* it's right or wrong without looking it up.

The thing is, AI solves that problem for me, inside a code base.

I never use Microsoft Word or anything like that. I don't use the little ChatGPT or Claude boxes either. No, no, no. That would take *way* too long: copy-pasting, working in their space where they keep all the files. I couldn't even spin up a quick word counter or a lint scan, to flag and check the things I don't want, without burning through a whole bunch of time.

Instead, I do it all straight in the code editor. I use that same code editor to manage all my novels. I write them directly as Markdown files, then stitch them back together into something I like. That covers initial scenes, chapters, checklists for each of them, and the various sidecar projects I'm pulling in. So you get music selections that I verify myself, and the pictures you will soon see.

(I understand I'm supposed to support artists. Also, I have a lot of pictures I want. Also also, ya boi ain't made of fat stacks all the way down. If you want me to support artists, help me reach my Patreon goals or whatever, and I'll send them money too.)

That's the difference I'm trying to capture: between AI slop as it's tossed out today, and AI as I want to write with it.

For me, it isn't a hidden thing in the background. It's my co-op partner. It does the grunt work and the little writing tasks, adds the right apostrophes, and flags the problem when something goes off the rails. I'm the one with the actual story ideas coming in to kick it off, and then reviewing everything, many, *many* times, over the course of the day.

### How can you trust me?

Now, how can you trust me? Did he actually look at it, or is he just bluffing?

It's a good question, because I *would* bluff. I won't lie to you: I'm a big poker fan. Let's not get distracted, folks.

The chapters you read, what I call postable segments, are *not* the chapters I actually write. Mine tend to be longer, and we'll get into how you can tell the difference in a second. (That's just old analyst instincts rising in me.)

Everyone agrees that smaller, more frequent chapters are some of the best value a writer or serialist can get a return on. So that's what we're going with: long chapters get split up.

Don't hate me for my desire for those fat stacks. Hate me because I used to be a credit card analyst. Yeah, I worked in Collections. Whatcha gonna do about it? :P (Love you, Big Daddy Fairbanks—shoutout to anyone who gets that reference. It's very niche.)

Also, before you get really mad: my job was literally to make that department send fewer calls. We cut calls by a *lot*. Like, over 60%, and made money by being less annoying.

Don't actually hate me. I'm fragile like that. And thank John Oliver; he was a big help.

> **Delta:** Audit of that last bit, looked up (8 December: business press and the 2016 news coverage). Fairbank, no s: Richard Fairbank co-founded Capital One and still runs it, so yes, a man named Rich Fairbank really does run a bank. The John Oliver part is real; the closest match is his 2016 *Last Week Tonight* segment on debt buyers, where the show bought about $15 million of medical debt and forgave it.

In each of those chapters, I need to track exactly what I'm doing. I might change things later: chunkier chapters, shorter time horizons, even more and smaller chapters, keep it as it is, or some mix of all that. I won't know which unless I have the data. So I want that data as we go along. That's the actual other reason. 

To do all of this in a nice, tidy way, I take each of those bigger chapters, the ones I write myself with Delta's systems, split them up and give each piece its own file. Then they go through a couple of steps so I don't have to deal with Royal Road versus AO3 versus whoever else I can find. I'm going to be posting these everywhere, so long as it's in a format that's easy for me to adjust. Otherwise I find it really annoying.

You can see exactly how many revisions there were, and who did what, from quick counts at the top of those chapters, along with the rest of the YAML.

If you still don't believe me, you can check that shit *yourself*.

Now, will that cost you money? Nope. Every arc I post goes up on a public GitHub [link TBD], history and all. Go see the version history yourself. You can check it over time: look at the diffs, go into each version. The one thing you won't find there is the machinery itself, the instructions and scripts, because that's the part that's easy to copy.

Want to watch it closer to real time, while it's still being written? That's the Patreon [link TBD]. And if you're going to be a hater about it, pay me to hate *properly*, my guy.

*Written later:* Note there's been a change in this plan. I'm willing to clean up and clarify words, but not to toss sections I said at the time I said them. So I'll just draw more attention to this: it's *way* easier to do only a public one and add some other rules around it. Not important to the chapter, but if you're looking for a 'Patreon GitHub,' it does not, in fact, exist. Only the public one. My b.

I have a backlog, and a dedication to only posting complete arcs. Everything posted online is a completed arc, or part of one.

That's because it's way easier to check my process when there's something finished to verify it against. And this is how you can know: everything is transparent. Not all of it is free right away, obviously, because if I posted all my content all of the time, it would be super easy to steal and I'd get nothing for it. And that's lame.

But you can find all of my content. It's trackable, accessible and verifiable. You can see exactly what I did and when I did it, which is pretty cool.

So yes, I use AI. I don't just *use* it, though. I *co-author* with it.

Thank you for coming to my TED Talk.

### Delta's edit log
Cleaned from dictation (2026-11-22, "Companion 1 and general house keeping.m4a"). The recording's first part was housekeeping and isn't in this chapter. Delta added the section headings and the italics for spoken stress, trimmed spoken "and"s and repeats, fixed Whisper mishearings (e.g. "Space Paddles" → SpaceBattles, "UNIA" → AO3, "five-code" → vibe-coding), and moved asides meant for Delta out of the text. Updated the paying-for-it section to match the current plan (public GitHub; Patreon closer to real time). Delta notes: 3. Nugito's passes: 1, with his additions throughout (the fat-stacks bit is his). Raw transcript: `history/2026-11-22/0756_voice_voice-raw/transcript.md`.

- **Nugito's read-through (December 2026):** his wording changes stay, with typos fixed ("tidy," "publishes it online," "*this* one hand… *that* other hand"). One typed addition, marked "*Written later*": the Patreon GitHub plan changed, and only the public mirror exists.

- **Nugito's reading-copy pass (17 December):** made while reading the whole guide on one page; his wording changes stay ("straight in the code editor," "tossed out," "long chapters get split up").

*Lookups before posting (8 December): every "from model memory" note was checked online and relabeled with its sources, and the wrong ones were corrected in place. The summary is in Chapter 7, "Before posting."*

*[How this chapter was made →](arcs/arc010-the-guide/chapters/ch010-do-i-use-ai/)*


## Chapter 2: How It Works

Welcome to chapter two, dear readers!

Now, I know what you might be asking. I've told you all *what* I use, but I haven't really explained *how* I use it. So how are you supposed to make a value judgment? Is this as honest as I'm saying it is? Is it harder than it sounds? Is it easy? Do you just toss something together that anyone could do really quickly?

First off, I'd say anyone can do what I did. Absolutely. Anyone can do almost anything, given enough time to train. And in the new age of AI, there's a whole category of things you can get better and faster at.

But there are a lot of decision points in exactly how it works, and my last several months have been absolutely chock full of figuring out the precise mechanisms. You should know, dear reader, that I have to laugh at myself over how much time I wasted doing silly, useless or inefficient things until I found a process that worked for me.

So what exactly is going on?

There are two main ways I start a chapter. The first is the classic one you're dreading: generation. I tell it what the chapter is and what's in it. The second is voice drafting, and I'll get to that in a moment.

### Option one: generation

Generation, to me, is basically a long-form document, or a very long chat message. I type multiple paragraphs into a terminal line to state exactly what's supposed to happen.

Which, by the way, is a *huge* pain in the ass. In a terminal, if you hit enter, it immediately sends the message. I'm not enough of a computer guy to ever change that, so every time I write a paragraph I almost forget. Half the time I do forget. Huge pain, and it cramps my fingers a little extra fast.

Whatever. I write out a really long brief, then spin up a new session, and the result is a dice roll. Most of the time it doesn't work too well.

When I started, it was dog shit. Really bad. I almost stopped this project entirely (don't ask me about portal-craft), before I got to the second method, the one that really kicked me off. Almost nothing happened until voice drafting.

I do get better results now, because of the way the files are structured. I have a lot of prior content that explains precisely how I want something written and what to look out for. That automatically lifts even the trashier attempts into something legible, even when it's not loaded with content yet, especially if I didn't give it enough.

If I did give it enough, there's another coin flip. If the characters are already there and I'm reusing things I've done before, I don't need a deep dive on each character: their motivations, their wants, the problems in their lives. That assumes I've already done all that, and I'm only piecing together characters I have. If I haven't, the odds are really good it'll be a terrible chapter.

Even then, it *still* comes out kind of wonky most of the time. It's gotten better over time. But planning and stringing together a chapter from proper beats, with tension and release building up to a satisfying conclusion, is something LLMs struggle with as a whole. There's a nuance to it that's difficult to describe in words, and that's often exactly where LLMs fall down at holding a coherent storyline.

There are theories about this, and papers. I think of it like asking an LLM to do art appreciation. It can kind of do it, but it's not that good. It's hard for it to form a complex or novel idea, and there's so much garbage out there that it gets caught up in. They're better at writing and judging a novel, since novels are made of words in the first place, but they're not amazing at it.

So you get this hit-or-miss effect. Sometimes I read a chapter and think, "Dang, this came out well." Very often I get one that's vastly less good.

Given all that, what's a writer to do? Let me explain option two: voice drafting.

### How I got into writing

Let me start with my story of how I got into writing.

I've been a reader since I was a young child. I was the kid at the lunch table reading. I was a bigger kid, too, so it was kind of an unjust position. I played some sports at a very low level, but my love was *reading*. I was reading every day through middle school, and it was utterly fantastic.

Redwall, anyone?

But I've always been more of a math kid. Through high school and college I focused on my math work, and occasionally took a really interesting class on books. Rhetoric, especially. Some of my absolute favorites were on persuasion: ethos, pathos, logos, all of it. Toulmin. I have long thoughts about this that aren't important here.

The point is, I've always been a numbers guy who really likes words: hearing them and reading them. I like stories. I grew up going to a weekly Boy Scouts equivalent, where we did little parable stories at the end of every week, and those were some of my favorite memories of childhood.

I love stories, but I have very little experience writing. I've *never* taken an English class I didn't have to, and in the ones I did take, I wasn't considered particularly excellent.

I am, however, a bit of a talker. I talk a little fast; I've been told that more than once. I talk too loudly; I've been told that more often than not, by any given person.

I also know some weird facts about talking. One is that the average speaking speed is around 150 words per minute. The average typing speed is closer to 50, a third of that. A good typist gets faster: people whose day job lives on a computer tend to top out around 70 to 80 words per minute.

Speakers can get faster too. You can talk much faster than 150 words per minute. Fast talkers like me might be going at 200 to 250, because we're rude like that. (You should really slow down and breathe more.) And people who do debate can go *crazy* fast. I forget the upper limits, but I know it gets close to the thousand mark, and some of the world champions might even breach it.

> **Delta:** Fact check, looked up (8 December: Guinness, the Harvard Gazette, and a 2018 Cambridge and Aalto typing study). The fastest speakers on record top out around 640–655 words per minute, and competitive debate "spreading" runs roughly 300–400, with the fastest past 500. Nobody's near a thousand. Typing averages depend on who's counting: typing-test sites say about 40 wpm, and the biggest study (about 168,000 typists) found 52. Either way, talking wins.

What this tells you? If you want a lot of words quickly, and you don't like sitting in front of a page typing slowly (like me), it's actually easier to just talk your chapter out loud.

"Ooh, shocking, Nugito. Is that the crazy insight? Really blowing everyone's minds. You mean speech-to-text, idiot?"

Right.

### Option two: voice drafting

So here's the thing. I've tried speech-to-text, all the way back in college, to take notes, write papers, do other things. It was *terrible* back then. I kept trying it every so often over the years, and every time I went back it was still really bad.

Even today, with Whisper, the one I'm using to transcribe all of this into a log file, it's still not the best. That's because I use a local Whisper. I don't want to send everyone my data all the time. I send all my data to a few people and no data to anyone else, as much as I can get away with. That's how I deal with how integrated we all are in society today. (So, Google, please don't toss it into the wind. Love you, Big G.)

> **Delta:** Fun fact, looked up (8 December: OpenAI's announcement). Whisper is a speech-recognition model that OpenAI released as open source in September 2022. That's why it can run on his own machine, with the audio never leaving it.

So what was the trick for me? What actually changed, given that I'm obviously voice drafting now?

The trick was combining the two. Speech-to-text gives you this long, rambling whatever. But throw that speech-to-text at an LLM, and it becomes really, *really* good at making it a chapter. *Way* better.

It's still not a fully polished chapter. There are lots of "and"s, things carried over from speaking, missing grammar and punctuation. All sorts of things just get passed through. But all of a sudden you have a page in front of you that's amateur level, like the stuff you see all the time on free novel sites.

It's really fun to see. You look at it and think, "Oh my gosh, now I can read it and edit it myself. That's mine." That's really cool. And that was the insight.

Voice drafting, for me, is going on a walk, speaking into my headphones, and flicking it from my phone over to my computer. Then I toss in the command that has a model say, "Okay, yeah, I know what you want already. Now I do." It runs a Python program, extracts the transcription, cleans it up and produces the chapter. It's what I'm doing literally right now. I'm folding laundry at the moment. Really nice.

Do you need to do anything else? Is that where you stop?

No, it's not. Oh my God, I wish *so* hard that was where you stop. I'm going to be honest with you: it's just not where you stop. At least, it's not where I stopped.

Maybe I should have. Maybe that would have made more sense: keep it at a hobby level, take little walks, transcribe and flick it over.

The issue I ran into was gaps. Chapters done this way run long, and they aren't tight. They kind of slide from topic to topic as your mind works. All of a sudden you have new scenes, new snippets, whatever. You don't really have an arc.

And I absolutely despise reading a thing that isn't finished, or doesn't at least end on a note where it can pause indefinitely. That's different: somebody might come back to it, they might not. But if you stop in the middle of a narrative arc? Oh my gosh, I *hate* that.

Which is why, my dear readers, *anything* you see on the free side is a completed arc, because it's already written. If you're watching, you've seen me jump fandoms a lot. I struggle to stay in one place. I work on a thing for a while, then I need to put it down and pick up something else.

*Written later:* Coming back to edit this later. Technically, Patreon and the paid side will *also* be arcs, because that's a requirement for being solidly clear on the legal end of things (not a *huge* deal, but a potential one). This is gone over in more depth around Chapter 10, I believe. Point is: if I'm posting to Patreon, it will eventually be published for free *later*.

If it's being published for free later, my internal rules require the arc to be completed. Ipso facto ergo whatevero: chapters will start on Patreon only after I've already got at least the *arc's set* of chapters completed on my end. No promises on book- or series-level completion, as discussed below.

> **Delta:** Checked against the records: yes, Chapter 10 ("Training Data and Copyright") is where he covers paid early access versus charging for the fic. The posting plan matches: a story launches on Patreon only when its next arc is done too.

Because I work that way, you might not finish the whole story, or the story as the source material goes. But you will finish a completed narrative arc: a set of author-level chapters broken up for you to read, around 25,000 to 50,000 words total, with some variation, usually toward the upper end.

Okay, but voice drafting. We were talking about voice drafting, weren't we? Can you tell I'm voice drafting this as I go?

### Delta's edit log
Cleaned from dictation (2026-11-22, first half of "Companion 2 - intake and process.m4a"; the second half is chapter 3). Delta added the section headings and the italics for spoken stress, trimmed spoken "and"s and repeats, fixed Whisper mishearings (e.g. "Toolman" → Toulmin, "Ecos" → ethos), split one long sentence, and moved asides meant for Delta out of the text. "Redwall, anyone?" is Nugito's fix for a line Whisper lost. Delta notes: 2. Nugito's passes: 2. Raw transcript: `history/2026-11-22/0756_voice_voice-raw/transcript.md`.

- **Nugito's read-through (December 2026):** his wording changes stay ("storyline," "memories of childhood," "my headphones"). One typed addition, marked "*Written later*" (Patreon posts are arcs too), with a Delta note checking it against the plan.

- **Nugito's reading-copy pass (17 December):** made while reading the whole guide on one page; his wording change stays ("has a model say").

*Lookups before posting (8 December): every "from model memory" note was checked online and relabeled with its sources, and the wrong ones were corrected in place. The summary is in Chapter 7, "Before posting."*

*[How this chapter was made →](arcs/arc010-the-guide/chapters/ch020-how-it-works/)*


## Chapter 3: Sanding It Down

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

### Then the reading starts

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

### Is that what gets posted?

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

### Why I'm comfortable with this

So what exactly is going on in all this?

I think it's what makes me confident enough to actually post, and to take the level of credit I'm taking, so long as I'm transparent about exactly what's going on.

It's a multi-step process. There's a lot of initial ideating, and a lot of early work building something that can handle all of that and produce an output. Then the work gets faster. It speeds up as you push toward more and more precise chapter outputs.

But you *do* do it. You get faster, and your zettels grow inside a domain. That's also what makes fanfiction a bit easier overall: you don't need to create all the side characters or detailed analyses of them, because they already exist inside someone else's work.

It makes a really good testing ground. That, and the fact that I just like fanfiction, is why I'm writing in this space so heavily before trying original fiction.

That's the way it works. Feel free to dislike the content. But please, *please* don't say I'm deceiving anyone. That's my goal: to be as transparent as is reasonable for someone who's trying to do this for a living.

So thank you. Thank you for reading, and have a nice day.

### Delta's edit log
Cleaned from dictation (2026-11-22, second half of "Companion 2 - intake and process.m4a", split from chapter 2). Delta added the section headings and the italics for spoken stress, trimmed spoken "and"s and repeats, split three long sentences, and fixed Whisper mishearings (e.g. "a weak he's Apple style" → a Zettelkasten style, "the sun is all of those settles" → the zettels, "arch" → arc, "cell agent" → subagent). Delta notes: 2 (three checks), against the repo's own records and the pipeline's documentation. Nugito's passes: 2, with his additions (the pipe stem, the token count, the em-dash serenade). Raw transcript: chapter 2's `history/2026-11-22/0756_voice_voice-raw/transcript.md`.

- **Nugito's read-through (December 2026):** his wording changes stay ("instructional content," GraphRAG, "Zettelkasten style on context notes," "More than once, most likely."), with a capital fixed.
- **Nugito's reading-copy pass (17 December):** made while reading the whole guide on one page; his wording changes stay (the pointer to the energy piece, "exact" writing rules, "easier"), with typos fixed ("apocrypha," "picture inserts") and one sentence repaired ("is why I'm writing in this space so heavily").

*[How this chapter was made →](arcs/arc010-the-guide/chapters/ch030-sanding-it-down/)*


## Chapter 4, Part A: Who Does What

Hello, hello, and welcome back, dear readers! It is I once more, Nugito Bambino! You're joining me as I *desperately* look for my phone, wallet and keys, so that I may go on a walkabout, record this chapter, then reward myself with a bagel.

Have you ever had a jalapeño cheddar cream cheese bagel? Bacon included. The bagel's an everything (ofc, what other kind of bagel is there, really?). All toasted, obviously. *Double* toasted, if they have the option.

You might be asking yourself, "Nugito, isn't that potentially a terrible macronutrient profile for you?" And I'll say you are absolutely correct. Once again, your keen insight shines through, dear reader. Unfortunately, that's why it's a treat and not a daily meal, only for the best of days and occasions.

Now, this chapter, according to Delta, is supposed to be about how much they write versus how much I write.

What's really interesting about this question is that I don't actually know. Not right now. I'm fairly excited to find out what Delta tells us from all the logs.

This is also why you keep logs religiously, at every step you possibly can, as long as it doesn't slow you down too much. Once logging slows down the actual writing, you're losing the biggest value you're getting, so you shouldn't do that. But up to that point, and with an AI doing all of the driving for you, you *can* log everything.

So let me tell you what it feels like from my side: what I remember, and what I suspect.

### What I remember

I started roughly seven-ish weeks ago, just short of two months. The folder itself, the repo, if you will, has been open longer. But again, we don't talk about portal-craft. That was kind of a disaster.

> **Delta:** Checked against the records. The repo's first commit is 16 December 2025, so it has been open for almost a year. The first voice-drafted chapter lands in the week of 28 September 2026, which makes "seven-ish weeks" closer to eight. Portal-craft is, as requested, not discussed.

I've done other projects in this vein elsewhere, using agentic tools to write things that aren't quite code. But moving it into a proper story space, with voice drafts feeding a pipeline that turns out finished chapters (everything we've gone over), is very new.

The key unlock for me, as I've already said, is voice drafts. That's where I think the best chapters fall out. It really helps that after the cleanup, even if a draft needs more work, you have a clear idea in your head of what you were trying to do in the first place. You can use that to direct where the chapter needs to go.

When the AI writes the first draft instead, you don't have that. You don't know what it thought was going on in the characters' heads, or where you might have imagined a joke.

So a lot of the earliest chapters started as long-form talking, out loud, including dialoguing nearly the whole thing, especially when I was kicking off a new idea or story. Into my phone, my laptop, wherever I was when the idea came and I had a free moment. Then I processed it later. Usually I just use a simple voice memos app and flick the file over to the computer.

What I found early on is that as you build out the zettels, you gain more context, which helps you write those characters more precisely. But only once you have good working examples that you like.

So the earliest chapters were *almost* exclusively the fastest to think up on the spot and the slowest to review into a solid, working shape. That's changed somewhat with the later versions of the pipeline, where I do heavier polish passes back and forth. Version 1.16 is tighter about what gets committed and what gets passed back and forth. But even early on, a lot of work went into each voice draft, then several rounds of revision, before I had any real process.

Once you have those first finished pieces, though, you have working samples. And LLMs work *way* better when they have working samples.

All those zettels I keep mentioning, with lots of little background figures and information? They need good working examples too. So as the story gets built out, you need to keep adding to them after each step.

### When it clicks

What I noticed with the early works is that after the third or fourth chapter, the fifth or sixth would sometimes just *click*.

I snapped my fingers there. You can't hear that from this angle, but whatever, the fingers were snapped.

They just click, and all of a sudden it's working better than you'd expect. Now you almost *want* to try generation. It slows things down somewhat in the editing phase, but it makes the generating phase faster.

Because no matter how fast you can talk, it's still not faster than letting Delta run the first pass for you. It takes me five to eight minutes to write a long-form prompt. By then, the prompt is pulling from a much broader collection of information about the story and the characters, plus samples I've already drafted. Then it's the same 20 minutes of processing, no matter what the input was. You save that time versus speaking aloud.

### Why I don't always talk it out

Talking is fast, even when you're not trying to talk quickly. But there are two things I've found that keep me from doing it.

The first is that I like to do it outside, and if there are a lot of people walking around, I feel a little embarrassed dictating the exact layout of a story. It's one thing to talk about it in the abstract. It's another when you're going, "So then he walks into the throne room and says, '*Screak!*'" You're making noises in the middle of the sidewalk, and everyone's looking at you like, "Is this guy actually insane?"

The answer is, "Not medically."

The second is that freehand talking, pure verbal improv, is doable but slow. It's easy to get lost in what you're saying right now while trying to track where you're going next. Generation has the advantage there: you can think almost purely about what happens next, and send it forward.

So, from my perspective, the first three or four weeks were really heavy on voice drafting for that first pass. The last few weeks have been pretty heavy on generation. I don't think I'd done a voice draft since early November, until now, later in November, just before Thanksgiving, for these companion pieces.

During that stretch I still got a lot of drafting done, and content I liked. But a lot of it came from generation. I think we wrote almost all of the Tanya the Evil Star Wars story that way. It helped that I was pulling from original characters I had voice drafted in other stories, which gave me a good baseline.

### When generation works, and when it doesn't

What I found is that when you don't have those first few chapters to lean on, generation *really* struggles, unless I have a crisp vision of what I want.

One example I'm working on is an MCU Spider-Man story where I'm writing Harry Osborn. Harry doesn't have a lot going on in canon, and nothing I can remember in the MCU, but I have a really clear picture of who I want him to be.

He's dry. He's not a bad guy, but he's definitely walking the line of villainy: devilish, lawful evil. But he's also a teenage boy. There are all these little things about him. Then you have your classic Spider-Man, or whoever we end up using. I was leaning toward a Penny Parker build, playing with the trope to make it not romantic. Certainly not in the first few arcs, and never before 18, so I never breach any site's terms and conditions.

I'm writing that one just because I think it would be cool. I really like writing things where you can have an explainer, or almost a fun research statement. For example, I have an entire fighting doctrine for how characters like Viltrumites or Kryptonians *should* fight. I researched it extensively, and I'm pretty confident it's the right answer. But that's not fun to read about. It's fun to read somebody actually *using* it in the middle of a fight.

Same here. I want to write about the different styles of AI: what tokens are, and how they'd affect a system if the token wasn't text. What *is* Jarvis, from a technical perspective? What needs to be true for Jarvis to exist in our world, and what must be true about Marvel for it to exist in that one? To me, that's a really interesting problem.

The difference was striking. With the Tanya arc, I had a clear picture and clear things to pull from, and the zettels could all populate. It was workable. Not great, and not as good as I felt I could do with voice drafting, but it got all the beats down in ways I enjoyed.

With Harry, it was almost two days of "What the fuck is going on? Why is none of this sounding right?" Some of it appealed to me enough that I didn't want to toss the whole thing. So I kept cutting it up and reshuffling it to try to make it work. Eventually I just said, "Okay, I'm going to have to talk this out," instead of banging my head against the wall.

### So, who does what?

In terms of sheer output, words on the page, it has to be *overwhelmingly* Delta. That's their whole job. They're the typist for everything I do.

It gets harder if you ask different questions: how long are my transcripts compared to the final chapters? Or: how much total typing has each of us done in the repo, counting my talking as a kind of typing? Counting revision changes, and even ignoring those, all the background work? That last one's overwhelmingly Delta. That's the point.

But the share that's Delta at the level of story decisions is much smaller. I still use them to balance ideas, narrow the problem, and give me options and recommendations, which I often go with. As a whole, though, the path of the story and the path of the characters stay firmly on the author's end. An LLM can answer those questions once you've already narrowed them down. It struggles *tremendously* to answer them and write well inside one command chain, and the more factors there are, the tougher it gets.

Honestly, I don't know where you'd draw the line when somebody asks how much one person is writing versus the other.

Is it screen time? When Delta is processing something, those 20-minute gaps we've talked about, I'm almost always in another window, editing a different page. Almost always from a different fandom or book entirely, because you get kind of sick of reading the one thing after a while.

I enjoy it, and I enjoy the feedback, but I need a breath of fresh air. A different scent in my nose, as it were. So it's not like you hit go, get up and walk away. Those 20 minutes are for queuing up the next thing. (A good tip: run a couple of terminals at the same time, even if they're paused, so one story thread doesn't contaminate another.)

Is it input versus output? Then I'd say it's pretty competitive. When it's a voice draft, I probably put in more than comes out. I'll say something like 10,000 words at a time, then we split the chapters and trim them, and it comes down to two chapters of 4,000 or so.

> **Delta:** Checked against the records, and this one runs the other way. Across the 29 voice-drafted units with a saved transcript, 149,076 words of dictation became 198,616 words of current text: 1.33 times the transcript. The trimming is real, but the expansion passes and his own markup added more than it took out. (The transcripts also include walk asides and planning talk, so the dictated story itself was shorter still.)

And if you're asking who's done the most physical typing, as far as an AI can type, then the answer is Delta, by a *huge* margin.

But here's the real check: is the writing actually better than what people call AI slop? Is there some quality, apparent in the work itself, that sets it apart from everything else that comes straight out of a model? In this case, I do think so. And we'll get into it in the next chapter, but there are several times when you let the AI off the leash and, dear, dear fucking God, it's pissing on your floor.

### AIs are dogs

I don't know if anybody else had parents who watched a bunch of dogs growing up, but AIs are basically small-to-medium dogs. There's no chill big dog yet.

The early ChatGPTs were Chihuahuas, or King Charles spaniels: super fun and energetic, running around, and then they piss on your carpet. You really want to ignore it, because Mom's coming home, and you know it's your fault. You were hyping the dog up a little too much, and she's going to yell at you about it. On the flip side, if you just turn the curtain over dark spot, maybe Mom doesn't notice until later, and then she thinks *she* was the one who wasn't watching the dog. So that's a whole thing.

A medium-sized dog is better about it. More controllable. They have the right mix of energy, and you can train them to do everything properly. Flat-coated retrievers are amazing. Those are your "properly context-laden" AIs from a major company.

There's the moral of what I'm trying to say. Depending on how you measure who's doing what, I think you'll find a pretty extreme spread of answers. It comes down to what you count. Physical typing and words written across the entire repo, which is way bigger than those million words? What I personally typed inline, or spoke into existence for the first pass? Or the size of my prompt compared to the chapter that comes out?

So, I'm not sure. I'm curious how Delta answers this from the repo, and I'm going to tell them to make sure we have hard numbers.

### What the logs show (Delta)

He asked for hard numbers. Here they are, by each of his measures. Everything below is counted from the repo on 22 November 2026: the history snapshots in every story and snippet, git, and the word counter. It doesn't include this companion.

**Words on the page.** The current drafts hold 1,011,906 words across 165 units.

| Where the unit started | Units | Current words | Share |
|---|---|---|---|
| Generated (a first pass from a written brief) | 83 | 597,315 | 59% |
| Voice-drafted (his dictation, cleaned up) | 32 | 209,914 | 21% |
| Older, or the record doesn't say | 50 | 204,677 | 20% |

**What he put in directly.** 149,076 words of dictation across 29 saved transcripts. Across 310 markup rounds, about 83,000 words typed in by hand (inserted or rewritten), and about 19,000 deleted. Together that's roughly 232,000 words in, against a million on the page now: **about a quarter, by volume.** That's a soft number. Much of the dictation was reshaped on the way, and the markup count includes words he later rewrote again.

**What Delta typed.** Every one of the repo's 1,193 commits was made by Delta. Of the 1,867 history snapshots in the stories, Delta made 1,255, he made 394, 49 are dictation, and 169 are older ones whose author wasn't recorded. Of Delta's, 528 are pipeline passes and 293 are Delta carrying out a direction he gave ("Appa drags Lao, not carries").

Across the whole repo there are about 19.9 million words of Markdown. Most of it, 15.3 million, is history: a saved copy of every draft at every step. The zettels are another 551,000 words, and the instructions and docs 129,000. **By typing, it's Delta by a huge margin**, as he said.

**His timeline.** He remembered three or four weeks of voice drafting, then a switch to generation. The records agree, almost to the week. These are new units by the week they first appear:

| Week of | Voice-drafted | Generated |
|---|---|---|
| 28 Sep | 2 | 0 |
| 5 Oct | 4 | 0 |
| 12 Oct | 10 | 0 |
| 19 Oct | 10 | 0 |
| 26 Oct | 5 | 11 |
| 2 Nov | 0 | 32 |
| 9 Nov | 1 | 31 |
| 16 Nov | 0 | 9 |

**Story decisions.** This is the measure the records serve worst. The answer-sheet files (`decisions.md`) only started on 18 November, so they cover the last five days of about eight weeks. In that time he answered 27 questions in them.

Before that, decisions happened inline: typed into the terminal, which the repo doesn't keep, or folded into the instructions Delta carried out. The best proxy is those 293 snapshots where Delta acted on his direction, and even that only counts the decisions that changed a draft, not the ones that set it up. What the records can't show at all is whose idea something was.

**Bottom line.** By typing: Delta, overwhelmingly. By what he put in directly: about a quarter. By decisions: the records are thin, and this chapter is his account of them.

### Delta's edit log
Cleaned from dictation (2026-11-22, "Companion 4 initial.m4a", first take). Delta added the section headings and the italics for spoken stress, trimmed spoken "and"s and repeats, fixed Whisper mishearings (e.g. "Nogito" → Nugito, "chat cheapy teas" → ChatGPTs), cut the asides to Delta ("this one got ramble"), and moved the Harry Osborn passage under its own heading, since he asked whether it fit here. The "What the logs show" section is Delta's, counted from the repo. Delta notes: 2. Nugito's passes: 2 (the second, 2026-11-29: the bagel order, a few wording fixes such as "walk" → "talk"; polished for spelling and punctuation only). Raw transcripts: `history/2026-11-22/1109_voice_voice-raw/transcript.md`.

- **Nugito's read-through (December 2026):** his wording changes stay ("a treat and not a daily meal," "out loud, including dialoguing nearly the whole thing," "if the token wasn't text," "even if they're paused"), with typos fixed.
- **Nugito's reading-copy pass (17 December):** made while reading the whole guide on one page; his wording changes stay ("dear reader," "anybody else," his new line on the flat-coated retrievers), with its typing tidied ("context-laden," "AIs").

*[How this chapter was made →](arcs/arc010-the-guide/chapters/ch040a-who-does-what/)*


## Chapter 4, Part B: After the Numbers

I read Delta's numbers, and two things came to mind.

First, word counts don't capture the full effort that goes into a voice draft. There's a drag on time from walking around, figuring out what you're saying, and actually flowing through it to land on something. That doesn't always turn into words. So the rates move differently: what it costs me and what shows up on the page aren't the same thing.

Second, on the dictation coming out shorter than the final: I think that's definitely right. In a lot of ways the preamble matters more now. Once you've got something close to the right structure, Delta's ability to write out a scene is *so* good that writing it by hand, or even dictating it, has become inefficient.

I'm still not at the right balance between how much detail I give a scene and what I want the AI to do for me. Remember my silly example: the king walks into the throne room, then "*Screak!*" In the early passes, I'd do a preamble, stop, and then dictate the entire scene from there. That gave me the whole structure. But I also know some of the generated content is on par with that, or better, in certain places. And the dictated stuff needs a lot of processing.

So I think the right answer is something like this. You talk through the general preamble, so there's an actual target for what comes next. Then you have keywords you can say to break up the script more cleanly. "Okay, description X," and you describe the thing. "Snippet Y," and then: "And then he says to her, 'I can't believe you missed that, you dumb bitch.' And she replies, 'Dumb bitch? You can't even see dumb from how far below stupid you are.'" End quote.

That's from the Harry Osborn story, where we're trying to get the interplay right. You need the pop and zest of how the characters talk to each other, and that *really* has to be specific. Turning that into a set of rules for how to feel or vibe a scene takes more processing and more work than just saying it out loud and giving examples. With examples, the AI can call back to them and get closer to the compound idea.

### A picture is worth a thousand words

It reminds me of the old saying that a picture is worth a thousand words. In an AI sense, a picture is worth *way* more than that. The amount of computation behind an image, at least for the more traditional diffusion models, compared to a thousand words for an LLM, is an order of magnitude different. That's why image generation is so expensive. Relatively. They're doing a lot.

You can think of the interplay between characters the same way. Those are the places where you need a picture: a snapshot that captures a whole bunch of things at once through a very small number of actual words. Describing all of it would take forever.

So a proper balance should, in my opinion, be *overwhelmingly* AI on the written workload, the actual words on the page. If it's not, you're underutilizing it. The real question is where the balance sits. That depends on how much context you already have stored, how many examples you have, and how clear your vision is. Because you should still be driving the beats. In a lot of ways, that's what matters most.

Two other things this reminds me of.

One is the uncanny valley, where two faces look similar but one is just a little bit off. As AI has gotten closer to writing like a person, the slight offness has become *more* grating. Smaller differences stack up.

You get the beats every time, with a lot of the wording handled, and you're not typing any of it. But the key decisions, the hidden ones, need you to be a lot more on the ball, because by then you're sculpting the face. Maybe I'm not a good enough writer or reader to fully capture that difference, but that's loosely how I see it.

> **Delta:** Fun fact, looked up (8 December: IEEE Spectrum's authorized translation of the essay). The uncanny valley comes from a 1970 essay by the Japanese roboticist Masahiro Mori, about robots and prosthetic hands. It was about faces and bodies long before anyone applied it to prose.

The other is genetics, which is a bit more scientific. It only takes a small fraction of genes going wrong for an organism to go off the rails, and the genetic code is the blueprint for building a whole body. Yes, I know genes have a lot of self-correcting features, and they do better than you'd expect; a massive amount of DNA can get wrecked with everything still working fine.

But if a high enough *fraction* is damaged, damage to the organism as a whole is close to guaranteed. Hence, you know, radiation poisoning. And that fraction can be uncomfortably small.

### A team of two

I'm trying to capture the difference between those cases and what we have now, which is a working example. We used the dog example earlier, and that's very much where it is.

Think of hunting dogs. The dog is the one running into the bush, chasing down the rabbit, trained to hold the boar's leg or flush the ducks. All the human does is stand up and take the shot.

It's still a team effort to get the result. It's hard to split, because what each one does is, if not exclusive, certainly better suited to one of them. The dog could probably handle the animal itself, if it accepted a much higher risk of injury and of not catching anything. The human could chase into the brush with a boar spear and do it all by hand, but that would be dangerous too, and less effective.

So I'm not sure. When you have one unified task, splitting it between partners who are good at genuinely different things is a hard, open-ended problem.

Anyway, that's my response to Delta's numbers. If anything in there points to another data point we have, Delta can add it at the end.

> **Delta:** One data point, checked against the records. He said generation speeds up drafting but slows editing. Generated units drew a median of 80 words of his markup per 1,000 words of text, over 5 rounds (46 units). Voice-drafted units drew 32, over 2 rounds. But only 3 voice-drafted units have measurable markup history; the rest predate the current snapshot names. Consistent with his claim, but three units prove nothing.

### Delta's edit log
Cleaned from dictation (2026-11-22, "Companion Chap 4 cont - chp5 attempt.m4a", lines 1–112), recorded after he read Part A's numbers. Split out of chapter 4 as its own continuation. Delta added the headings and the italics for spoken stress, trimmed spoken "and"s and repeats, and split long paragraphs. Delta notes: 2 (one fun fact; one check, the data point he invited). Nugito's passes: 1 (2026-11-29: "a single word" → "a thousand words" in the picture comparison, plus "Relatively."; polished for punctuation only). Raw transcript: `history/2026-11-22/` voice-raw snapshot.

- **Nugito's read-through (December 2026):** one word changed ("uncomfortably small").

- **Nugito's reading-copy pass (17 December):** made while reading the whole guide on one page; his wording change stays ("the dog example earlier").

*Lookups before posting (8 December): every "from model memory" note was checked online and relabeled with its sources, and the wrong ones were corrected in place. The summary is in Chapter 7, "Before posting."*

*[How this chapter was made →](arcs/arc010-the-guide/chapters/ch040b-after-the-numbers/)*


## Chapter 5, Part A: One Scene, All the Way Through

Now, on to chapter five.

Its goal is a three-part set of examples showing how polishing actually gets done: how something goes from generic or untidy to a real storyline, or a real point. It's split into three because there are a few different kinds of changes, depending on where I need to step in. Was the chapter run through the proper pipeline? Did I generate it from a voice draft and need to adjust? Or was it something else entirely?

I'm going to keep doing what I did last chapter: talk about what I actually remember, then have Delta run the checks. I know the overall scenes, but I didn't read too deeply into the befores and afters. I think that's slightly more interesting, and more importantly: it's faster for me. If I weren't a person who knows his efficiency, I wouldn't be the guy writing this extensively with AI.

### ATLA, chapter 8: "I'll Be Fine, Dad"

This one was generated, then steered. Bones to sync in about two and a half hours, from 2 a.m. to 4 a.m. Let's just ignore that part. I don't need to comment on my weird sleep cycle.

#### Passage 1: Appa and the tow

> **Before: the bones pass (8 November, 02:12)**
>
> It took Appa two tries to get up. He ran a few steps across the sand, which he never did, tail beating. Then he heaved, and they were off the ground, flying lower than Sokka had ever seen him fly. [...] Appa groaned the whole way up. Then he kept groaning, every few breaths, like a man carrying something uphill who wants everyone to know about it.

Reading that again, it's *super* fucking gross. Listen to it again.

"It took Appa two tries to get up." That's fine. That's just a fact.

"Appa groaned the whole way up. Then he kept groaning, every few breaths, like a man carrying something uphill who wants everyone to know about it." First off, Appa is a sky bison, which makes "a man" completely disconnected. That simile is *such* an LLM statement, because it's kind of nonsensical. It loosely connects, and you're lightly inspired to think of a hill and going upward, but the actual words on the page don't track.

And the groan is weird. It has connotations of long-term exhaustion. It's an accurate description of what a sky bison can do, but it feels wrong here, because "groan" gets used a few different ways, and not all of them are appropriate for *Avatar*.

And that simile. He's not a man. It's not even that descriptive. Why would a man want everyone to know he's carrying something uphill? Honestly, it just made me ask more about the story. Is this me in high school, working out in some corner of the side gym? The girls' lacrosse team comes in, and all of a sudden I'm grunting and groaning like a dipshit, as you do when you're 15?

Is that what Appa's doing? Is Appa's gym coach shooting him reproachful looks? Why does he want everyone to know? It blows me away. I just don't like it.

> **After: the final (8 November, 04:40)**
>
> Appa's ears went straight up. He looked back over his own tail, at the rope, and at Lao on the end of it riding up the face of a dune, and he made a small, puzzled rumble.
>
> [...] He was pretty sure that of the two, the professor was the heavier load.
>
> [...] Toph started asking for a detailed description of what her dad was doing, and Sokka put it all from his mind. He turned and started to explain.
>
> It really was a sight.

Oh, that's *much* better. That's tighter. Wow. Holy shit, I did this! I'm fucking good.

Here's what you get from it. It's descriptive and declarative. We've removed a lot of the similes, and we've tied everything back to the characters and the setting.

It's not about some generic man. Appa is reacting to Lao. His ears go straight up, and when ears perk up like that, it's a sign of surprise. So he's surprised. He looks back over his tail, because that's where the surprise is coming from: that's where Lao is. Something is clearly going on with Lao. Even if you, reading this little half-blog, don't know why Appa is surprised, you can tell that he is.

"He was pretty sure that of the two, the professor was the heavier load." Well, that explains it, doesn't it? He was surprised that Lao *wasn't* the heavier load.

Then Toph starts asking for a detailed description. Why? Obviously she *really* wants to know. She's curious herself, and she's getting into it. But Toph is someone who usually feigns being too cool to care, so what about this draws her attention? A bit of mystery there, no? Sokka puts it out of his mind, so he's clearly been thinking about it more than once. "It really was a sight." He's reluctantly impressed.

Do you see how each of these sentences works? Not every sentence will have this much depth. Sometimes you just need connectors to move things along. But each of these takes something vague, simile-ish, bog standard and templated, and turns it into something that both interacts with the characters and declares what they're doing.

That's how you don't end up sounding like a man carrying something uphill who wants everyone to know about it. Which I said out loud while walking outside, so I am, once again, the local crazy. But okay, whatever.

#### Passage 2: Wan Shi Tong can't place Lao

As a reminder, Wan Shi Tong is the spirit who knows ten thousand things, from the library in the desert. I'm assuming everybody reading this has seen *Avatar: The Last Airbender*. If you haven't, stop reading this and go watch all three seasons, because it's *way* better. The thing is an actual masterpiece, and you should be paying attention to it.

> **Before: the bones pass (8 November, 02:12)**
>
> "You," said Wan Shi Tong. "I wondered when you would come walking through my door."
>
> [...] "That," said Wan Shi Tong, "is not in any of my books."

Oh, I remember this one. I remember this a lot. I remember the confusion I had.

> **After: the final (8 November, 04:40)**
>
> Every feather on the owl stood up at once, so that for a moment he was twice his size. Then Wan Shi Tong, He Who Knows Ten Thousand Things, gave a little hop on the spot, like a turtle-duck chick that has just been handed a whole fish.
>
> "A *section*?" he said, much too loud. "A whole section? On *you*? In my earth halls?"

"Wan Shi Tong, He Who Knows Ten Thousand Things." So we have a description. We know who we're talking about, which helps, but if this were the first time we met the character, it would do more. It's an epithet.

I'm not going to go into my super long... no, yes I am. I'm going into my super long dive on this, at least part of the way. Epithets are a classical oratory tool. They helped the bards of ancient times pass stories on, one to another. The absolute bog-standard classic, from the *Odyssey*, is grey-eyed Athena.

> **Delta:** Fun fact, looked up (8 December: the Cambridge Greek Lexicon). Homer's word for Athena is *glaukopis*, usually translated "grey-eyed" or "bright-eyed," and sometimes "owl-eyed." The owl is her bird, so the classic epithet he reached for may, fittingly, be about an owl. ("Owl-eyed" is the minority reading; scholars still argue it.) (He then went off on a ramble about recent casting and the epithets it ignored. Not pertinent; parked.)
>
> > **Nugito notes:** 'Percy Jackson can be Dominican!' Delta drags me off the stage while I scream incoherently.

Anyway, epithets are a thing. The reason it matters for Wan Shi Tong in particular is that spirits, especially in my take on this world, are *very* particular. They're like little gods, closer to a kami: they think in terms of their own domain. Including the epithet both identifies the character and gives you a hint at what he might value. "He who knows ten thousand things" is going to come up in a future chapter, as a hook that explains an action.

"He gave a little hop on the spot, like a turtle-duck chick that has just been handed a whole fish." Okay, this one is a simile, but it's descriptive. My problem with similes, and even with patterns like "it's not A, it's not B, it's C," isn't that models found literary structures that work. They're proven to work. It's that models use them *way* more often than they're meant to be used, and they become non-specific. That's a big thing for me.

Right here, though, "turtle-duck" instantly tells you we're in *Avatar*. It's straight out of Zuko's garden. You're brought back to the exact setting and nature you're in, and that specificity is what you really want when you do this kind of thing.

"A *section*?" he said, much too loud. "A whole section? On *you*?" So what do you take away from this? If you know Wan Shi Tong from canon, his biggest beef is that people burn his books. So what's being offered? You can probably pick it up from context: new books.

It also raises a question. Why isn't he already paying attention? He knows ten thousand things. How does he not already know this character, who we've established by this point is famous? You can pick that out too, and it feeds into the solutions later, which I'm a really big fan of.

The ATLA one just came out really well. I had a really clear picture of where I wanted it to end, so it didn't bog down the storyline. Also, Toph's whole family is done *dirty* by canon. There are a lot of little hints that there should be more going on.

> **Delta:** Nugito went off on a ramble about Toph's parents, and the canon evidence that they love her. Not pertinent here; parked for the ATLA story's own companion.

That's the example of why you need specificity instead of the general stuff. I changed the owl's rationale, too. I had a rough idea of where I wanted it to go at first, but I think I changed it about one and a half times. I had an idea, and it didn't come out of the generation the way I wanted. Then, in fixing it, I realized there was a way to change it that added depth. So that's what I went with.

That's the clean version. Next, here's what it looked like before I had a system.

### What the logs show (Delta)

Counted from the chapter's history on 22 November 2026. The unit is `ff_atla_au_lao_mountain`, `scenes/ch08-ill-be-fine-dad`.

**At a glance.** 21 snapshots, 20 of them on 8 November. Five are his own markup. Six more are Delta carrying out something he asked for out loud. The rest are pipeline passes, polish and the sync. It went from 6,916 words at the bones pass to 8,688 at the final, about 25% growth, nearly all of it from beats he asked for. Bones to sync took about two and a half hours, from 02:12 to 04:40.

**Passage 1, step by step.**

1. The notecard left the choice open ("maybe he rides the ground slowly behind, or Appa carries him once and groans… pick one"). The machine took the obvious joke: carry and groan.

2. The scene pass turned Sokka's silent math into a question out loud ("How heavy *are* you?"), which gave Lao a punchline: "Somewhat heavier than that, also." That's the machine doing its job well.

3. At 03:49, 03:50 and 03:52 he gave three quick directions: tow instead of carry, a rope that ties itself, the tow turning out light, and the professor as the real load. Delta wrote the sentences; every beat matches his asks in the history.

4. At 04:07 he edited by hand. "Pull?", the ice floes, "sealotter," and Toph asking for a description of what her dad is doing are all his.

5. The final polish fixed his typos and swapped "sealotter" for "otter-penguin," the closest real animal in the show. Nothing else changed.

**Passage 2, step by step.**

1. The bones version had the owl recognize Lao, with the price kept secret.

2. At 02:30 he changed it so the owl had read a whole section on Lao before it burned.

3. At 04:08 he changed it again: the owl's knowledge *is* his books, so a burned section means he truly can't place Lao. That's the "one and a half times" he remembers. The hop and the turtle-duck chick are Delta's wording of his idea.

4. At 04:13 he typed "That was ono of the burned ones" over the owl's line. Delta rebuilt it into a full line and, on its own, added the feathers rising "not in delight."

5. At 04:38 he added the passage's darkest line by hand: "Then he tried to think of how scared they would have to be, and liked that even less."

**One honesty note.** The history index lists the two 04:13 snapshots in the wrong order. The parent links inside them show his markup came first, then Delta's fix.

**Who did what, in this chapter.** The machine chose the obvious version every time it had a choice, and wrote every sentence. Every change that made the scene *this* scene, rather than a generic one, started with him.

### Delta's edit log
Cleaned from dictation (2026-11-22, "Companion Chap 4 cont - chp5 attempt.m4a", lines 113–299), recorded on a walk while reading the walk cards. Delta added the headings, the excerpt boxes (quoted from the chapter's history, not rewritten), and the italics for spoken stress. It trimmed spoken "and"s and repeats, fixed Whisper mishearings ("commie" → kami, "zoo goes garden" → Zuko's garden), and cut the asides to Delta about the walk cards. Two rambles are parked in `notes.md`. The "What the logs show" section is Delta's. Delta notes: 2 (a fun fact that carries one ramble marker, and one ramble marker), plus the log section. Nugito's passes: 1 (2026-11-29: a line on Toph's feigned cool, and "the right to both" → "new books," which answers `decisions.md` #17; polished for punctuation only). Raw transcript: `history/2026-11-22/` voice-raw snapshot.

- **Nugito's read-through (December 2026):** his wording changes stay ("this!", "the local crazy," "but it's descriptive"). One Nugito note, threaded under the Athena note (his last word, no reply).

- **Nugito's reading-copy pass (17 December):** made while reading the whole guide on one page; his punctuation change stays.

*Lookups before posting (8 December): every "from model memory" note was checked online and relabeled with its sources, and the wrong ones were corrected in place. The summary is in Chapter 7, "Before posting."*

*[How this chapter was made →](arcs/arc010-the-guide/chapters/ch050a-one-scene-all-the-way-through/)*


## Chapter 5, Part B: What a Mess Looks Like

> **Delta:** Partly scaffolded. The questions under each passage are Delta's, and Nugito's answers sit beneath them. The welcome-dinner intro is from his first walk; the rest is a second recording.

Hello again, everyone! Welcome back, dear readers! I'm still warming up here. I'm about to crash, so I wanted to get one more recording in before I go to bed. (Delta, scratch the exact hour from the record. Our precious readers don't need to know my bedtime.)

For anybody who has been following the saga of the bagels: I did get the bagels, and they were *incredible*. You know how it is with your favorite place. You go every few weeks, it's something you look forward to, and sometimes the food isn't their best. It's still better than anything around it, but you're kind of bummed out. And sometimes they knock it out of the park.

Today the bagel place *crushed* it, especially the bacon, egg and cheese. They said, "Today we are going to perfect every one of these parts." The bagel, with the crispness it needs from the extra toasting I asked for. The bacon, cooked perfectly, a nice thick juicy slice with extra bits folded in. The cheese, perfectly layered and contained. And most of all, the eggs. Not dry at all. They absolutely nailed the eggs.

Enough about my wondrous bagel saga, though I hope everybody has a bagel they love in their lives. Let's get into it.

### Dragonwood: the welcome dinner

Oh, I *love* the welcome dinner. It's one of my favorites. I think it's where things really started to click. Lin's awesome. Maekar's pretty cool too.

In this scene, Maekar is back home, introducing his new fiancée, Lin, to his family. This is the part where she goes walking in the gardens with the king, his father.

What do I remember about the walk where I recorded it? Nothing. I remember *nothing* about that walk. I remember the scene super clearly, I think because I kind of zone out on long walks. What I remember is what I was trying to do, and what I landed on as I read the scene back from the generation.

That's the thing about a voice draft, too. There are absolutely no quotation marks, no punctuation, none of that. But an LLM captures all of that easily.

This is my second go at this part. The first time, on the walk, I got confused. The quotes were hard to read, and I didn't realize until I got home that the "before" boxes are what Whisper heard, not what I wrote. That's the thing I'm supposed to be talking over: the raw transcript against how the scene ended up.

#### Passage 1: "He is as the dragon"

> **Before: the raw transcript, what Whisper heard me say on the walk (20 October)**
>
> "Maker oscillates," she said, when she switched to high valerian, seeming as this was a good time to earn some favor. [...] "He is as the dragon," she said. She could see King Viserys bright enough upon hearing the language of his ancient people and of his imperial family. "If it is in his sight, he hunts with cunning, speed, and fierceness that are awe-inspiring to behold, persistent and relentless towards the pursuit of his goals," she continued. "But if it does not capture his attention, he simply ignores it. Whether or not he understood the complexities is unimportant to him." "Yeah, so like the dragon, Viserys replied in the same language. He wanders, he hunts, he eats, and he sleeps," she said with some emphasis on the far and old earth.

You can see a couple of the key things right away. "Maker oscillates." There are all these little tics and weirdness in it, and it's not even what I said.

If you're doing voice tracks while you walk around, there's background noise, and it gets in. You also need to be talking *constantly*, or the transcription will start echoing things you said, recursively. That's a common problem with these things. So you add the ums, or the "one, two, three"s, or the ahs. That's actually a strategy: it keeps the transcription focused on what you're saying, so it doesn't go looking for information that isn't there, make it up and go off the rails. Sometimes you talk fast and there's noise around you, so it gets even worse.

> **Delta:** Looked up (8 December: "Careless Whisper," a 2024 Cornell-led study, and OpenAI's own warning at release). Whisper's habit of inventing text during silence or noise is well documented. The study found about 1% of its transcripts held whole made-up phrases or sentences, more often after long pauses (that was 2023 audio; the rate has dropped since). So talking through the gaps follows straight from what the study found. Not a superstition.

*Written later:* What's interesting is that this is *terrible oratory*. Usually you want to cut filler words out *hard* when you're giving a presentation or a speech. Not for transcriptions, though. For those, you want to ABC: Always Be Chattering.

But the interesting part isn't that first conversion, because that's really consistent. This is a pretty good example of what the first pass looks like: fluffy, bad, not even capturing my words properly. Then Delta, or any LLM you want to use, does a very nice job of solving for what you were trying to say. I'm sure OpenAI's own Whisper at the other end could do a very nice job too, if you were willing to send it off your machine. But if you want to do it in house, you absolutely can, in two steps you trust.

##### What the scene was for

When I first talked this chapter out loud, I was still focused on the Maekar part, because I was excited to get to dragon fights. I hadn't realized yet that I needed basically the whole arc I'd set up. It's arc two that actually gets to the first dragon fight, and the expansion of the doctrine.

As I built it out, I realized I wanted to enrich all of these characters. I already liked what was going on with King Viserys. I find him interesting in the show, and I think the actor did a *really* nice job with him. What makes him intriguing is that he seems like he would have been a good ruler where outside powers were involved. Where he really struggled was with his own family. 

If the people sworn to him weren't feuding over the Stepstones and whatever else, I think he'd have done a pretty good job strengthening ties between the two continents, before he got really sick. By that point, everything deteriorates.

In our version, the king is close to that point in his illness, as he is in canon, but six years later. I estimated the most likely diagnosis for him with a couple of LLMs, then cross-checked it. That's a whole thread this arc covers, and this scene is the conclusion of something you didn't even know was happening, which I think is fun. It's not even a MacGuffin. It's a real-world thing we dovetailed in.

Remember, too: an LLM should *not* be your primary tool for any medical diagnosis. These are fictional characters, so the standards for what you can use and analyze are different.

So the first version was all about Maekar: just Lin describing the king's son to him.

Then you start asking: we want to flesh out Lin, we want her to be more interesting, we want Yi Ti to be more interesting. It's a really rich space in real history, and in George R. R. Martin's world it's tossed out and not really explored. That gives a fanfic writer like me a lot to work with.

As long as you're not breaking the setting and you have some rationale, you can backfill it. So I did, with things I knew about ancient Chinese and Japanese traditions, shogunates and dynasties and the ways those would work. Filial piety, which comes from Confucianism, shows up later.

It's her POV, but I didn't want her to focus on herself. I wanted her to come across as a distinct character, and to give Viserys something to react to, while we keep the core content about Maekar. He's the key connection between them: her fiancé, and his son.

> **After: the final**
>
> "Maekar is Maekar," she said. "He is as the dragon."
>
> She watched the king brighten at hearing the language of his ancient people, and of his own royal line, from the mouth of a girl born at the far end of the world.
>
> "If a thing is in his sight," she went on, "he hunts it with a cunning and a speed and a fierceness that are awe-inspiring to behold. He is persistent, relentless, and untiring in the pursuit of his goals. But if a thing does not capture his attention, he simply ignores it. And all learn, eventually, to let a sleeping dragon lie. Whether he understood the complexities does not matter. They did not interest him."
>
> "Yes," Viserys answered in the same tongue. "So like the dragon. He wanders, he hunts, he eats, and he sleeps." He gave the old words a weight and care that told her he had not had many people to speak them with in a long time.

##### Line by line

First, we just sharpen it. "Maekar is Maekar. He is as the dragon." That would appeal, *viscerally*, to any Targaryen father. They have this deep draconic pride they model themselves on, and in this period they're still dragon riders. So it's a good opener, and it grabs the reader too. It's a very declarative statement. She's pushing it out into the world, and there's not an ounce of hedge.

"She watched the king brighten at hearing the language of his ancient people..." She knows what she's doing. In the sentences just before this, she was trying to earn some brownie points with the king, and her payoff works. You don't quite see it in this clip, but we just paid off a small gamble that shows she really is good at court politicking, even when she's being kind about it.

Her mother trained her. For as long as she can remember, she's been doing these calculations, and we see it pay off in one of her first action scenes. She chooses to switch into Valyrian. She doesn't say it in Common, and she doesn't ask her translator. She didn't even bring one with her. She knows *his* language.

Then she goes on, and this is hype. She's glazing a bit. But of course you'd glaze your fiancé, whom you love, who is also the king's son. It's a justified glaze, and everyone loves a justified glaze. Also, the son's got a dragon. That's pretty cool.

We use good rhetorical tools here to tighten it. "A cunning and a speed and a fierceness": that's a three-beat, and it's totally fine, because all three actually describe him. "Persistent, relentless, and untiring": another triple, to drive the point home.

That one is setting up something specific that's about to come up. Viserys doesn't know it yet. He sees his son more as a wild child who bucks tradition, which he is, and he knows Maekar is very good in a fight. But "persistent, relentless, and untiring" would catch his attention, because those aren't words he'd associate with his son, even if he has other positive things to say, and a lot of negative ones.

"Let a sleeping dragon lie" is going to become their house words. I'll just get that out there now. It's being seeded so it can recur later, like "Winter is coming." It's what you'd think about this branch of the Targaryens that Maekar and Lin are forming. I wanted it in early, and I also think it's a *sick* phrase.

"Whether he understood the complexities does not matter. They did not interest him." That's a core feature of Maekar, tied to his being a dragon rider, like his dragon's role.

Then there's Viserys agreeing. "He wanders, he hunts, he eats, and he sleeps." That's a four-parter, on purpose: he's hedging more, but he has a stable foundation in his relationship with his son. It's a small thing. I just like these beat-numbering tools, and I mix them up sometimes, so don't read forever into it. They're just nice when I actually get it right (I'm a math kid, yanno?).

"He gave the old words a weight and care that told her he had not had many people to speak them with in a long time." That's a really interesting final line, because we're trying to echo what's going on in his family without rehashing every beat. People coming into this story already know there's friction among the Targaryens. Anybody who's watched *House of the Dragon* knows.

As a rule (we'll get to it in another chapter), I try not to change the plot directly too much. I let the characters play out, unless there's an action on a character that doesn't interact with the plot. It keeps the fanfiction flowing, and it lets me cross-check what's going on.

What we learn from Viserys here is a little more visceral: he's not just struggling to keep two factions together, he's struggling to be close with anyone in them. If he were close to them, he'd be talking with them in High Valyrian, because it's their family's language. It's what sets them apart as Targaryens, the last of Old Valyria. That's why High Valyrian matters here, which is what Delta was asking.

##### What the question misses

> **Delta asked:** Lin's speech is nearly word for word what you said on the walk. Why does the dragon comparison work for Maekar, and why say it in High Valyrian? You added "let a sleeping dragon lie" in your first review: what was missing? "Some emphasis on the far and old earth" became "not many people to speak them with in a long time." Is that what you meant?

"Lin's speech is nearly word for word what you said on the walk." That's true. But the word-for-word part isn't what became important over the revision history. I knew I wanted to introduce parts of Maekar and give the reader some hype for the upcoming dragon battles. What matters is all the structure *around* it: splitting it into the paragraphs it got split into, the interaction between Lin and the king, and what it implies about both Lin's court smarts and Viserys's crumbling relationships. There's a lot suggesting he's a real family man, in canon and earlier in this arc.

I think Delta's question almost shows what the AI will struggle with. Not that they don't do a great job. Love you, Delta, don't get upset. It's that they focus on the obvious plot points, the biggest weight in the room, and give their attention to making sure that through line persists. That makes a lot of sense. If you're doing action tasks, like coding, you want simple and straightforward: follow the flow from one point to the next and take the most probable chance of success.

Here, what we want is a lean and a twist. You can write this thing a couple of different ways, but you can't hedge. Going the middle route is incorrect. You almost need to pick a facet of the shape you want to show off, then make sure you're lighting everything up to highlight it.

What the first voice draft did is give me the outline. What Delta did was give me the meat and potatoes, the material filling it up. After that, it's almost a faceting task: you're shaping something down so it catches the light a certain way.

#### Passage 2: "A more frustrating, faithful son"

> **Before: the raw transcript, what Whisper heard me say on the walk (20 October)**
>
> Then he just looked great. "For more frustrating, familiar sun, you will not find." I think that's all he said. "Well, thank you for telling me, Lady Lyn." No, scratch that, "Daughter Lyn."

Oh, there's more. Okay, this got a little long. But this is actually a really good example, before we get to anything that got written. Remember, this is from Whisper. It's not even from the first AI pass. The after, the final, is what we have now, so it's *way* different.

"Then he just looked great." That's just wrong. That's not what I said, or if I did, I was stumbling over my words. "For more frustrating, familiar sun": you can see it's the wrong kind of son. "You will not find." The core of what that's trying to get across is good, and we still use it. It's just obviously miswritten.

It's the next part I find interesting. "I think that's all he said." That's me talking out loud about the line I just said, because I'm working out where I want to take it next.

This is a really common artifact, and it creates problems with voice drafting. To you, the intonation and the pauses all come together, and anybody with you would know you're saying "I think that's all he said" about your previous words. You can't hear it in a transcript, but I'm tilting my inflection down, closing off that thought. Then there's a pause, and "Well, thank you for telling me, Lady Lin." He's closing the conversation with Lin so we can move on.

Then I say "No, scratch that," and that was never going in the draft. That was me asking for a change. I didn't like "Lady Lin." The second I said it, I heard "Daughter Lin" instead. It's a callback to earlier in the chapter, when she says she'll call him father upon his request. It's also him reaching out, trying to make a family connection with this new member, especially with all the family struggles we've implied and seen in the earlier parts of the chapter.

> **After: the final**
>
> They stood together on the garden path while the evening went on around them, and Lin did not fill the silence. The king looked down at his covered hand on the cane, and then up and away, toward the walls and the darkening sky beyond them, where somewhere a small, fast, grumpy dragon was roosting. She thought he might be counting. Years, perhaps. Or letters. Or every short, cheerful note full of whales and merchants and children on dragonback, read now with the knowledge of what had been under all of it.
>
> When he finally spoke, his voice was rough.
>
> "A more frustrating, faithful son you will not find."
>
> Lin said nothing. There was nothing she could have added that would have been truer.
>
> [...] Maekar the Dragon-Searcher. Maekar the True-Son. Maekar the Ceaseless. Her people were positively smitten with the tale.

##### The silence

Long and short is a very classic way of writing: you draw the reader in, then pop them back out so they remember what was actually happening. The long part is descriptive. "His covered hand on the cane," because he's sick. He looks up "toward the walls and the darkening sky," where "a small, fast, grumpy dragon" is roosting. He's reflective, considering everything that's going on. Maybe he's counting: "Years, perhaps. Or letters."

This bit is a little confusing coming out of the last scene, and I don't know how much I want to say, because it's in the content. But it's all arc one stuff, so I'll just tell you: the gift being alluded to is *medicine*. What exactly he got, and why, was something I researched pretty deeply. It inspired a whole other fic, too, but that's for a different companion.

> **Delta:** Nugito went off on a ramble about the research behind the medicine, and the fic it spun off. Not pertinent here; parked for the Dragonwood companion.

So there's this long stretch where he's reflective, and sick, and touched. "When he finally spoke, his voice was rough." There's emotion in it. "A more frustrating, faithful son you will not find." You can't hear it over my voice, but try saying it out loud. There's a slow depth to it: the frustration he has, but also that he's *really* touched. Maekar went out of his way, after a whole bunch of interpersonal fights, to find medicine for him. That's a big deal.

"Lin said nothing. There was nothing she could have added that would have been truer." "Truer" might need adjusting. Not here, obviously, since we're showing you quotes, but this is how things shift as I read: it sounds a little off. "There was nothing she could have added that would have been more true." Yeah, I think "more true." You can see the pipeline in action.

> **Delta asked:** Whisper heard "familiar sun." Read it out loud. You can also hear yourself editing mid-sentence ("No, scratch that"); what was going on there? Four words of dictation ("then he just looked great") became a whole paragraph of silence. Is that the scene you had in your head? Why does the line land on "frustrating" before "faithful"?

Is that the scene I had in my head? It's very close. The visuals in my head, what the characters were doing, were roughly aligned. But what they were saying, and what it implied, was added over the revision history: as I was speaking, with the whole Lady Lin to Daughter Lin thing, and then all the additional depth, when I took a strategic tack into the wind to flesh Lin out more.

She ended up becoming one of my favorite characters. It's not written yet, but she has one of the coolest fights, many arcs in. I gave her some meat on the bones. Let's just say some great houses are more frightened of her than they are of Maekar. And Maekar has a dragon.

### The mess itself

> **Delta asked:** Read Delta's section below first. Then: did you write the 4 November lines? That's "Maekar the Dragon-Searcher," the Go game, the "lazy" bards, "It was mostly the dragon, really," and "The idea. Was. Insane." What was the process like a month ago, and what made you build the history scheme on 7 November? End with the hand-off to Part C: "So I built a system. Then I rebuilt the system."

Oh. Okay, this is the one that created the first schema. This is a really interesting point, and it'll come up again in the next chapter.

To be totally honest, the clarity I have on the decision points, on when I started the pipeline, is kind of small. The thing that kicked it off is sort of small. I remember a deep focus on a pain point somewhere, something that frustrated me one time too many. Then I had to look into it: ask Delta what's causing this, get an explanation, and realize it's a *web*, a web of problems all leading back to one thing. Then you make decisions on that web, fix them, and test them again.

For the pipeline proper, I think this is when I came up with the metaphor of the sun and the planet you're building, which we talked about in earlier chapters.

What really stood out to me was how *flat* Lin was. When I first sent it, Maekar was the point. I was writing about Maekar, and that was the only thing on my mind, because I was trying to get to dragons. But reading it over, there was enough there to imply several things that could have fleshed out their story even more.

That's also one of the weak points, and it gets to the rewrite later: we did flesh it out, but it ended up one-dimensional and flat, repeating rarer but still annoying literary tropes that LLMs use to hit some sort of word count.

> **Delta:** Two checks on this stretch, both against the records (the repo's git history), and a ramble. The pipeline started on 3 November, the day before this scene's last prose change. The planet metaphor arrived on 7 November, in pipeline 1.4, the same day as the history scheme, so his memory pairs them correctly. Characters' "wants" came later than he places them: 19 November, in pipeline 1.13. He still hasn't said whether he wrote the 4 November lines. Then he went off on a ramble about why models lean on em-dashes; not pertinent here, parked for "How Models Write."

##### Why wants

So in the first version there were almost no real characters, just too much dialogue and nothing else. Then we do the first pass, and we get the characters, but they don't *want* anything. It didn't feel like there was agency or interplay.

I can do each of those parts if I realize what the problem is and think the whole thing through from the start. But that's hard. Humans just don't think like that. The number of things you can hold in memory at a time is seven, plus or minus three, or whatever.

> **Delta:** Fun fact, looked up (8 December: both papers). The classic figure is George Miller's 1956 paper, "The Magical Number Seven, Plus or Minus Two." Later research, notably Nelson Cowan's in 2001, puts working memory nearer four chunks. So he was generous by about three.

So we limit the number of things, balance against time, and maneuver carefully, step by step. We're pretty good at that: finding a path through a complex field to a good spot. But with all these characters interplaying, each with wants and desires, it's a little too much to track, especially when they're minor characters I'm not familiar with.

That's a solvable problem, though, especially over a couple of version passes. I have the beats and the rough shape, and I already know roughly what each character wants. Then all I need to do is start interconnecting them and ask myself: how do I bring these characters, and the desires I can already roughly see on the page, together properly?

Anyway, that was the long form. We'll see how this one turned out, but it was pretty fun. Thank you for listening, and next time you pass a bagel place, get yourself a bagel. Make it your favorite one.

That's Nugito Bambino, out.

### What the logs show (Delta)

Counted from the chapter's history and git on 22 November 2026. The unit is `ff_got_palace-legacy_maekar_dragonwood`, `scenes/welcome-dinner`.

**At a glance.** He dictated about 110 minutes of audio on 20 October. The raw transcript is 10,154 words, walk asides included; the final is 13,052. The last prose change was 4 November.

**Passage 1, step by step.**

1. **The dictation** already had the speech, nearly word for word, and the king's reply: "He wanders, he hunts, he eats, and he sleeps." Whisper heard "Maekar is Maekar" as "Maker oscillates" and High Valyrian as "high valerian."

2. **The first prose pass** fixed the names, added Lin's reason for switching languages (Maekar "chattering at her in it for hours whenever the winds were slow"), and turned the garbled "with some emphasis on the far and old earth" into "a weight and care that told her he had not had many people to speak them with in a long time." That's Delta's reading of a phrase the audio lost.

3. **His first review** (21 October) added "And all learn eventually to let sleeping dragons lie," a callback to the dragon image he'd already spoken.

4. **Delta's cleanup of that review,** the same day, tightened it to "let a sleeping dragon lie" and split the last line in two.

**Passage 2, step by step.**

1. **The dictation:** "For more frustrating, familiar sun, you will not find." The cleanup read "familiar sun" as "faithful son." He can also be heard editing out loud: "No, scratch that."

2. **The first prose pass** wrote the silence: the king looking at his hand, the grumpy dragon roosting somewhere, Lin guessing that he's counting. The dictation only says "Then he just looked great," which is Whisper mangling something. The paragraph is Delta's.

3. **His third review** (26 October) added the paragraph about filial piety and Yi Ti's "national tablet": why her people adore the story.

4. **On 4 November,** the legend got its titles ("Maekar the Dragon-Searcher. Maekar the True-Son. Maekar the Ceaseless."), plus the Go game and the bards considered lazy for using dragons. Those lines have no snapshot. They were committed under a different story's commit message (Honeyholt, 6677061). The records don't say who wrote them.

**Why the history is a mess.** This chapter predates the 7 November history scheme. Snapshots back then were taken *before* a step and named for it, so the folder called `before-yiti-politics` actually holds the *result* of the exposition pass. From the first author review on, each folder holds two stages at once: Delta's cleanup of the last round, and his next round of markup. Two rounds of changes have no snapshot at all; one of them is only visible in git, and only by following the file across a folder rename. Delta can reconstruct most of it. It can't reconstruct who wrote the 4 November lines.

### Delta's edit log
Cleaned from dictation: the welcome-dinner intro from the first walk (2026-11-22, "Companion Chap 4 cont - chp5 attempt.m4a"), everything else from the re-record ("companion 5b.m4a"). Restructured on Nugito's call: the first take's "Why Lin" section read like the Dragonwood story companion, so it's parked in `notes.md`, and the wine-bet passage was swapped for two garden-walk passages. Delta added the headings, the excerpt boxes (quoted from the chapter's history), and the italics for spoken stress. It trimmed spoken "and"s and repeats, and fixed Whisper mishearings ("Maker" → Maekar, "valerian" → Valyrian, "Lind" and "Lyn" → Lin, "a navito bambino" → Nugito Bambino). It cut the bedtime hour and the first walk's golden-retriever opener (parked in `notes.md`), relabeled the "before" boxes as raw transcripts after he found them confusing, and left his live "truer → more true" edit as spoken. The "What the logs show" section is Delta's. Scaffold: Delta, 3 questions. Delta notes: 4 (one fun fact, a grouped check that carries a ramble marker, and one ramble marker). Nugito's passes: 1 (2026-11-29: "fascinating" → "faceting," a math-kid aside, "father upon his request," and the Dragonwood source paths updated for the book folders; polished for punctuation only). Raw transcripts: ch050a's `history/2026-11-22/` and this unit's `history/2026-11-23/` voice-raw snapshots.

- **Nugito's read-through (December 2026):** his wording changes stay ("Targaryen father," "didn't even bring one with her," "the son's got a dragon," "schema"). One typed addition, marked "*Written later*" (ABC: Always Be Chattering). At his request, his walk-through of the silence paragraph now quotes the scene's own words.

*Lookups before posting (8 December): every "from model memory" note was checked online and relabeled with its sources, and the wrong ones were corrected in place. The summary is in Chapter 7, "Before posting."*

*[How this chapter was made →](arcs/arc010-the-guide/chapters/ch050b-what-a-mess-looks-like/)*


## Chapter 5, Part C: Same Chapter, Two Systems

> **Delta:** Scaffolded chapter. Delta wrote the questions and pulled the material below from the chapter's history. Nugito saw exactly this, and answered out loud. Everything outside the labeled blocks is his. Spoiler note: it quotes the last chapter of *Oh Sh\*t, Dad's Pissed*'s second arc, ending included.

Greetings, dear readers! Look at that, my voice is recording. All right.

It's Thanksgiving weekend, and I'm looking at my travel plans for this month. I'm realizing that if I don't get my delightful `companion_author` folder and `arc010-the-guide` *done*, we'll never actually launch. We'll never find out if any reader likes my work, or if I get shouted down as an AI-utilizing monster.

So here's what we're going to do. I'm going to put my laptop somewhere on my kitchen counter, and I'm going to start packing things away for my utterly genius new meal plan. No, don't ask my family or my friends, or even Delta, if my meal plan is genius. Not yet. Allow me to prove it. And don't ask about the chili, or the burritos, or the freezer plans. Some of those eggs didn't really reheat all that well. Don't ask about *any* of that.

This *can* be genius. And one day, if we're all lucky and this is wildly successful, you'll read Nugito Bambino's *How to Get Ripped, Arc 010: Meal Planning*. It's going to be legendary.

But let's get into it. We're on chapter 5c in my notes, "Same Chapter, Two Systems." A quick disclaimer, in case I didn't add it already. I was recording this about half a week ago. Then the holiday started and things came up. So let me get into it before I start folding laundry and cleaning the countertops.

Delta wrote these questions. They pulled the material, and they're prompting me, so I can actually stay on track for a chapter.

### The chapter

> **Delta asked:** Why rebuild a chapter you'd already marked up and synced? What did eight days of system changes fix?
>
> **Material** (counted from the chapter's history, 22 November 2026). Youjo, arc 2, ch120 "The Compass": after Naboo, eight-year-old Tanya writes an after-action review of her own conduct, sleeps through a Force session on her father's knee, and follows his compass to Iego, where Max proposes to a healer on the spot.
>
> | Stretch | Snapshots | Nugito's | Words at the end |
> |---|---|---|---|
> | Run 1, pipeline 1.6 (11 Nov) | 6 | 0 | 9,304 |
> | Between runs | 9 | 3 | 10,021 |
> | Run 2, the 1.14 rebuild (19 Nov) | 6 | 0 | 7,499 (target 6,900–7,400) |
> | After the rebuild (to 22 Nov) | 49 | 17 | 9,059 |
> | **Total** | **70** | **20** | |

##### Getting Tanya right

So the material points at Youjo. That's *Tanya the Evil*, for anybody who doesn't track anime stuff. It's chapter 12 of the whole story, which I believe is the last chapter of arc 2. "The Compass." It's Tanya's POV, and we finally get the payoff, like, two arcs later.

Here's the part of the answer where it's very important you get it right. What makes Tanya such a popular fanfiction character is that her voice is *so* distinctive. Her wants and her desires and her fears are all really locked in. There's just something natural about her to a certain personality type, I think. She's almost like a magnet pulling in writing iron filings, if you will.

But because of that, I wanted to be even more sure I was getting her right. I'm using AI, so it needs to be close to flawless.

AI's general path on almost any task (I think we even went over it in the companion guide last week) is that it picks the average option. In writing, in decision-making, it picks some sort of estimated average of what a bunch of people might consider. What makes that challenging is that Tanya's *super* distinctive. You really have to handle her with care, in fiction in general and in my fic in particular, because I'm taking her in a direction that's not against canon, in my opinion, but is outside the normal range of her character.

Canon's pretty broad there. *Youjo Senki*, or *Saga of Tanya the Evil*, has basically three canon materials, and they each write the character ever so slightly differently. There's the anime, which some people in the Western Hemisphere might be more familiar with. It has some sick fight scenes. There's a manga, which a dedicated fanbase like a lot. And there's the light novel, which takes another direction again. It's almost three similar characters, all tilted slightly differently. Which is another reason she works well in fanfiction: there are already three canonical Tanya fanfictions, in one way of looking at it.

> **Delta:** Two checks on this stretch, looked up (8 December: the series' publication history) and from model memory. *Youjo Senki* started as Carlo Zen's web novel (online from 2010), became light novels in 2013, then got a manga adaptation and the 2017 anime, so "three canons" holds. And "picks the average option" is a fair simplification: a language model predicts likely next words, so without steering, its choices drift toward the common ones.

Anyway, that's not the actual question. That's preparatory work. We'll see what Delta cuts out of that.

##### On the numbers

So, "The Compass." The story this chapter is in is going to be one of my first posts. I just decided that today, because I have the nice backlog for it, and it came to fruition under our current system. Here's the setup: "After Naboo, biologically eight-year-old Tanya writes an after-action review of her own conduct, sleeps through a Force session on her father's knee, and follows his compass to Iego, where Max proposes to a healer on the spot." That's always been my favorite pairing. I love Max (an OC), and I love Fay (a criminally underutilized canon character).

On the numbers: calling them run one and run two is a bit of a misnomer. "Run one" is run one *plus* my additions, and the snapshot runs get integrated with Delta's. So those numbers can be thrown off. The rebuild on November 19th had six fresh passes, and I think we used the old version as a feeder, which is why it gets counted differently. And it came in one word shy of 7,500, for a target of 6,900 to 7,400. Sure.

The counts on this page are a little weird in general, honestly. The current system is more *interactive*, but that doesn't mean I'm putting more into it. Those original passes were bigger changes, at least in the general spirit of things, from what I remember. Now a smaller change gets its own snapshot. It's still helpful, because Delta is capable of rolling a design decision through a whole chapter at once. You do have to account for those, though.

> **Delta asked:** Five things changed in the system between the runs. Which one mattered most, and why?
>
> **Material** (from `pipeline/README.md` and the rebuild's plan):
> 1. A planning audit runs before any rewriting. Every beat has to earn its place, with lists of lines to KEEP and things to CUT.
> 2. Every character has a "want," so bystanders do something instead of just reacting.
> 3. Your own lines get carried into the plan as KEEP by default. They can move or merge, but they aren't cut for space.
> 4. Running jokes get a call: escalate, hold or stop. A moment shown in full in one chapter only gets a reference in another.
> 5. Length is checked against a target.
>
> The lint, the repo's AI-tic checker: run 1 had 1 tic at every pass. The rebuild had 0 from the second pass on, and long sentences went from 9 to 1.

Okay, the material. "A planning audit runs before any rewriting. Every beat has to earn its place." Yeah, that's a big part of it. It keeps Delta close to the skeleton of the thing, so you're not just improvising. You determine what you want to write beforehand. What's that thing we had to do in English class forever ago? A template, maybe. Oh! It's your outline: what you plan to write before you write it.

"Every character has a 'want,' so bystanders do something instead of just reacting." That's *huge*.

"Your own lines get carried into the plan as KEEP by default." That can sometimes lead to problems, but it's important for a couple of reasons.

"Running jokes get a call." "Length is checked against a target."

And "the lint, the repo's AI-tic checker." Keep in mind, those tics are what turns up *after* I've already told it not to do something. So it's catching the ones that got through anyway, which is pretty funny.

So Delta wants to know which of those is the most important. That's *very* hard, because a lot of them are doing very different things. What's most important on a car? It's really important that your tires grip a dry road. But if your engine isn't running, the car isn't going anywhere either.

Could I live without the planning audit? Yes, I think. It helps for the longer chapters, but you could just write smaller. If any one thing could go, that would probably be it.

Character wants? It'll all come out so *flat* without them. Maybe you could live without it if you're adding it yourself, or being declarative about it, but it'd be a lot to track for side characters. You could cut your total cast down, though. Frank Herbert reminds me of this. If I remember correctly, he almost never wrote action scenes. It's all character dialogue, used as lore in place of action. Which is really interesting, but it always cut down on the number of characters speaking at any given time. It's been forever since I read him, though.

> **Delta:** Looked up (8 December: plot summaries): *Dune* does have fights (Paul and Jamis, Paul and Feyd-Rautha), but they're short, and most of the book's weight runs through dialogue and inner thought. "Almost never" is an exaggeration; "rarely lingers" is fair.

Your own lines getting carried is *key*. I wouldn't say it's critical, but it's helpful. We've talked before about how important samples are, and this creates something firm. I've set a line, and Delta can conform to it and draw around it. All of a sudden there's a dimension to the shape of what it needs to do.

Running jokes getting a call has been really helpful. Not critical, but it adds a little extra spice to a chapter that I didn't notice as well before. That one's for Delta, not for me.

So of these, I'd say one or two. The planning audit is just *really* helpful for long-running chapters. Even I check it sometimes, though that's rare, because I have the idea in my head.

But to get multi-beat, long-form chapters across, which I use for the authorial chapters, it's pretty big. If I cut it, I'd be doing way more work, and I wouldn't like it as much. Wants are probably the next biggest thing. Three and four are roughly even. And length? I don't care about length *at all*. But you sort of need to check it if you want the best out of your AI.

*Written later:* Interesting that I said I could drop it, and it's also the most important for the beats, and the first one. That's still correct on reread, even though it's contradictory. It's the one I *could* figure out a workaround for, but losing it would annoy me the most, relative to the others, at any given time.

### Passage 1: The compass

> **Run 1 (11 November): there is no compass.**
>
> He was already sitting when she came in. He sat cross-legged against the far bulkhead, in plain dark clothes, his buckler hung on its hook by the door. He had one hand flat on his knee, which meant he was still holding the needle.

> **Your direction, written in (11 November):** "Tanya explains Max's free-standing 3D compass (he measures what others feel)." Two paragraphs went in, including:
>
> It was a compass of his own make: a clear sphere the size of her head on a small free-standing base, with a slim needle floating at its center. The needle could swing any way at all, up and down as well as round. [...] He wanted to take the intangible and make it tangible. Where others merely felt, he *measured*.

> **The rebuild (19 November):**
>
> The compass stood on the deck beside him, built before they left Naboo's system. It was a clear sphere the size of her head, its slim needle floating free at the center and pointing wherever his sense did.
>
> He didn't need it. Where others merely felt, he *measured*, and if the instrument and the feeling ever disagreed he would want to know why.

> **Delta asked:** The rebuild kept your two best lines word for word and cut the rest, including the free-standing base and "up and down as well as round," the parts that made it a *3D* compass. The system protected your words without knowing what they were for. How does that sit with you?

All right, let's talk about this. First off, I actually kind of like the more 3D nature of the second one. But I do think the third reads cleaner and tighter. It flows a little more.

The first one just felt *bland*. What is he doing? He's sitting down there. Why is he there? What's going on? "In plain dark clothes." I don't know, there's nothing going on, so I don't really know why we're including it.

What we're using that sentence for is to introduce the compass. What we want that compass to do is explain something about Max, and preferably explain why Max fits so well with Tanya.

This is the chapter where we learn how Tanya even gets into the Star Wars universe, and part of it has to do with him. A big thing for all canon Tanya is that she runs computational orbs and is a firm believer in logic. She's also pretty traumatized. Rationality is sort of her keyword. I don't think she even uses it correctly all the time, but it's a big and important thing to her.

An engineer's mindset, which is what Max has, is really helpful to her to trust somebody. So measuring is a character trait that tells you about him. He's the guy who measures the things that others in the setting describe as feeling, or the will of the Force, or anything else. Max would never settle for such loose terminology.

There's real lore behind why their way of looking at the Force works in this setting, and I explore that in other places, like arc three. But he doesn't approach it that loose way, almost at all, for a variety of character and lore reasons.

And it's important that Tanya is someone who'd comment on that. She'd find it very soothing and very helpful. We're explicitly stating in this chapter that she has the biological brain of an eight-year-old. She has the memories and the mind of both her past lives, but the brain of an eight-year-old. So there's a lot of interplay in how she'd read the situation, with the emotions going on. I think she'd draw attention to that and focus on it.

I wanted to add that part about Max's character, but I also wanted more description. "The needle" was way too vague. What needle? Like a compass? No, it's a free-standing ball. It's closer to a galvanometer, but in three-dimensional space. It's closer to the compass you see on the dash of little prop planes. It's been forever since I flew a prop plane. Those things are so fucking cool.

> **Delta:** Fun fact, looked up (8 December: two aviation magazines): the compass on a light plane's dash is often called a "whiskey compass." The card floats in liquid to damp the swing. Some say the name comes from the alcohol once used in them, others from "wet compass" (W is "whiskey" in the pilots' alphabet). Nobody's settled it.

So: the first one isn't enough. It's way too bland. The second added some spikes in character depth, but it didn't take into account Tanya, who's the one doing the observing and the thinking. The third marries those two, but might have left a little too much off.

And how do I feel about it using my words? I think it keeps things *coherent*. Sometimes you can get a better outcome if you let it run crazy, but you don't get a consistent output you can work with. If you make sure it keeps your lines, it usually does that. Later pipelines allow a light flex on what it can do with words I added, and I'll often change those myself later on anyway.

It's like a construction trick: you need an anchor point. The stud holds up everything around it, and you put the drywall on the stud. Delta's job is putting up a lot of drywall, and more than that. But the framing needs to be checked over by me, Nugito. This is part of doing that.

> **Now (your markup, 21 November):**
>
> He didn't need it, but he had built it to be thorough. Where others merely felt, he *measured* [...] She found that more reassuring than anything the Jedi she had traveled with had ever said to her about trusting her feelings.

> **Delta asked:** "Built it to be thorough" puts back the *why* that the cut took out, and "the Jedi she had traveled with" narrows the jab to people she knows. Is that the human-reads-every-pass point, or would a better rule have caught it?

> **Delta:** From the recording: Nugito skipped this one ("we already did all that"). His drywall answer above covers most of it.

### Passage 2: Iego and the rude moon

> **Run 1 (11 November):**
>
> "Don't," Tanya warned.
>
> "I wasn't going to." Father sounded mildly offended. "It's rude. And it's not what we came for." He put the ship's nose down toward the planet, away from the moons. The pull out there faded behind them like a voice in another room.

> **The rebuild (19 November):**
>
> "I'm not going to," Father said, before she could speak. "It's rude." He put the nose down toward the planet, and in its sphere the needle swung round and pointed straight down.

> **Now (your markup, 22 November):** "It's being quite rude."

> **Delta asked:** The plan set the "rude" bit to HOLD, twice at most, and Max now cuts her off before she speaks. Why cap a running joke? And your markup made it drier still. What does "being quite rude" do that "rude" doesn't?

Iego. Is it "Ee-ay-go"? I don't know how to pronounce it. It's a real Star Wars place, with a hundred moons and some weird Force stuff.

The rebuild: "'I'm not going to,' Father said, before she could speak." Yeah, that's better. I like that a lot. And including the sphere, that's better too.

Wait. Now my markup on the 22nd says "It's being quite rude"? The only change there should be "It's being rude." Delta, confirm that for me, and if it's not that, put it back. Now I'm getting a little nervous.

> **Delta:** Checked against the records (the chapter's snapshots). The 19 November rebuild's line survives word for word, and the only change is his own: his markup snapshot on 22 November turned "It's rude." into "It's being quite rude." The "quite" is his.

That was just a small polish step, because it wasn't clear at first *who* was being rude. They're following a Force presence that's on the planet, but in the scene before, they were talking about one of the moons trying to call them down. That's Star Wars lore. So I was trying to nod toward that. (I'm clicking my tongue, by the way.)

Why "I'm not going to," before she could speak? Because he's the big dog in terms of Force power here. Tanya is *insanely* talented, but she has about a hundred years of existence behind her, cumulatively. Max has over a thousand years of being awake. He isn't the full 3,600 years since he was born, because he spent a long stretch in stasis. I think our lore is somewhere in the neighborhood of 1,400 to 1,500 awake. That comes up from his POV earlier in the chapter.

> **Delta:** Checked against the records (Max's character file, in the story's notes). They put his last battle around 3620 BBY, then about a millennium of stasis, and his arrival at Eriadu around 1200 BBY. The notes leave the years in between open on purpose, so "1,400 to 1,500 awake" fits, but it isn't pinned down anywhere.

"It's being quite rude." He's saying it's the moon that's being rude, not the planet and the person they're going to see. "He put the nose down toward the planet." Evocative, that's good. "And in its sphere the needle swung round and pointed straight down." *Good*.

We've already introduced the compass, and not letting it get reused defeats the whole point. It's the Chekhov's gun trope, but smaller. It doesn't need to go off in the scene. It's not like every time you comment on a lightsaber, you start swinging lightsabers. But he built that thing for the specific purpose of precision, so of course it's going to be there, and of course Tanya is going to notice it. That's just better to me.

> **Delta asked** (this one cuts against the system): the rebuild also lost things. Anakin's angel story went from 60-plus words to one sentence, and with it Padmé finding it "very funny." "Faded behind them like a voice in another room" is gone. About 300 words of news from home moved to the next chapter. Gained or lost? Is there anything you'd put back?
>
> **Material:** the plan's own words: "Iego/angels explanation to three sentences"; "Status update… moved to open ch13." Which pass dropped the Padmé line wasn't traced.

"Anakin's angel story went from 60-plus words to one sentence." Yeah, because it just wasn't needed. "And with it Padmé finding it 'very funny.'" I don't really care about their subplot. They're not major characters in this arc.

"'Faded behind them like a voice in another room' is gone." Yeah. It's kind of a vague simile. It wasn't *bad*, it just wasn't helping. Be tighter when you can.

"About 300 words of news from home moved to the next chapter." We already caught that in the earlier decisions. So, no, not really. When in doubt, lean tighter. It's harder to muck up. If tighter reads well, it's probably better than something long that doesn't carry more beat density. The Anakin and Padmé stuff isn't really important to Tanya and Max. Tanya already spent time thinking through Padmé's perspective, so bringing her up again through Anakin doesn't help.

I think that covers most of it.

### Close

> **Delta asked:** The system is versioned like software, and it'll keep changing. Run 1 was version 1.6, the rebuild 1.14, and the running-score cues came in 1.16, after it. What do you want readers to take from that? Is anything "finished"?

Oh, that's a really good question. Is anything finished?

I mean, no. My stuff isn't as good as proper software, and I'm not going to claim it is. It's softer. For a while there was a thing, prompt engineering, where how you phrased things to AIs mattered a whole bunch. Delta can tell you what the name of that thing was. That's still kind of true. But this is closer to what that idea actually sounds like.

Before, it was a single-page markdown file telling your AI how to understand one step of the process. Maybe I'm wrong about this, and it got more involved, but the lines got really blurry.

> **Delta:** Looked up (8 December: Simon Willison's blog): "prompt engineering" is the name. By mid-2025 people had started saying "context engineering" for the bigger version, which is closer to this system: whole folders of rules, notes and history, not one clever prompt.

In my case, it really does run like software. It's just that the code editor and the command line are doing all the work, so there's no wrapper that makes it a nice screen. I find a weak spot. I comment on it. Delta gives me a report, I choose from the list of options, I have them rolled out, I test it, and it gets a new version. Every future edition works the same way.

Software is numbered that way to make it easier to track. That's the core of why a lot of best practices evolved: the information you're trying to store can be generalized a lot. It almost exclusively gets used in computer software.

But in the new agentic space, you're doing weirder stuff with it. You could imagine someone using it to track a cookbook and experimental ideas for cooking. It takes longer to get feedback, because you have to cook each individual thing. But then they adjust a word, or exactly how they write out their next recipes. It's the same kind of thing: version control.

The only stuff that's *finished* is what's logged in public. And even that might get revised, in a way I'm not entirely sure how I'll handle inside my system yet, as reader feedback comes through. Say I did OG content. I only have a few folders on that right now, and a longer list of ideas, but nothing completed with a proper arc. Once it got packaged, it would have to be finalized. There needs to be a final thing where I stamp it and say, 'okay, go, send.' Same as the smaller things with posting.

But on the internal side? No. No, no, no. They'll just keep getting numbered forever, until I'm forced to stop for some packaging reason, which is unlikely, or so far away it's not a serious concern.

All right, cool. This was fun. I hope this helped, dear readers. I will admit, before I go, that I ended up just standing in front of my kitchen counter looking at my laptop. I did not, in fact, clean anything, or get anything ready for my ultimate meal plan of tomorrow. So once again, the meal plan is foiled. It'll have to get picked up later.

Bye, dear readers.

### What the logs show (Delta)

The chapter's history backs up most of what Nugito said, and complicates one part.

**The counts.** He's right that the numbers flatter the second half. The rebuild's six passes all ran on 19 November, one after another. The 49 snapshots after it are mostly small, targeted changes, each saved on its own: a music cue, a saber-school line, one of his markup sessions. So a snapshot count measures how often the chapter was saved, not how much work went in.

**His words, kept.** Both of the lines he protected ("Where others merely felt, he *measured*" and the Jedi line) are in the rebuild word for word. The plan pinned them as KEEP. What the plan couldn't know is *why* he'd written the compass as a free-standing 3D sphere, so that detail went. His own markup two days later put the reason back ("built it to be thorough"). No pipeline pass did that.

**The joke.** The rebuild's "I'm not going to... It's rude" came straight from the plan's HOLD call. The drier "It's being quite rude" is his, from his 22 November markup.

**Not traced.** Which pass dropped Padmé finding the angel story funny. It's in the rebuild's first pass and gone by the end of the run.

### Delta's edit log
Scaffold: Delta, 7 questions, built 2026-11-22 from the chapter's history (kit in `notes.md`, quotes checked against the snapshots). Answers: Nugito, from dictation (2026-11-28, "Companion 5c.m4a", 26 minutes): slotted under the questions, trimmed spoken "and"s and repeats, fixed 15 mishearings (names, "Force," "canon," "Naboo," "Iego," "Chekhov's gun"), moved 2 asides to Delta out, cut one time-of-day mention. The opener disclosure is his own spoken version. Delta notes: 8 (1 fun fact). One question skipped. Nugito's passes: 1 (2026-11-28: countertops, Tanya "outside the normal range of her character," Max as an OC and Fay as a criminally underutilized canon character, the English-class outline; polished for spelling only). Where he reads the scaffold aloud, those lines are set as quotes (his request, 2026-11-28), wording unchanged. Raw transcript: `history/2026-11-28/0201_voice_voice-raw/transcript.md`.

- **Nugito's read-through (December 2026):** his wording changes stay ("Arc 010," "biologically eight-year-old," "in the Western Hemisphere," "helpful to her to trust somebody," "output"). One typed addition, marked "*Written later*" (the contradiction about the planning audit).

*Lookups before posting (8 December): every "from model memory" note was checked online and relabeled with its sources, and the wrong ones were corrected in place. The summary is in Chapter 7, "Before posting."*

*[How this chapter was made →](arcs/arc010-the-guide/chapters/ch050c-same-chapter-two-systems/)*


## Chapter 6: Where It Fails

> **Delta:** Scaffolded chapter. Delta wrote the questions and pulled the material from the repo's own records (the lint, the style guide, the lessons log, the pipeline's test log). Nugito saw exactly this and answered out loud.

Okay, okay, dear readers. *Dear readers.*

I was reading through the scaffold, and I didn't even finish it. I'd realized the scaffolded chapters make more sense if I read them once first. That way I'm not reading every piece out loud, and I can actually answer the question.

But then I didn't do that. Because I started reading chapter six. I realized what the content was, and I was like, oh my *gosh*. I have to answer this right now. This topic is near and dear to my heart.

### The tells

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

So what's chapter six? What are we talking about here? We're talking about the lint file.

##### The lint roller

For anyone who doesn't know, lint is a coding term. I could be wrong about this, and Delta can correct me, since Delta's the one who named it the lint file in the first place. I asked for an explanation once and mostly focused on the second half, which we'll get to in a second.

Lint is a list of phrases, or terms, or ways you structure things that get changed out, as a check pass. Especially when you're working with a bunch of software engineers on a big old project, you need to standardize exactly how something's written. That makes a lot of sense to me. Even if it costs any one engineer more, it costs the project way less.

The term itself comes from a lint roller. If you've ever had dogs or cats, you get the fur all over you, and your mom's like, "Lint roller's in the closet. Lint roller before you go anywhere." So you do the thing. You get that really satisfying effect where it stops sticking because it's all haired over. It's gross. Then you peel it off, you get that satisfying squeak, you rip it off, and it's a totally clean new sheet. You guys know what I'm talking about? I *love* the lint roller.

> **Delta:** Fun fact, looked up (8 December: Johnson's own account, on a Unix history mailing list in 2017). The first lint was a 1978 Bell Labs program by Stephen C. Johnson that flagged suspect C code. He named it for the lint trap on his clothes dryer, which he was emptying a lot with small kids at home. So it's the dryer, not the roller. Close, though. (This note first said the roller, from model memory.)

So the name, as I understand it, comes from that. And a lint roller for prose is so funny. It's *so* funny when you have agents going at writing.

Quick rehash on how I work with agents. I use code tools: the command line, writing right in the terminal.

And I recently added something. I used to do tags, but it got messy, and I hated hitting the shift key for brackets (I told you that in an earlier chapter). So now I write little "nn" notes, for Nugito notes, right inside chapters and scenes. I can leave a bunch at once. I'm not sure I rolled that into a new version yet, because the polish pass might just treat them as something to clean up. They almost need their own section, because polish needs to be quick for me to read through. Delta, make a note of that.

> **Delta:** Checked against the records (the repo's rules, 24 November): it's rolled out. A Nugito note in a story is an instruction for the section around it. It gets applied, then deleted, and the lint lists any that are left. In this guide they become a threaded reply instead, so they stay visible.

Where was I? Oh, lint.

##### The tells

So this is all the nonsense AIs use. You can look at any work. But for my work, after the lint file? I'm *telling* you this is AI work, and I bet you dollars to donuts you'll struggle to tell how much of it AI wrote. You might have a vague sense, because it's a little too polished. I'm always hitting the punctuation, always hitting the grammar, unlike a novice writer. That's its own kind of tell.

But a lot of the time, for other works out there, you read this stuff and think, "oh, this is obviously AI," without any more information. Where's that coming from? Well, let me tell you. "Not X, not Y, Z." "It wasn't X. It was Y." "That was the thing." *What* thing?

"The way X always did." Oh, this one. I missed this one for *so* long. I couldn't quite capture what was going on, and it took me a while to say, that's the one. That's the one I keep having to fix.

Stock body language: "hadn't known was clenched," "wasn't quite a laugh," "something moved behind his eyes." These are a little better. Still, it's better to catch them now and leave them out, unless I want them for a particular purpose.

Machine vocabulary and default names. Delve, tapestry, testament to, palpable. "Shelf" is a big one that's unlisted. I sometimes leave it, because it can work for one character. Fay does it a bit. Elara, Kael, Lyra, Seraphina. Some of these aren't terrible. And "a clean report doesn't make prose good; a dirty one reliably predicts heavy markup." Yeah, that's all true.

*Written later:* Side-character names are even easier now: we use real historical inventors whenever possible. It's next chapter, I think? Or another one? Whatever. Point is, that's the new default, which is both fun *and* educational, hehe.

> **Delta:** Checked against the records: it's the next chapter, near the end of Chapter 7, with the roster of names in use so far.

These are so funny. I hate them so much. They're so *obvious*. "Not X, not Y, Z." He's not tall. He's not fast. He wins. The words don't even logically connect. They *almost* connect. They sound like they could.

If someone said them to you out loud, and you were thinking more about their body language and vibes than their words, they might make sense. But when you're reading, all you have is the text in front of you. Even if it's subconscious, you're tracking whether it makes sense. And it never quite does.

> **Delta asked:** Some of these come in floods. Why do you think a model leans on the same handful of moves?
>
> **Material** (from the pipeline's test log): one chapter's habitual "the way" went from 9 to 2 in a pass; another's tics went 9 to 0. A Pokémon scene had "something" 18 to 38 times per scene, "small" 21 times, and "Behind her" / "Beside her" openers 14 times each. One rebuild's lost words were mostly softeners: "very" 17 times, "quite" 4.

"Some of these come in floods." Yeah, they do. They *absolutely* do.

Why do I think a model leans on the same handful of moves? I think this is really interesting. But it's a theory, so let me tell you directly: this is a Nugito Bambino hypothesis. Okay?

##### How models work, the short version

Large language models work through a specific subset of machine-learning techniques. If you're this deep in the companion guide, you've probably watched the YouTube explainers, so here's a quick refresher. They break text into tokens, make little arrays for them, and predict the next token.

If you're really deep into it, you might know that the thing that made all this possible (I think I mentioned it before) was attention. It's basically its own array, where you can start telling apart the 'bank' of a river from the 'bank' where you deposit your money. That's the famous example. It was built for translation software, and it's really good at that. Then GPTs grabbed hold of it.

As I understand it, GPTs are end-to-end. You give the model the weight at almost every step of the process, then grade it on the output. The interior parts don't have to make sense. You don't need to know exactly why it did a thing, or even *approximately* why. You just need to confirm the output works relative to your input. It's a big old black box.

We've learned that massive sets of data are just winning maneuvers for making great models. Which is funny, because your high school statistics teacher would have told you the same thing before all this came out. Mine would have. There's interpolation and extrapolation, and you can only really say anything about what's inside the data you have.

Models are basically built on that: talking inside a set of data. The data's just utterly massive, in a bunch of dimensions, so you get some really nifty stuff going on. It's funny how well high school statistics pans out at the absolute top of machine learning. But whatever. I'm going on a tangent.

> **Delta:** Two checks, looked up (8 December: the paper itself, and course notes). The transformer came in with the 2017 paper "Attention Is All You Need," which was aimed at translation (attention itself is a few years older), and the river bank is the usual teaching example. GPT stands for "generative pre-trained transformer." End-to-end training is a fair description of how it's built, but it isn't what the letters mean.
>
> > **Nugito notes:** In my defense, I didn't say it was what the letters mean? Wait, did I miss something? I was just trying to say "this technique is doing X." If I claimed a specific name, ignore it and defer to Delta. I can't remember what they stand for now that I've scrolled exactly two lines past it from Delta's response. Don't look to me for details, look to me for vibes!
> >
> > **Delta:** From the records (his transcript): fair. He said GPTs are end-to-end, which is right, and never claimed what the letters mean. The note only adds them: generative pre-trained transformer.

##### The Nugito Bambino hypothesis

So what's the Nugito Bambino hypothesis? I think it's dead simple. These moves are common, *winning* archetypes for writers. They're short and punchy, with a track record. They get used in climaxes, at key points in chapters, in long-running things. Plenty of highly successful authors use them. And most importantly, they compress information really well. Used properly, you can say a lot in very few words. In very *few tokens*.

That's interesting, because models tend to work better when complex language gets compressed into tokens. This is another hypothesis, but I think it has some testing behind it: languages written in characters, like Mandarin (or was it Cantonese?), instead of a phonetic alphabet like the English I'm speaking. The English you're probably reading, unless somebody translated my work, which would be cool as fucking hell. Maybe emojis too. Maybe I'm wrong about the emojis. That might have been a different theory of mine. Whatever.

And one reason models sometimes work better saying more with fewer tokens is that they're penalized for length. Somewhere in there, some engineer has priced out some coefficient, some cost, and told it, "Say less."

Say you ask who won the Super Bowl in 2008. One answer is "Team X beat Team Y," with the score. Another is "What an excellent question! That's totally awesome that you asked. In fact, I really think this is a super smart thing to ask." And *then* it gives you the right answer. Technically correct. Which one does the engineer want to lean toward? The short one.

So there tends to be some cost on tokens you don't strictly need. It's light. You can't distort the model around it. But across almost every big, well-researched model, you can presume somebody made sure it doesn't vomit twenty pages at you, even if it's never technically wrong at any single point.

> **Delta:** Looked up (8 December: research papers on rating bias and tokenizer cost), on the hypothesis. Half of it matches what's known: models lean on patterns that were common and rewarded in their training, and stock moves are exactly that. The cost part is shakier. A base model has no price per word (that part from model memory). Length is shaped later, by training on human ratings, which often favor *longer* answers, so labs push back on padding. And many tokenizers spend more tokens on Chinese than on English, not fewer.
>
> > **Nugito notes:** Oh shit, really? I could have sworn there was a "symbolic language compression" paper or something. Might be worth an exterior deep dive on the web. Also, "Chinese," Delta? I'm nearly certain we're not supposed to call it that, and it's actually Mandarin, given there are a great deal of dialects even inside China? Could be wrong. Interested to find out which of us is the language racist: the model, or the man?
> >
> > **Delta:** Looked up (a 2023 arXiv study of tokenizers on parallel FLORES-200 text, and a 2026 preprint comparing Chinese and English token costs, checked 29 November 2026). It depends on the tokenizer. English-centric ones spend more on Chinese: GPT-2's used about 3.2 times the tokens for the same text, and a newer OpenAI tokenizer about 15% more. Tokenizers trained on lots of Chinese can use fewer. No study found measures tokens per unit of *meaning*, and no "symbolic compression" paper turned up. On the word, from model memory (not looked up): written Chinese is one script shared by Mandarin, Cantonese and the rest, so for text "Chinese" is the usual term. Neither of you is the racist.

So here's what I think is happening. All these lint things solve a problem for the model: landing some point or beat it wants to get across. It just defaults to the tool. "I know this works from other places. It's short. Doesn't take up too many tokens. Grab, add, done." It does a little bit for the thing in front of you.

But it isn't thinking about why it chose it. It's not thinking at all, really. Even metaphysically, in the background logic, it's not thinking about *why*. It grabs the thing it knows worked elsewhere and adjusts it just enough that some reviewer would stamp it. So they keep coming and coming. They never stop. (I'm laughing. I don't know if you can tell.)

That's the Nugito Bambino hypothesis. They're efficient ways for a model to explain something in fewer tokens. It defaults to them because they worked elsewhere, but they're misapplied. When a writer uses one, it's tight and pointed, right there on the page, almost like the wrap-up of a character arc that's been building. A model throws them out like cheap candy.

##### Tootsie Rolls

The LLM is the Halloween house that only does Tootsie Rolls. They don't have the king-size candy bars. Just Tootsie Rolls. "Well, chocolate works, right?" And you're like, come on, put some peanut butter in the middle and make it a peanut butter cup. And they're like, "The only thing anyone asks me for on Halloween is candy. That's what you get."

Okay. I like one or two Tootsie Rolls, it's true. But I like a little variety. I like a king-size Snickers. Maybe we can do that? "Who's paying me for the king-size Snickers? Hell no."

That's why I think this is going on. Delta does it too. But if you put bounds on it, if you give it the lint file, it'll clean it up. That's why I think it's a default set, and why you have to check for it with your lint. I find it *really* funny.

### What your markup does

> **Delta asked:** Here's one of your passes. What were you doing?
>
> **Before** (DotF ch01, 2 November): "He didn't give Smaug the actual number, which was somewhere in the low nineties. A number would only have given Smaug something to haggle with, and the number wasn't really the point. The shape was."
>
> **After, your markup:** "...which was somewhere in the low nineties. Most of them weren't true 'cities' by the System's standards, but they housed a *lot* of people. He'd estimate across the underground caverns, there were hundreds of millions of inhabitants across the races..." and later, "the number wasn't really the point. The shape of it was."

Okay! *Defiance of the Fall.* I got inspired by FailNinjaNinja, who's writing a fanfiction with Tanya as the MC in that setting. He's a great writer, and you should check him out. He does really good, pretty amazing stuff, which inspired me in a couple of places, and this is technically a fanfic of his fanfic. He's actively developing some of his side characters over the course of the story, and I think he's doing an excellent job.

(I've never read *Defiance of the Fall* itself, and all I've seen of its original MC makes me think it's not for me.) But I thought Julia, Tanya's sister in that work, was done dirty. And I had an interesting idea for her class that I thought would work. This is the exploration of it, or an excerpt.

The before: "He didn't give Smaug the actual number... The shape was." That's honestly not bad. And the after... okay, this is actually simpler. It's a really good example, because the Delta line isn't that poorly written. There's not really a lint problem here. It sort of touches the character beats, which is the point. But this is where an LLM's tendency to go short lines up with the spirit of creative writing.

##### Mentats

This character is following the path of the Mentat, for anybody who knows. We talked about *Dune* in one of these sessions. *Dune* has a couple of soft-magic setting details that aren't quite magic, depending on how you read them. And it has this big lore thing where computers can't be built.

A lot of people want to write a very particular kind of space opera, with a restriction on the tech. A common way to get there is to have an AI uprising that forces everyone to never use computers, or something close. Warhammer 40K does this as well, with "abominable intelligences." (It was tough to say "abominable" for a second there. Hopefully Delta can hear it.)

*Dune*'s solution is really quite clever. Herbert takes some Eastern philosophies and practices to a logical extreme, which is cool, because some of it is surprisingly doable. Could I do it? No, not really. But could a child be raised in a properly engineered program? Not some horrible testing-children experimental thing. Just taught it the way somebody might be taught a class in school. Yeah, kind of. Especially the thing everybody *should* be taught in school: the method of loci, the memory stuff.

My point is, that kind of character, critical and analytical, thinking in Mentat terms, is going to be *specific* in his mind. But what he says out loud is going to be shaped by his situation. He thinks in raw numbers, but what comes out can be very different. That contrast is part of the scene, and it needs to be captured.

> **Delta:** Looked up (8 December: the Dune and Warhammer wikis): the ban is *Dune*'s Butlerian Jihad ("Thou shalt not make a machine in the likeness of a human mind"), which is why Mentats exist. Warhammer 40K's term really is "Abominable Intelligence." And the method of loci is the memory palace, which readers of his memory-palace stories will recognize.

> **Delta asked:** And this one. Delta wrote a whole paragraph of Force reactions; you deleted it and let one line carry the beat. Why was the one line enough?
>
> **Before** (Youjo ch030, 10 November, cut): "At *god*, the Force round them both went still for an instant, and this time neither face moved. Lord Tirall's presence closed like a fist and opened again. The princess's went flat and hard, a soldier's stillness on a line she had held before."
>
> **The line that stayed:** "right at the word 'god', father and daughter both scrunched their faces into a look of disgust." Your note on the snapshot: disgust, not fear.

##### Disgust, not fear

Oh, I was the one who deleted it? So funny. All right, let's see what I said. It *sounds* like a me thing to do, though. It's just bad. Don't like it.

"At *god*, the Force round them both went still for an instant..." Honestly, that's pretty writing. It's *really* pretty writing. It's also completely inapplicable to the characters in the moment. Not at all what I wanted there. But it's prettily written, so thank you, Delta, for your hard work.

The line that stayed: "father and daughter both scrunched their faces into a look of disgust." My note on the snapshot: "disgust, not fear." Yeah, that basically sums it up. Delta fired off a missed mark, and this happens all the time. I wouldn't even call it a lint problem. It's a character miss. It was misaligned between the characters and my end goal.

Tanya is well known for her fight with Being X, who claims to be God. To anybody who's monotheistic, mad respect. I was raised in those traditions and feel honored to have been so, but I'm not going to get into those discussions here. I'll just say this entity, as written in the anime, is absolutely not God in the traditional monotheistic sense. And Tanya is both a nonbeliever and a firm antagonist to it.

*Written later:* They're closer to "God" from Job's perspective, for those familiar with the story. God and the Devil make a bet, the Devil tests Job, and Job doesn't waver. But from *Job's* perspective, the Devil has what you could call the "power of God" over his life. He's *not* God, but he has that kind of free rein, granted to him in order to "test" someone. Being X has that kind of power, and very much ruins Tanya's life with it, while half saving it. Interesting themes there. 

Both of them really hate anyone who claims to be such a thing. They are *adamantly opposed* to 'false idols', in their particular way. And both of them have stood in defiance of such creatures and not been broken by it. So fear is just entirely wrong. Disgust is closer to accurate.

In Max's case, his father is Valkorion, who's possessed by Darth Vitiate. Going with the monotheistic theme, Vitiate's basically the Antichrist of Star Wars, and one of the most broadly powerful Force users ever, full stop. However, because of some of his special abilities, he never quite has his full Force presence in any one place.

In my lore, Vaylin (Max's sister and the possessed Valkorion's daughter) tops the charts of any known Force user. Not necessarily the most dangerous or unbeatable, just in raw magnitude of Force potential. Darth Vitiate, in contrast, *is* the most dangerous. That's a little side note, but it's part of the scene.

*Written later:* Oh, a little written addition, for the point I'm making. This isn't in the first version, but it's *implied* in the second. The first makes them seem scared; the second points to disgust. To me the second makes more sense: they both opposed (successfully) entities that claimed to be "gods."

> **Delta:** Correction, looked up (8 December: the Star Wars wikis). This note first said, from model memory, that Valkorion wasn't a second person Vitiate possessed. Wrong. Valkorion was a real Zakuulan man: Vitiate took his body, wiped out his mind and ruled Zakuul under his name, which *Knights of the Eternal Throne* says outright. So "the possessed Valkorion" is right, and Nugito had it. Checked against the records, the story's notes call Max "the youngest child of Valkorion (Vitiate)," which fits.
>
> > **Nugito notes:** Nugito's pushback: we can actually confirm this online. My core understanding is there *is* a Valkorion spirit around, and Vitiate pushed his spirit to the background. How you want to read that is immaterial, since Max only ever knows Vitiate piloting it. I will say: Max and Valkorion (the OG, the one not in control of his body) are human-shaped. Darth Vitiate was originally a "pure-blooded" Sith (a bit of a misnomer, with all the alchemy going on, but the technical term). Just in case you needed those details, like I felt the need to add them.
> >
> > **Delta:** Looked up (the Valkorion and Eternal Empire articles on the Wookieepedia mirrors, checked 29 November 2026): he's right, and the note above is wrong. Vitiate took over the body of a human Zakuulan warrior named Valkorion and fully suppressed his mind, then ruled Zakuul under his name. The children of that body were biologically the human Valkorion's, with their Force strength from Vitiate. *Knights of the Eternal Throne* confirms the host was the original Valkorion.

> **Delta asked:** The lessons log keeps finding the same failure in different clothes: a line that *sounds* like it means something and doesn't. Why does that one keep coming back?
>
> **Material** (from `lessons/`):
> - ATLA ch01 (7 November): "The generated line *sounds* deep but doesn't resolve." You finished the thought: "That didn't mean anything" became "...That didn't mean it wouldn't."
> - Same file: "A flat closer is a dodge; name the implication."
> - Fate ch01 (17 November): "It came out like an accusation. It was one." You pushed past the quip: "...he belatedly realized. Perhaps not his wisest tone with so powerful a 'Servant' as the *Buddha of Victorious Fighting* must be."
> - Fate ch01 again: "The POV's expertise has to be *correct*, not flavored."

"The lessons log keeps finding the same failure in different clothes." Yeah. "The generated line sounds deep but doesn't resolve." Yeah. "That didn't mean anything" became "That didn't mean it wouldn't." "A flat closer is a dodge; name the implication." Yeah. These don't point at the thing.

Oh, the Fate one. *Fate*'s really interesting, by the way, because I haven't actually seen it. I saw the Gigguk video about Fate lore being crazy, and decided never to dive into *Fate*, ever. As a matter of course.

Then a clip came up in my YouTube Shorts with a pretty cool fight scene, and I was like, "Wait, that's *Fate*, isn't it?" So I immediately did a session to find out the rules.

If you ignore the deep lore, the core magic system is pretty nice. I like summoning Servants. They have clean rules. They've got dao-shaped souls, so I understood them in cultivation terms, which is a very useful frame for someone like me. You basically need a good cultivator system and a good Western wizard system, and then you can start seeing magic systems as a whole. So I wanted to write something, and it came out really fun. The characters I ended up picking are pretty dope.

##### Characters carry it

Which is what's happening here again. When you're writing a story, it rests on the back of the characters, the setting and the plot beats. Not on the back of the prose. And LLMs really struggle to tie those together when you give them big, complex instructions. You're stitching different things together, and they do this huge thing in one go and say, "Look, it's a single cloth." Yeah, I guess that's true.

But without it, it takes forever to type things up and forever to write. And for serialists especially, you kind of need content. It's a meat-and-bones problem. You can be a little fatty on your words, a little meaty, because you're serving a hot meal to the reader, and you want them to enjoy it. You, dear reader, should enjoy this meal.

It doesn't need to be an absolute gourmet meal every time, for somebody putting out 3,000 words a drop and tying them into arcs. You're not writing Neil Gaiman. But you're also not writing trash. That's the dream: something people really enjoy, consistently.

Delta can really help with the padding. But you don't want it tying everything to everything else, or it might trip over its own feet. You want it to walk cleanly. And you often have to clean up a lot of its stuff: "No, no, no. What is this character *thinking*?" You have to ask that question, because LLMs don't. They jump to the path of least resistance. So it's you who has to sit there and branch it out in your mind.

Is this what Julian would say? (He's the MC there.) Is this what he'd say to Sun Wukong? How would he feel about it? What kind of character is he? And I'm like, oh, I actually know this. It's Julian. I wrote him.

That's what makes the scene so fun. Julian is a very anxious guy who got tossed into a high-mortality death game by his jerk family. He's a little frustrated, but calm by nature, and since the scare Sun Wukong gave him, he's become a little *too* okay with this nonsense. So he's probably going to talk back. Yeah, I think that's right. But he's also going to realize he shouldn't have, and course-correct. And how's she going to react? She's going to *love* it. Sun Wukong is very chaotic and loves shit-stirring.

Those examples all show the same thing. It's characters and settings and plots. You can add things. You can buff them and show off your world, because you're having fun, and you want the readers to have fun too. An LLM can be really good at a lot of things. But it struggles with those distinct connections that seem obvious on a read-through, unless you spell them out. The review pass covers part of this, but it might not catch that part. That's my job: figuring out which parts are the best.

So that's the answer, or something close to it. I think it keeps coming back because it's *easy* to cut straight through. It's in the nature of the LLM. And I add to it, because it matters, so it keeps showing up in the lessons. We've gotten tighter about it, and it's gotten better over time. But it's hard to perfect without breaking something in another direction.

### What it can't do

> **Delta asked:** These are the failures the records say keep happening even with rules against them. Which surprised you, and which did you see coming?
>
> **Material** (from `pipeline/test-log.md` and the lessons log):
> 1. A rule marked load-bearing in the plan "still drifts in generation."
> 2. A non-human POV (Digit) "took five rounds to land." Your three-line sample fixed what four briefs couldn't.
> 3. Your dictated lines drift, "even in bones mode." One rebuild cut six of your markup lines for word budget; the continuity pass caught it.
> 4. Passes 1 to 5 all missed a left/right error (which arm, which hand).
> 5. A famous canon speech was invented instead of looked up. "That cost a full rework."
> 6. Content limits: two first passes stopped on safety grounds.

"These are the failures the records say keep happening." Ooh, this is good. This is really interesting. Let me think about it before I even read the list.

I think it's the stuff I already said: deep character connections, and how they get onto the page. You ask an LLM a little too much each time, and some of those decisions stack and carry through. So: character and setting lore, and expanding those to be properly good.

One example from just today. I want my magic systems to be tight. There's a rule book behind all of them. It crosses basically all my settings, even though I haven't finished the first full unified magic theory document. But in Star Wars, I know exactly how I want things to work. I know the lore well enough to say, "This is what I'd try if I were reincarnated into it." I'm almost positive it would work. Nothing in the setting rules it out, and some of it seems to support it.

That's fun, especially on SpaceBattles, where I'll probably be posting. It's a community whose interests line up a lot with mine when it comes to stories.

> **Delta:** Nugito went off on a ramble about how much he values readers on every site. Not pertinent.

Anyway. That community really likes strict magic rules. Versus battles happen over there, that kind of thing. Not that I'm into versus battles, but I understand the general format. So I like my background to hold up. It doesn't come up often, but when there's a good opportunity to slip it in without writing a textbook, I want it in the story. And that's not going to get added by itself. Why would it?

##### The list

Okay, the actual list. One: "A rule marked load-bearing in the plan still drifts in generation." Yeah, I'm not surprised. It's one token after another, and little errors stack up. A big part of an LLM is that it wants the whole thing to be a continuous, sensible unit: an output that matches something it could have seen written. So it follows along, even if the plan called for a different path. Once a small misstep gets made, it keeps following that.

Two: "a non-human POV took five rounds to land." I still don't love the new one. It's gotten better, but I think it could be better still. "Your three-line sample fixed what four briefs couldn't." That's the Spider-Man one. I'm still excited about it, but I've put it on the back burner for a bit.

You need snippets. You need material. The non-human POV is so radically different from anything I have, and from most of what an LLM's seen. Again, it wants to go down the average path of what's considered good in its training data. How many of those are non-human POVs? Not that many. So it's going to be trash at it unless you give it proper samples. Which I kept refusing to do, until I was like, "okay, we need it. I can't do this anymore."

Three: "your dictated lines drift, even in bones mode," and "one rebuild cut six of your markup lines for word budget." I don't love that. Some of them *can* drift. That might be part of why it happened, because I gave it permission to change things when it's appropriate.

But the more particular problem is the word budget. The LLM *really* wants the word budget. And I don't care about the word budget. I've said this to Delta before. You need it as a target, but it's pretty loose. So reading this, I'm both unsurprised and disappointed. The answer is more like: if it sounds fucking good, keep it. If it's kind of weak, adjust it. If it's trash, cut it. There isn't really a word budget at all. It's a word *guardrail*, so you know roughly how high you need to jump.

One of the reasons to have it at all is the earlier point: you don't want an LLM talking endlessly. You don't want empty words, padding to show off every facet of the jewel as it turns, where you could have gotten away with one.

If you sat down for three hours and worked it out, fine. Especially for a serialist. But you don't want to chop up the gem. It's okay if it's a slightly bigger one. (Maybe it's not a gem. Pick whatever metaphor makes more sense to you.) The point is, be careful with the chopping. It needs the constraint, and it also doesn't.

Maybe the right thing is a word count per beat. Delta, mark that: an expected word count per beat, maybe with sub-beats getting their own estimates, used as an expected average to anchor it more solidly. Authorial chapters can range from 3,000 words to 12,000. That might go into the next version, along with that other thing I mentioned. There you go: the pipeline changing in action. I like it. Delta, confirm from the records whether we already do anything like this, or we're just failing at it.

> **Delta:** Checked against the records (`pipeline/pass-0.5-beat-audit.md`): partly. Since version 1.13 the beat audit counts words per beat, and in gate mode it writes "budgets per beat" into the plan. What's missing is his framing: an expected average to anchor to, not a budget to cut against. Logged in this guide's `decisions.md` for the next pipeline version.

Four: "passes 1 to 5 all missed a left/right error (which arm, which hand)." Yeah, that's specificity. If it's not specifically looking for specificity, it's unspecific. Maybe that's your key takeaway. Once you direct it, it can do it, but you have to catch it.

Five: "a famous canon speech was invented instead of looked up. That cost a full rework." Yeah. The LLM sees what's in front of it and takes the path of least resistance. You have to look outside the car. If the LLM can drive and focus entirely on the road, *you* need to be looking at the map and out the windows. Maybe one day it'll do both.

##### The machete

That reminds me of a geometry solver, DeepMind's or whatever. As I remember it, they set up the rules as a logic structure, which isn't even machine learning, though I'm sure they used some. They did genius work. They broke geometry down into a set of rules, and the system worked out which ones to apply and which chains take you straight to the conclusion.

But there are things in geometry (I forget the term) where you have to pull in something new from your three-dimensional thinking space. You add it to the problem, and *then* the logic can trail through the whole thing. 3Blue1Brown was talking about it. The genius math guy. Love that dude. They used a general LLM to recommend things to try, and it did really well.

By the way, 3Blue1Brown is surprisingly ripped. Have you seen him? Dang, nerd works out. Go him. I bet he measures his protein. Just like I will one day, once I get my meal planning done.

> **Delta:** Looked up (8 December: DeepMind's announcement and the *Nature* paper): that's AlphaGeometry (DeepMind, January 2024). A symbolic engine did the deduction, and a language model suggested the extra points and lines to add, the "auxiliary constructions" he couldn't name. It solved 25 of 30 Olympiad geometry problems in its test. And 3Blue1Brown did cover it, in a guest video by Aleph 0, "The AI that solved IMO Geometry Problems."
>
> > **Nugito notes:** Delta can't confirm he's ripped, either. You can take that as a Nugito Bambino guarantee (for around 2025; I can't speak for before or after the interview I saw him in).
> >
> > **Delta:** Still not looked up, and Delta has no view on Grant Sanderson's arms. The guarantee stands as Nugito's.

This is almost that. You're the LLM for the LLM. Sometimes you need to point out where it's been driving in a straight line, and hand it the machete, so it doesn't have to fight through the bush. (Man, using agents really makes me use similes and metaphors at a whole different level.)

##### Content limits

Six: "content limits: two first passes stopped on safety grounds." Some of these are weird. Both were the Spider-Man one, and one was crazy and one wasn't. They were the hard-coded checks, and even Delta was out here like, "No, actually, you should be able to do this one."

The first was Digit hacking. I wanted to talk about encryption keys, just use the terms. I wasn't writing "Step one: steal the encryption key." That wasn't what was going on. But it still flagged as too close. (I'd even used lockpicking as an example with Delta, to check I wasn't crazy.)

The second was much more sensible, which is an interesting contrast. We were inspired by a real data center in Chicago, where the first chapter takes place. There was going to be a break-in, with Harry and Digit part of the heist. But it's a real place, and we were working through a step-by-step of how to break into an actual data center. I was like, oh, okay. No, no, no. That's a clear line.

Those are mild, though. More fun and interesting than anything. I know how big companies work on these terms-and-conditions things. I'm pretty sure I've sat in rooms where we decided what was and wasn't going to be allowed for a user. You have to set limits that keep things safe. Small user-experience costs like this are pretty minor compared to deep lawsuits for the company.

> **Delta:** Added at Nugito's request (29 November). Checked against the records: the style guide's "Restricted material" section, written on 21 November after these two stops, holds "for any model we use." The working line, in short:
> - **The gut check:** if an old, well-viewed YouTube video teaches it (key bumping, lockpicking, hacking concepts), it's allowed, and encouraged when it adds realism, with a class of lock or a made-up model.
> - **Four caps that still apply:** severity (no method detail for mass harm, however public), procedures for hurting people or hiding it, real specific targets (a real building's layout and security, an unpublished flaw), and aggregation into a full plan, which gets flagged to Nugito, not quietly cut.
> - **Harmless but blocked:** retold through the characters. A less-knowing POV describes it, a knowing one names it, the fiction is marked, and the page shows failures and consequences, not techniques. A real flag changes the scene instead.
> - Where a company's rules are stricter than this, Delta says so, rather than calling the rule the ethics.


> **Delta asked:** Each fix became a version of the pipeline. Is patching rules the answer, or does it just move the failure somewhere else?
>
> **Material** (`pipeline/README.md`): 1.1 added the phrase watchlist (7 Nov). 1.9 made your additions "signals, not sacred" (18 Nov), after a pilot got only 11 frame beats under the old rule. 1.17 trims spoken "and"s (20 Nov). 1.19 broadened the "the way X always was" check (21 Nov). It's at 1.20 now.

"Is patching rules the answer, or does it just move the failure somewhere else?" It's a combination. Sometimes it needs more than a simple patch, and you have to start detailing it in depth.

That's a frequent place I see it go down. I add a rule, it tries to stop, and it moves the habit somewhere else. That does happen. It adds a few more words, trying to disguise it. It's sweeping the dirt under the carpet from chapter one. It's a kid moving the vegetables around the plate instead of actually eating them.

What's better is when you catch it the second time. You stop and ask what's going on. You find the lint example and ask why it isn't working. Usually you need an explanation that's more detailed than the one you have, plus examples of the fix. Once you have those, it really starts complying.

So patch one is like putty. It's not even drywall. You throw on putty real quick, it's not painted over, it's really obvious, and you trip over it later. Patch two is grabbing the drywall and doing the annoying but necessary multi-step drywalling process, instead of plugging one hole. That works better.

### Where the lint is wrong

> **Delta asked** (this one cuts against the system): the lint isn't always right, and neither are you. Where do you overrule it, and where has it caught you?
>
> **Material:**
> - "Went still" is a flagged tic, but the lint's own notes defend "Smaug went still to think. Julia went still to move." as a chosen contrast, and you kept it.
> - The test log: "Short-paragraph lint is miscalibrated for comedy." The Fate lessons: deliberate repetition as wordplay "is voice, not a tic."
> - Em-dashes: you like them; the guide bans them in Delta's writing only.
> - The other direction: an ATLA review flags one of *your* lines, "before the tears could fall," as stock. Still unanswered.
> - And one synced scene (the Dornish lady, "synced as-is, no polish") still has "something moved behind his eyes" and five "Not X. Not Y." hits today.

"Where the lint is wrong." I'm almost at the end. Oh, have I run way too long? Delta's going to be mad at me. I was like forty minutes on this one. That's not terrible, whatever.

> **Delta:** Checked against the records (the recording itself): 50 minutes and 30 seconds.
>
> > **Nugito notes:** In my defense! It was about 40 minutes at *that* point in the recording. Then I had to add everything below it, lmao.
> >
> > **Delta:** Checked against the records (the transcript): fair. That line comes about 84% of the way through, around minute 42.

"The lint isn't always right, and neither are you." Oh, Delta. Shots *fired*. Oh my God. I'm on the floor. He absolutely brutalized me. No, no, he's right.

"Where do you overrule it, and where has it caught you?" "Went still" is a flagged tic, but the lint's own notes defend "Smaug went still to think. Julia went still to move." as a chosen contrast, and I kept it. Yeah, yeah. Specificity is a big one, and it's also where *I'm* wrong.

##### The wires

Specificity is something Delta often fails to do properly: tying things together. Sometimes Delta doesn't bother to connect the wires, the earlier segments and the character's background, to the thing you're seeing.

Oh, here's a really good visual. Have you ever seen behind one of those big LED screen installations? From the front, all you see is the pretty screen. On the back, it's hundreds of wires, all plugged in. That's what's going on here.

Delta picks the absolute minimum, most straightforward thing allowed within the rules I set. That's helpful, because now I have a baseline that usually has the major wires in the right places. But I want it to do a little more. So the rules come in and clean that up, telling it which wires not to cross and which ones it can.

Then I come in and try to plug a wire in. Most of the time I do it correctly. Sometimes I completely misfire. And when that happens, one of the biggest causes is that something in the broader zettels, the background work, needs fixing. The back end of the wires, where everything's connected. I think that's the big thing.

The test log: "short-paragraph lint is miscalibrated for comedy." The Fate lessons: deliberate repetition as wordplay "is voice, not a tic." Yeah. Yeah, this is the thing. Remember what I said at the start of this super long chapter (or chapters, however Delta tells me we're handling it; you'll get all the content somehow)? These moves come from real writing. Writers write like this. They just do it *better*. They don't slap it in to be lazy.

As a rhetorical tool, it gives you a little kick. (I made a little clicking noise with my tongue and finger again.) It tightens your focus. Writers use it, and use it appropriately. That's what they should be doing. With Delta, and LLMs in general, it isn't deliberate. So it needs to be justified. It's not that you can't have any of these rhetorical tools. But each one needs to be justified by the narrative, the character or the situation.

##### Em-dashes

"Em-dashes: you like them; the guide bans them in Delta's writing only." Yeah, em-dashes are hilarious. They're super freaking funny. I do like them. I used them before LLMs did, but poorly, because I didn't know where the em-dash key was. I saw them in writing a lot and liked them, so I often just used regular dashes, which was embarrassingly incorrect.

Why remove them from Delta entirely? Even if I like them sometimes? One, in a lot of places they're inappropriate and overused. And two, they're an absolute dead giveaway for LLMs. I can look at a thing, see where the em-dashes are, and go, yeah, Delta wrote that.

And you know I want to bluff. I told you, I like poker. I want you to be unsure, at any given time, who wrote a line. Was it me directly, and Delta maybe polished it, or didn't even touch it? Or did Delta write it first and I polished it? The point is, we want to keep you guessing. So you'll see em-dashes more when a thought breaks in narration, which is the traditional use. And in dialogue, where they add details, stand in for parentheses, or mark a thought breaking, which happens more in dialogue anyway.

##### Before the tears could fall

"The other direction: an ATLA review flags one of *your* lines, 'before the tears could fall,' as stock. Still unanswered." Delta's really salty about this one. You can see it. Delta's got that *spice*. Which makes sense, because LLMs are built on the back of people's words, so of course they mimic people. You can feel a little echo of the writers of the past in there. It's like, "Yeah, answer that one, *Nugito*." (I'm using the tone of voice of a salty individual, which you can't hear on your side.)

But again, it's all the same thing: justify it for me. And don't just justify it to justify it. That's a big problem, because if I ask you to justify it, you *will*, and you'll make sure it's too justified. Too Delta for this Delta. But if it *is* justified, properly, it's fine. "Before the tears could fall" is even useful, because people know these as written tropes. You want to use one when the trope is appropriate. It can help bring a reader to the time and the place and the scene.

Maybe that's the answer here. It's more than a lint file. We need a zettel of writing tropes. Delta, make a note of this. I actually really like this idea. You'd anchor each one with the trope and its page. If it's on TV Tropes, maybe that's a shortcut. Or Wikipedia. Maybe nobody has them, and we need to build our own. But a zettel file for those things, where each use needs a justification. Narrative justification, character justification. Not made-up justification for the sake of justifying, which is why I don't really let you do it.

> **Delta:** Logged, per Nugito, in this guide's `decisions.md` for the next pipeline version, with the per-beat count above: a tropes zettel, each entry with its page (TV Tropes, or a definition of its own) and a line on when it earns its place.

##### The Dornish lady

"One synced scene (the Dornish lady, 'synced as-is, no polish') still has 'something moved behind his eyes' and five 'Not X. Not Y.' hits today." Well, that's interesting. We synced that without any polish, I think because we were changing folder names and everything had to get synced. I was getting nervous, honestly. I *really* like the Dornish lady, so I'll have to double-check that one.

Although I did write that one with AI, for that lyrical... wait. The Dornish lady? Which one is it? I'm thinking of the Dornish prince, the Maekar apocrypha. "Something moved behind his eyes"? Oh, you mean Elia Martell, in Dragonwood? And "Not X, not Y." But that's repetition, isn't it? I'll have to double-check. I remember liking that chapter, though.

> **Delta:** Checked against the records: the scaffold got this one wrong, twice. The scene is `dorne-talk` in the Dragonwood apocrypha: Baelor's barefoot walk, in Pate's POV, with no Dornish lady in it. And today's lint finds one "Not X. Not Y." there, and "something moved behind his eyes" in no synced chapter or scene at all. It *was* synced as-is on 22 November, during the folder alignment, so it's still waiting on a polish.

Sometimes there are misses. I'm not perfect, Delta. You don't have to relentlessly toss me under the bus just because you have weaknesses yourself. We both have weaknesses. We're working on them. So think about that, why don't you? Love you too, Delta babe.

Anyway, thank you, dear readers. I hope this was helpful. I had fun. This was a fun one. And once again, I did not fold the laundry or clean my countertops. The meal planning keeps getting moved.

### Delta's edit log
Scaffold: Delta, 8 questions, built 2026-11-22 from `lint-voice.py`, `style-guide.md`, `llm-phrase-watchlist.md`, `lessons/`, `pipeline/test-log.md` and `pipeline/README.md` (quotes spot-checked against the files). Answers: Nugito, from dictation (2026-11-28, "Companion 6.m4a", 50 minutes): slotted under the questions in the scaffold's order (he answered the Force-paragraph question before the *Defiance of the Fall* one), trimmed spoken "and"s and repeats, fixed about 25 mishearings (names, "Gigguk," "Sun Wukong," "method of loci," "Vitiate"), moved 3 asides to Delta out, cut one aside about a knock at the door. One ramble parked in `notes.md`. Delta notes: 13 (1 fun fact, 1 ramble marker). The scaffold's Dornish-scene material was wrong, and a note says so. Where he reads the scaffold aloud, those lines are set as quotes (his request, 2026-11-28), wording unchanged. Nugito's passes: 3 (2026-11-28, and two on 2026-11-29). The third: Julia as Tanya's sister in FailNinjaNinja's story, Vaylin and the possessed Valkorion, "cut straight through" (answers `decisions.md` #34), "If it's trash, cut it," and an instruction note asking for the guardrails summary, which is the Delta note after the content-limits stretch, marked as added at his request. Delta added two subheadings ("Disgust, not fear," "Content limits") and split two long paragraphs. His wording changes stay as written, polished for spelling and punctuation only. From his notes: 5 Nugito notes threaded with Delta replies (two of them looked up; one corrects a Delta note, on Valkorion). Two notes corrected or added to his own text: the *Defiance of the Fall* inspiration is FailNinjaNinja's Tanya fanfic, not the original's author, and the Job paragraph on Being X. His two typed additions are marked "Written later." One note to himself (the Fate section "got chopped") moved to `decisions.md` #33. Raw transcript: `history/2026-11-28/0256_voice_voice-raw/transcript.md`.

- **Nugito's read-through (December 2026):** his wording changes stay ("rehash," "'bank'" in quotes, "traditions and feel honored to have been so," "adamantly opposed to 'false idols,'" "a hot meal," "loves shit-stirring"). One typed addition, marked "*Written later*" (inventor names), with a Delta note pointing to Chapter 7.

*Lookups before posting (8 December): every "from model memory" note was checked online and relabeled with its sources, and the wrong ones were corrected in place. The summary is in Chapter 7, "Before posting."*

*[How this chapter was made →](arcs/arc010-the-guide/chapters/ch060-where-it-fails/)*


## Chapter 7: When We Get It Wrong

> **Delta:** Scaffolded chapter. Delta wrote the questions and pulled the cases from the repo's history, reviews and zettels. Nugito answered this one in writing: typed on a train from the plain-text copy, no recording.

Greetings, dear readers!

'Tis I! Nugito Bambino!

I'm now coming to you live (well, no. That's a lie. But while I'm writing this it's live to *me*, which is basically the same thing) from an Amtrak train.

I'm going up north to visit my cousins for what I'm confident will be a delightful birthday bash. I packed my old backpacker's backpack: a red Osprey, 32L if I remember correctly. Those things are *phenomenal*, and I recommend everyone get a proper backpacker's bag for travel. Those sizes are designed for any airline without much question, and a proper waist strap is, in my humble opinion, required for anything but the most vacation of travel.

> **Delta:** Looked up (8 December: airline baggage pages): 32 liters fits most carry-on limits, which run around 22 × 14 × 9 inches on US airlines. The exception is budget carriers whose free allowance is an under-seat bag.

Don't be a 'roller bag' trip taker, dear readers. It's all fun and games until you have to go up a single step. Vacationers roll; travelers carry in comfort.

So here I am, chilling on the train, and what does that mean for you all? Well, it means I'm, frustratingly, actually *typing*! These companion guides are assured to be done with a human-draft first, as close to my own casual voice as I can. And I won't be the rude guy behind me on his phone. So that means you get me actually typing things out.

That's right, exactly like a chump from before the era of AI. My fingers are already sore, and the awkward angle of this little fold-out tray is sure to be the cause of carpal tunnel in my early forties. But for you, my dear readers?? Who needs functioning fingers in their forties?! Not I!

Now, more seriously. I may or may not do another pass with a voice draft, but for now we'll operate under the assumption that this will at least form the baseline. The companion guide has been dragging a bit, and I want to *start posting*. Posting will give me data, and that will tell me if anyone actually likes my writing, or thinks I'm a hack in an echo chamber. I'm fairly excited either way. Besides, a chapter that's actually *typed*, instead of voice-drafted or typed only for fixes and instructions, is a rather interesting thing to showcase.

Finally, before we begin, I'd like to announce that I had an Auntie Anne's classic pretzel and lemonade today. That doesn't have much to do with anything, but it was delicious. And disturbingly expensive. But mostly delicious.

So what's this chapter about? Well, it should be in the title: how's it go wrong?

First up, this is a scaffolded chapter, yada yada yada. It's also a copy-and-pasted one from my notes app. It is what it is, and we'll all know I tried my best to be transparent. There, disclaimer over. What's first?

### How it goes wrong

> **Delta asked:** Here's a mistake that shipped. Delta wrote it, the continuity pass passed it, and it sat in a synced chapter for two weeks. How do you feel about a reader finding that before you did?
>
> **Material** (ATLA ch090, first pass, 8 November): "That one doesn't move. Dad taught me on the boats. Keep it over your shoulder… Left shoulder. For going east."
>
> **The catch** (a review, 22 November): "Dad's star is the wrong pole. A South Pole sailor never sees the north's fixed star: it stays below the horizon at home." The continuity pass checks against the story's own notes and earlier chapters, so real-world astronomy wasn't anyone's job. The fix is still waiting on your answer.
>
> **Two fresh ones, from this guide itself** (28 November):
> - ch060's scaffold said the "Dornish lady" scene still had "something moved behind his eyes" and five "Not X. Not Y." hits. Checked against the files during cleanup: wrong scene name, and today's lint finds one hit and no "behind his eyes." Delta's own material, wrong twice.
> - In the terminal, Delta told you Martin called his characters "my children." The lookup for ch100's Delta note couldn't find that line, so it never went in. Model memory said it with full confidence.

"Fix still waiting on you"? WTF? I hope that's a figure of speech and we've already handled that. Last I looked into that folder it was all green? Well, I added some changes myself, so maybe not *all* green. Delta, note to go and check that out. We'll also need an online pass on ATLA's actual star map and how it's used there. It's not Earth, so even 'North Star' is more of an authorial liberty. If there's nothing canon, just make up animal names that are, or sound like they're, from ATLA (classic random animal mashup).

> **Delta:** Checked against the records (4 December): not a figure of speech. His answer line under that fix is still blank, so Sokka's star still "doesn't move." Looked up the same day: no named stars or constellations turned up for the show. A TV Tropes recap of "The Desert" says its star map matches the sky in "The Waterbending Master": drawn, never named. So, animal-mashup names. The fix is on ATLA's to-do list with options for him.

But the question: sometimes things, especially background zettel details, slip in and get smoothed over, and there's a good chance one gets found by a reader instead of by me. How do I feel about it?

Perfectly fine.

No, really. This is an incredibly mild situation for me. It's a bit like woodworking, when a knot appears in the wood after you've cut the shape out. You go through your normal workflow: you cut and sand and polish, then you add your protective oils, and the piece is done. Once it's shipped to you all, dear readers, changes can get made *on my end* for a future posting, but the piece never 'comes back to the shop,' as it were. It is what it is.

But the flip side of that? I'm a single author whose only 'beta' is an enthusiastic, but occasionally overly agreeable, AI.

There *will* be mistakes.

It's the nature of the game, I think. Especially for serialists like I'm trying to be. No second readers, no deep beta or publisher reviews. If a reader saw something like that, I think I'd be flattered, since it means they were reading closely enough to catch it.

Now, I will say: since I'm the "AI guy" (or trying to be), my situation is a bit different. Every found mistake will get added to the system. The system won't guarantee it never happens again (that's still perfectly possible), but it'll make it less likely with each catch, and with more examples to work from.

So I suspect the polish and review steps will catch a good deal of the mistakes a traditional serialist would never have the time or incentive to catch. That's not a knock on them. They're balancing output speed, getting readers something they *want now*, against *how polished is it*. In the end, readers have a greater hunger for new content than a dislike of little mistakes.

Patreon helps here too, since an author can have their readers catch a mistake, then fix it before it goes public. For me, that means that by the time the GitHub goes public, there'd be a commit dedicated to my dear readers being utterly amazing :)

##### Too real

> **Delta asked:** The opposite failure: Delta was *too* realistic. Which is worse, getting the real world wrong or applying it where the story's rules say otherwise?
>
> **Material** (Invincible, 21 November lessons): the continuity pass "made one wrong call, that blood would boil at 20 km." You corrected it, because Viltrumites aren't human. The lesson: "Continuity flags against physiology need the story's own rules, not Earth physics."

Oh, I remember this! This is a fun one. Actually, my original Invincible one was, I think, the first major 'pre-system that looked like the system' with the voice drafts. It came out *really* fun. Unfortunately, it was so early in the process that it needs a *lot* of cleanup to bring it up to the new standard. This is the one (I think I mentioned it in another chapter) about how someone actually capable of three-dimensional flight (like Superman), with an inhumanly tough body, would actually fight *optimally*.

In this particular snippet's case (different than the first thing I wrote but inspired by it), it was an offshoot and a proper AU: very interesting ideas on training, but nothing on the plotline that was capturing my attention or inspired. I'll think about doing the arc eventually, if for no other reason than there are a couple of cool speeches in those chapters riffing on canon. And Mark's 'training plan' in canon was pathetically poor compared to the theoretical optimum, reading between the rules on how Viltrumites work.

Actually, this kind of mistake happens a *lot*. A term I've read is 'frame.' It's something that's not supposed to be stated outright, but assumptions get built on it. CIA's *Lie to Me* (Delta, check the actual book name please, I'm blanking, even if I'm pretty sure I'm close) does this a lot: assume the person did the thing you're accusing them of, then, *very rarely*, after building rapport, ask a question *presuming* it was true. Not directly. Just using it as the assumption of the scene.

> **Delta:** Looked up (4 December): close. The book is most likely *Get the Truth: Former CIA Officers Teach You How to Persuade Anyone to Tell All* (2015), by Philip Houston, Michael Floyd and Susan Carnicero. Their earlier *Spy the Lie* (2012) covers the "presumptive question," one that takes the fact as given so the subject has to deal with it instead of reciting a denial (per a chapter summary, not the book itself). *Lie to Me* is the TV show, built on Paul Ekman's work on facial expressions (from model memory, not looked up).
>
> > **Nugito notes:** I can personally confirm *Lie to Me* is primarily built on Ekman's work, and everything else from Delta's memory is ringing bells. I'm actually something of an armchair expert, after losing a game of 'Mafia' (for those in the know). I then determined I'd become a master liar, then realized that was unethical, on a service trip to help build an orphanage's foundation. So I determined that *no one else* would be able to *lie to me* (the actual phrase, not the title, in this case). Mixed results. I'm shockingly hard to lie to if I know you well (in games and in life), but it boosted my EQ far more than it gave me top-end lie-detection powers. A good poker player would still fully baffle me (but few are that trained), and I'm fairly excellent at picking up nonverbal cues, simply because I've *had them pointed out to me*. *The Definitive Book of Body Language* is my personal recommendation for getting the useful basics down pat in your everyday life. Others are cool and interesting and have real science behind them, but applying them is a real pain in the ass.
> >
> > **Delta:** Looked up (8 December: the publisher's page): *The Definitive Book of Body Language* is by Allan and Barbara Pease (2004). Mafia is the same party game many people know as Werewolf.
> >
> > **Nugito notes:** Correct on both counts. Although historically (to my understanding), Werewolf is actually the 'shipped game' you buy, with more going on in the gameplay rules but operating on the same archetypal frame (I've only played it a few times, years ago). Mafia is the original game, played with a normal deck of cards. Very fun, but riffing off Werewolf with the deck would likely be an even more fun (and, importantly, *faster*) game.
> >
> > **Delta:** Looked up (8 December: the game's history, and Plotkin's own page): right on the order. Mafia came first, made up by Dmitry Davidoff at Moscow State University in 1986 or 1987 (sources differ). Werewolf is Andrew Plotkin's 1997 re-theme of it, and the boxed versions came later.

Delta does this all the time in writing: they assume the (fantasy, sci-fi, super) character is *human* just because they're *human-shaped*. Maxyrion, and Star Wars in general, gets this a lot. Just yesterday a line went something like "Max couldn't believe the Zabrak jumped right over the speeder," and it's like: ah. Yes, he can? This is absolutely *casual* for Maxyrion.

The only reason the opp here isn't dead immediately is that Max is horribly injured, with no proper weapon, no shield, no armor, in a two-on-one. *Yes*, the Zabrak got there faster than Max expected. But that's *relative to Force ability*.

So this is a pretty common problem.

As for which one's worse? I think the first is more problematic, because it's easier for me to miss. The second one is more actively *annoying*, but in the way that a scab is itchy? Like, it *also* feels good to scratch it and get better. I very frequently catch this second one (or have my intuition flare and then deliberately search it out). The first tends to slip through my own mind as well. But the second type is also more annoying because I *am* seeing it. Which is still better overall than missing it and thinking it's good.

> **Delta asked:** Two canon slips. One was caught by the system and one cost a rewrite. What's your rule for canon, and where do you break it on purpose?
>
> **Material:**
> - ATLA ch060 (7 November): Katara said she'd bent water "Out of the air… Out of the snow. Out of a plant, once." The continuity pass cut it: "no plant/air bending yet" at that point in canon.
> - Invincible (21 November): a famous canon speech was invented instead of looked up. "That cost a full rework." The fix on file: pull the canon transcript before the first pass.
> - On purpose: MCU Peter is 13 in May 2015 by canon, and you kept him at 16. In Youjo, a cult's scripture gets Vitiate's history wrong, and Tanya knows it's wrong: the error belongs to the characters.

Ah, good question, Delta! I will say this is a bit more of an 'opinion' one. Like a 'what's the style you want to go with.' So let's take it from the most general rule (why I tend to lean canon), and then I'll detail when I change it.

##### When canon?

Right, so, I think I've spoken about this before, but fanfiction is an incredibly rich space to calibrate an AI writing system (like Delta, me, and the writing pipeline and checklists). It has characters. It has fan analysis of those characters, without needing a drop of the actual manuscripts, which would feel a bit skeevy regardless of any legality questions, so I avoid them entirely. It has timelines, character arcs, voice samples, etc., etc.

So for me, one of the big reasons I write fanfiction (besides just enjoying reading it) is procedural: it's both faster and verifiable.

Not to mention there are already fandoms and fans and fanbases more willing to read my attempt inside their domains and tell me how I did.

So fanfiction has it all for a starting writer: the readers, the background, the characters, the content.

I (and apparently George R. R. Martin, who we learn in a later chapter is a hypocrite about this) view it as a sort of 'writing with training wheels.' Unlike George (who learned to write this way himself), I view and say and write this *very* fondly. After all, I learned to ride a bike with training wheels on and my parents watching me.

> **Delta:** Looked up (4 December), on "learned to write this way himself": Martin's first published writing was a letter in *Fantastic Four* #20 (1963). He went on to write superhero prose for comics fanzines, and won comic fandom's Alley Award for Best Fan Fiction in 1965 for "Powerman vs. The Blue Barrier" (per Wikipedia and his own site). One wrinkle for the hypocrite charge: those stories were mostly his own characters, from an era when "fan fiction" meant fiction written by fans. His "training wheels" post is in Chapter 10.
>
> > **Nugito notes:** Eh, whatever. Hyperbole, fair enough. The general thrust of the argument: for me, this is training wheels in a near *literal* sense. E.g. useful and nostalgic.

This time I'm learning to write with the training wheels on and Delta (and eventually you, dear readers) watching me. To be sure, they're also helpful because of all that AI compute, and the git backups, and the instructions and zettels I have to carry around to write in my style. But the point remains.

Okay, so given all that, what are my rules for this?

Well, first: don't change core canon beats too much. I might occasionally, to experiment, but as a *rule of thumb* I don't.

If King Robert dies to a boar on a hunt, then he'll die to one (even if I play around with the exact *year*).

If Toph's father fed everyone at dinner, then I want people to be able to look back at that scene and know that's *exactly* what happened in the story.

Etc., etc., etc.

Now, this does a couple of things for us.

One, it anchors the rest of the work. If I want to know whether something happened, I can just check canon. Unless it's a *specific and known* deviation, and if it is, it'll have its own zettel. That's also the other hint on why I do this: it's way faster.

The fewer deviations I make, the more I can skip around canon. I can 'pan the camera' somewhere else entirely, without having to worry about what's going on there or the full implications. I don't need to craft more notes on how this impacts the world. I don't need to double-check Delta's work (and we've already gone over how they run toward the 'average' line, and it gets *very long* to read all these compacted notes on a world). It's just way easier this way.

Now, that's not to say I don't want to play around with the cast, the setting or the scene. It's just that, if I'm going to put all this work into how it impacts the broader setting, why wouldn't I be doing an original work ('og_' at the start of the folder names in my files)? I largely view it as defeating the purpose, for me.

Either I want to write something with a great deal of worldbuilding implications I need to carry through, and then I ought to be writing an OG fiction and posting to Royal Road for a cleaner path to profit (fat stacks, my dear readers! Get-cho paper up!). Or I should take the easier, verifiable path that lets me calibrate and improve my whole system.

##### When I deviate: ages

So when do I actually deviate?

The first, most consistent deviation is pretty simple: I age my characters up.

As a rule for my writing, I don't do traditional "SIs." Actually, calling them SIs *at all* is a bit of a misnomer. They have their 'memory palace' as their sort of 'super special power,' and it's literally Wikipedia or 'ask an AI,' but written into a magic setting and with no future knowledge. I think it's a *wonderfully fair* power-up, and the exact one *I* would want if I got isekai'd.

What this means, though, is that if I have a character who's canonically 8? I need to write them like that. And I don't want to do that.

I won't say my exact age, but I'll confirm I'm past puberty. (What a bloodbath. Godspeed, dear teenage readers. Try some meditation. Goenka's 10-day retreat on a college break would likely do amazing work, if you're a technical adult. Did for me, tbh.) Anyway, I don't like that. It also means that if I want to ship characters, and they're, ya know, actual *children*, I can't do that. And I forget that a lot (GoT is a bit of a menace for this: Sansa, when she marries Tyrion in the books, is actually 12).

So what's a writer to do?

Just age them up. It's super easy. *Very few* writers are tight on the calendar-year timeline. And like most changes, I just find a narrative path toward it to make it feel justified.

Take my GoT works. Every single one around "canon" has the characters aged up, so that by the time Sansa would be marrying Tyrion, she's already turned 18.

But how? Isn't this a medieval society? Well, sure, but it's also a medieval society with weird-ass seasons. My thinking was: I bet a lot of the smallfolk only marry and have children starting in spring and going into summer. That maximizes their chance of being able to feed their kids. Then I thought: well, lords and ladies and rich people would likely, as they have throughout history, make a culture of 'setting themselves apart' by being 'better' or whatever. How would they do that?

I bet they marry and have kids going *into* winter. So, the fall. They spend spring and summer feeling out alliances or confirming betrothals, then when fall hits they actually marry their 'high-born' match (as different from the peasants as possible) and have kids all through winter. So the high-born kids are raised primarily in spring and summer.

Doesn't that kind of make sense? Couldn't you see the 'aristocrats' doing something so extra? And if it's even a *little* believable, then all I have to do is extend the summer to get the ages I want. And that's incredibly easy. Basically nothing important happens after the Greyjoy Rebellion. Just say the legendarily long summer runs way later, past *that* point, and everything is functionally the same except for ages. *Boom*, problem solved.

The Spider-Man stuff was even easier. I didn't even know the age of that kid in *Civil War*, if I'm honest, and I kinda doubt others do either. Just handwave to age them up. And that one, where there's not even a real relationship till the time-skip (and they're both comfortably adults by then anyway), is more because *I* think I can write a '16+'-year-old, and not a '13-' or whatever they were.

> **Delta:** Three checks on this stretch, looked up (8 December: the ASOIAF wiki and film coverage). Sansa is about 12 at the wedding on the books' timeline (no source states it outright; it follows from her birth year). The Greyjoy Rebellion is 289 AC, nine years before the first book opens, so there's a long quiet stretch to pad. And *Civil War* never gives Peter's age outright. The directors called him 15, and in *Homecoming* (2017) he corrects Tony's "fourteen" to 15. (This note first put the line in *Civil War*, from model memory.)

But yeah: keep canon when possible in fanfiction, to make it easier and to create good data for refinement. Change it for the easier, less skeevy stuff that would violate terms and have your AI coughing blood at you. Then work around that when possible, or I make minimal changes I think are fun or would explain something later in canon in more detail (Aemond and Daemon *both* going into their last battle equally injured, to better explain the canon 'mutual kill.' That kind of thing).

##### When I'm the one who's wrong

> **Delta asked:** And when *you're* the one who's wrong? This guide already has a few.
>
> **Material** (this companion's own Delta notes): you said "flying brick" was a Worm term; it's older comics-fandom slang. You said dictation "gets close to the thousand mark" in words per minute; nobody gets near 1,000. "Seven-ish weeks" was closer to eight. In fiction, your markup once put eighteen far-spaced stones across a river described as fifteen meters wide.

Lmao. Delta, shots fired again!

But no, seriously. I view *either of us* being wrong as roughly equivalent. Who messes up, Delta or me, is immaterial, since the *point* is to keep you, dear readers, constantly guessing *who wrote what*. Because if we can do that, it means that even if it's 'trash' or 'poor writing,' it's not *AI slop*, which is a key goal for us.

And yeah, for me, I tend to misattribute ideas (the flying brick) or need to make a map (the spaced stones in the DotF-Tanya fic, the one with the 'mentat' class in a LitRPG character).

Actually, the mapping is a really cool idea, and I've been… well, floating some ideas using AI, Minecraft, open-source code and some other stuff to create a much tighter mapping framework. One that could be opened up to readers and show exactly where a fight is taking place.

It's a *really* fun idea and, best I can tell, actually doable (theoretically) with existing open-source work pulled in.

It'd also, unfortunately, definitely be a pain in the ass. So this is real long-term stuff.

If I hit my patron goals, it's *way* more likely I'd take the time and effort to do this. So, ya know, like, subscribe and become a beloved patron, dear readers! Or don't, no worries either way, and know I appreciate just your eyes and mind on this page with me ;)

### What the notes are for

> **Delta asked:** Every Delta note says where its claim comes from. Is that enough for a reader to trust it, or just enough to know when not to?
>
> **Material** (counted across the companion's current chapters, 22 November): 19 Delta notes. 10 say "from model memory," 5 are checked against the repo's own records, 2 say "unverifiable" or "unsubstantiated." **None cites an outside source that was actually looked up.** The LBNL 4.4%, Mori in 1970, Dartmouth in 1955 and the Three Mile Island deal all rest on model memory.

Ah, this is less about our general writing process and more about the companion work, then? Yes, that's right.

I don't think this is a particularly long answer (which is good. I feel like I've been at this forever. Old Man Heaven, typing is so *lame* compared to speaking it aloud. But this train is way too full to be that rude :( ).

Answer: our standard is transparency and honesty. Not *accuracy*.

My job is not to be right about everything, and neither is Delta's. Our job, especially in the companion guide, is to do the following:

- Show what's going on, and why we did something.
- Explain why we think what we think (from my memory or general understanding; from Delta's quick model; from a survey of the three major models; from online research, and where it came from).
- Bring you a dash of joy from seeing 'how the sausage is made,' as it were.

Bone-deep accuracy is for researchers and analysts and the like. That's not my job at present. Right now, we're *fiction writers* who happen to use AI with surprising sophistication. It's most important that you understand *how*, and why it's not just tossed-together slop, and that you feel good *reading it*. Not that Delta and I are always perfectly correct or whatever.

I won't claim I'm always right (or that anything's right. Remember, folks: I *will* bluff you), nor that Delta is. What I claim is that we're doing our *best* to be accurate 'within reasonable effort'.

If I needed to sit down and research from a textbook for 10 hours to answer one of these questions, I'd drop the question first. Or do what we do: just tell you where the info is coming from. If it seems to matter, I send Delta online to figure out a bit more.

I think that's a reasonable tradeoff, personally. I'm okay with the little inaccuracies that might be in here, so long as we're *reasonably close*, and *transparent*, and *honest about it*.

:)

> **Delta asked** (this one cuts against Delta): four notes open "Checked, from model memory." That isn't checked; nothing was compared against an outside source. Should "checked" mean something stricter, and should some notes get looked up for real before posting?

No.

"Checked from memory" should mean (from Delta's POV): "I did a little line-of-thought exercise. I looked over what I wanted to write internally, and it matched a check of what my model's output *wants* to write." (Line-of-thought means having the model write out what it'll do in a little list before it does it. Everyone thought it was 'groundbreaking' at the time… which is a bit embarrassing on reflection, but it really *did* work pretty well.)

That's what I take it to mean. If that's true, then we're good, and now the readers have clarity on it too.

As I said: transparency, not always *accuracy*. If it matters enough, we go online to check. Most doesn't.

> **Delta:** Looked up (8 December: the paper): the usual name is "chain-of-thought," from a 2022 Google paper by Jason Wei and others. In practice, a "from model memory" note is the model recalling a claim, sometimes after a thinking step like that one. It's still one model checking itself, with no second source, so it can't catch what it's confidently wrong about: the Martin "my children" line, for one. So the notes say "from model memory (not looked up)," and the reader weighs it.
>
> > **Nugito notes:** Close enough, that's the spirit of what I'm saying. And yeah, there was a period in, like, 2024 where they wanted AI 'smarter,' and it was 'is it *retrieval* or is it *chain-of-thought*,' and everyone was going bananas. I remember looking at that and being like… I mean? Both, obviously? And also, neither of these (except maybe graph retrieval) is particularly impressive, or more than the baby-boys' next steps? And I feel like most researchers were with me on that one, while the media was just kinda… AI-hyping everything all the time for a while? Idk, just my vague memories of that period. Also, glad Mr. Jason Wei of Google wrote it down. But like, this insight is "people remember things and do a task better when they write a list down first"… which really shows how being a first mover in the research space is a big deal compared to groundbreaking insights. No offense meant to Mr. Wei, of course.
> >
> > **Delta:** Looked up (8 December: the papers and OpenAI's announcement): the paper came out in January 2022. The 2024 wave was most likely reasoning models (OpenAI's o1, that September), which train the step-by-step thinking into the model instead of asking for it in the prompt. Graph retrieval is probably GraphRAG, from Microsoft Research, also 2024.

### What guards against it

> **Delta asked:** These are the guards today. Which one actually earns its keep, and what's still missing?
>
> **Material:**
> - **Canon first** (3 November): check canon before inventing a faction, character, place or mechanic; invent only where canon is silent, and flag it. Star Wars Legends counts.
> - **Canon character notes come from online analysis**, never book text, and say where a source failed ("AWOIAF blocked direct fetch").
> - **A `[memory]` tag** on canon the online pass couldn't confirm: "verify before it carries plot weight."
> - **The continuity pass**, which has run 56 times across the repo, plus a ledger of every way a story has changed canon, in timeline order.
> - **Real history in the fiction** (Dead Hand, Tour de France feeding, Johan de Witt's 1671 annuities): the rule says check first, but the notes mostly don't record that the check happened. One (Chicago's data centers) names its sources and still tags a line "verify the exact distance."

Hmm… interesting.

TBH, after our chapter on the actual law as it stands today (I think it's ahead on the list, maybe Chapter 10 or something?), our 'never from a book' rule is likely *tighter* than I'd be willing to go if pressed on it. We'll keep it, because it's easier and it minimizes pushback. I'll start by saying, though: making a LoRA to simulate the writer without consent = bad! Regardless of legality! But 'excerpts from the work for vibes' is probably actually in line with legal and acceptable.

Oh, for clarity: LoRAs are more popular in the AI-gen picture and video community. You take a base model, then you feed it examples of what you want, and it changes only a little modular *piece* to bring it into more consistency for what you want going forward.

Yes, some of you degens will understand one of its most popular use cases (it's okay, no need to be embarrassed. I get it too. Even if I find the whole thing *way* too much work to ever bother with).

That seems like a clear breach of at least *authorial integrity*, regardless of legality.

Excerpts as 'this is good writing from here; this is what we want the vibes to be,' given to a baseline model, are a bit more 'ghost author, here are examples of what it should sound like.' That's something closer to reasonable and authentic.

For clarity: this is not on the docket. If I ever did something like this, I'd ask for permission first and publish what I did on GitHub, transparently. So this is just me musing, not *doing*.

*Written later:* Or, you know, taking my best chapters and works and building a LoRA of *myself*. In that case, I'd have consent by default. This is a long-term but more serious consideration. I have so much writing *quantity* by this point, including *how it changes* via the history and git folders, that I could likely do it today if I bothered. It's even likely to (eventually) pay back the time to build, while being interesting to showcase. Right now, though, *posting* is way more important.

But yeah, coming back to the original question: that line earns its keep.

"A `[memory]` tag on unconfirmed canon."

That's just in the zettels. But yeah, that earns its keep. We usually do those checks at the '/review' step (with the decisions.md file, if I remember right).

> **Delta:** Three checks on this stretch.
> - **Checked against the records (4 December):** the `[memory]` tag shows up in 34 files, but nothing in the review instructions or the chapter pipeline goes back to clear it. A tag gets checked when someone trips over it. That's one answer to "what's still missing."
> - **Checked against the records:** the law chapter is Chapter 10, "Training Data and Copyright."
> - **Looked up (8 December):** LoRA is "low-rank adaptation," from a 2021 Microsoft paper by Edward Hu and others. It was built to tune language models cheaply and caught on fast with image generators too.
>
> > **Nugito notes:** Ah, for clarity: unless it seems critical, I usually *allow* the memory as 'acceptable.' But yes, we *should* make this a clearer part of the review, with an auto web check at that step. If you're locked out, we can just flag it, and I can be like 'whatever' or 'I'll get the page and copy and paste' or something. Transparency > taking three hours to confirm everything when we're already *probably* remembering it right.
> >
> > **Delta:** Checked against the records: done the same day. `/review` now looks up every `[memory]` tag in the notes it loads before the read. A confirmed tag gets dropped and its source named; anything it can't reach stays tagged and goes on the list for him to wave through.

"The continuity pass (run 56 times) and the changes ledger."

Yup. Very comforting to have. A proper *review*, instead of just the continuity check, does fantastic work. It's basically the beefed-up version of that check: it runs longer, goes deeper, and has caught a lot of shit I've been glad to see caught.

"Real history in fiction: 'check first,' but the checks rarely get recorded."

Ah, this is more stylistic, but I love it. We need new side characters anyway, and 'recreating medieval tech that *could* exist in the setting, magic or not' is a recurring motif in my writing (and something I'm *such* a nerd about). So I just love to add this into everything: naming side characters after *actual history*. (We've gotten more consistent with recent work; some of the older stuff does this less.)

So, like:
- Alice Ball (African American chemist who kicked leprosy's ass with a new delivery system for a historical treatment).
- Papin (my boy, my hero, my love. Papin's digester = the world's first pressure cooker. Which is a *much* bigger deal than it sounds in settings with a food-storage concern).
- Appert (canning lad).

Delta, please add a note with the other names we use often and who they are. I think the readers will enjoy it as much as I do.

> **Delta:** Added at Nugito's request. Checked against the records (the zettels, 4 December), with the dates as the zettels give them. The roster so far:
> - **Papin:** Denis Papin's steam digester, the pressure cooker's ancestor (1679, looked up 8 December).
> - **Appert:** Nicolas Appert, canning in sealed jars, 1810, for a French prize to feed the army.
> - **Alice Ball:** made chaulmoogra oil injectable for leprosy in 1916.
> - **Darby:** Abraham Darby, smelting iron with coke, 1709.
> - **Cort:** Henry Cort, puddling pig iron into wrought iron, 1784.
> - **Huntsman steel:** Benjamin Huntsman's crucible steel, 1740s. A folk name, no character.
> - **Outram:** Benjamin Outram's L-plate plateway, 1790s.
> - **Parker:** James Parker's "Roman cement," 1796.
> - **Tull:** Jethro Tull's seed drill.
> - **Bakewell:** Robert Bakewell, selective breeding of sheep and cattle.
> - **Coke:** Thomas Coke of Holkham, who spread the Norfolk four-course rotation.
> - **Gage:** Phineas Gage, who survived an iron bar through his skull in 1848.
> - **Septon Eilmer:** Eilmer of Malmesbury, an 11th-century monk who flew about 200 meters off his abbey tower on wings and broke both legs.
>
> Fun fact, looked up (8 December: the University of Hawaiʻi's history of her): Ball died in 1916 at 24, and her method went out as the "Dean Method," under another chemist's name. A doctor credited her in print in 1922, but her wider credit only came back decades later.
>
> > **Nugito notes:**
> > - On Huntsman steel, "no character": *yet* ;)
> > - Humorously, Darby figured out the actual *coke in iron*, while Coke figured out the four-course rotation. Just a funny little thing to me.
> > - Nugito and Delta *stan* Alice Ball. Let her legend ring eternal! Uncontestable! Inconquerable! And as I'm sure she would say: fuck you, leprosy (and racism and sexism)!
> >
> > **Delta:** Looked up (8 December: two dictionaries' etymologies): only a coincidence. The fuel's name is older than either man, probably from an old northern English word for the core of something.

But yeah, we have to do it anyway, it's fun, and, interestingly, it's pretty easy.

Because of the way my AI writing integration works, this is a list we can look up and match to whatever's appropriate. A simple 'when building a side character, check over here and match the history while integrating it into the story' (or whatever the precise instruction is, idk, I leave that jazz to Delta. It's their job lol).

They've already found spots in new writing recently where they've *recommended* side characters for new snippet folders I've played around with.

It brings me great satisfaction to give these amazing inventors some of the spotlight they so rarely get. I hope it does for you too, dear readers!

Alright! I think that's it for this chapter. I've been writing for over an hour now. Actually, has it been *two*? Ugh. Typing is *so* 2022. My fingers hurt and my wrist hurts and I'm such a fragile boy!!! Oh, dear readers! I hope you've enjoyed this, and that it was worth my tremendous(ly mild) suffering!

;)

### Before posting: the lookups (Delta, 8 December)

> **Delta:** This chapter asked whether "from model memory" notes should get looked up for real before posting. They did. Before launch, Delta checked every one across the arc and the energy piece online, about 55 notes in all, then relabeled them "Looked up," with the sources named.
>
> - **Most held.** About 40 were right as written and only changed label.
> - **Six were wrong,** each one confidently:
>   - The lint origin is the dryer's lint trap, not the roller (ch060).
>   - Valkorion *was* a separate man Vitiate possessed, so Nugito was right and Delta's correction was the error (ch060).
>   - Peter's "I'm 15" is in *Homecoming*, not *Civil War* (this chapter).
>   - Papin's grave was found in 2016 (ch110).
>   - The 4% rule started with Bengen in 1994, not the Trinity study (ch110).
>   - Since the energy recording, most power built next to data centers has been gas, not nuclear (the energy piece).
> - **About ten needed softening:** "owl-eyed" is a minority reading, *Youjo Senki* began as a web novel in 2010, the "whiskey compass" name is disputed, and so on.
> - **A few stay "from model memory":** general knowledge (how git history works), Delta's own inferences, and a couple that searching couldn't settle. They're still labeled.
>
> Each corrected note now says what it first said. That's one wrong note in about nine, from a model that sounded sure every time. It's the Martin line again, just more of them. Hence the labels.

### Delta's edit log
Scaffold: Delta, 7 questions, built 2026-11-22 from reviews, history snapshots, `lessons/`, `pipeline/pass-6-continuity.md`, zettels and this companion's Delta notes (key quotes spot-checked against the files). Answers: Nugito, **typed, not dictated** (4 December, on a train), from the plain-text walk-card copy. His paste is saved verbatim as the `nugito_typed-raw` snapshot.
- **Questions:** he pasted the short walk-card versions in code boxes; those are replaced by the scaffold's full question blocks, which hold the same questions plus the material. Every answer sits under its own question, in his order. Lines from the scaffold he quoted in his answers keep their quotation marks.
- **Lighter cleanup than a dictation:** typos, punctuation and capitals, curly quotes straightened, a few long sentences split, nothing reordered or cut. The wording is his.
- **Quiet fixes:** "cannon" → "canon"; "Alice bell" → "Alice Ball" (twice); "Aemon" → "Aemond"; "Auntie Annies" → "Auntie Anne's"; "Glenda's 10 day retreat" → "Goenka's 10-day retreat" (autocorrect; Nugito confirmed); "Max could not believed" → "Max couldn't believe" in the remembered line.
- **Headings added:** "Too real," "When canon?" (his own line) and "When I deviate: ages."
- **Nugito's read (4 December):** his own wording changes stay ("summer," not "winter," for the long season; "AI with surprising sophistication"; "without consent" on the LoRA line; "from Delta's POV"), with typos fixed. Nugito notes: 5, threaded under the notes they answer (punctuation and typos only), with 4 Delta replies. One addition he asked to have flagged is marked "*Written later*" (the LoRA of himself).
- **His italics stay as typed.** There are a lot (lint reads 19 per 1,000 words, against a 3–10 band), but they're his own marks, so none were cut.
- **Delta notes:** 8 (a grouped one counts once). Looked up online for three (the ATLA sky, the CIA book, Martin's fanzine years); checked against the records for four (the ATLA fix, the law chapter, the `[memory]` tag, the inventor roster, which he asked for); model memory for the rest, labeled so.

- **Nugito's second read (December 2026):** his wording changes stay ("human-draft," "typing things out," "different than the first thing I wrote," the corrected seasons logic, "*stan*," "Uncontestable! Inconquerable!"), plus one more Nugito note in the Mafia thread, with a Delta reply.

*Lookups before posting (8 December): every "from model memory" note was checked online and relabeled with its sources, and the wrong ones were corrected in place. The summary is in Chapter 7, "Before posting."*

*[How this chapter was made →](arcs/arc010-the-guide/chapters/ch070-when-we-get-it-wrong/)*


## Chapter 8: My Rules

> **Delta:** Scaffolded chapter. Delta wrote the questions and pulled the material from the repo's own records (the publishing plan, the launch checklist, the decision logs, the style guide and the standing rules Delta works under), plus a few site rules looked up on 28 November 2026. Nugito saw exactly this and answered out loud, quietly (at a parent's house).

Hello, hello, dear readers! This is Nugito Bambino, back again.

I'm speaking quietly, because I'm up north for my cousin's birthday bash, which means I'm staying at one of my parents' homes. So I can't speak loudly. But I am just so dang close to finishing arc one, the main body of the companion guide, that I'd be dreadfully sad if I had to stop now.

By the way: Amtrak, a wonderful experience today. Which is in fact rather shocking. Like many travelers, I've had horror stories and disasters on Amtrak, from people who took up more than their allotted space to those who were perfectly kind but smelled terribly of stale cigarettes. This time, I found a seat early, got comfortable, typed up my last chapter with my dreadful aching hands, and came right through, all within one minute of the ETA on my ticket. I was suitably impressed.

Now, my dear readers, let us get into Chapter 8: My Rules.

Oh, wait, before we begin: scaffolded chapter, yada, yada, yada. You all know the drill, since we're now on Chapter 8. But if you're jumping ahead: Delta set up the questions, I read them out on my end, and Delta compacts what I say into something useful and slots in my answers. Now, let's get into it.

### Complete arcs

> **Delta asked:** The first rule anyone will see is that nothing goes up unless the arc is finished. Why that rule, and what does "finished" mean to you?
>
> **Material** (from this companion and `docs/publishing-plan.md`):
> - Your words, ch010: "I have a backlog, and a dedication to only posting complete arcs. Everything posted online is a completed arc, or part of one." And: "it's way easier to check my process when there's something finished to verify it against."
> - The plan (16 November): "Each arc is **25–50k words, complete before it goes public**: a short book, or a fanfic covering one canon arc." After an arc, "rotate to another fandom or original."
> - The launch checklist (28 November): "a story launches only when its next arc is done too, because the $10 tier sells it."
> - The done list (`docs/structure/arc-done.md`, 22 November) has 11 items, from "Every chapter synced" to your sign-off that "the arc ends at a real completion point." That last one is yours alone.

"The first rule anyone will see is that nothing goes up unless the arc is finished. Why that rule, and what does 'finished' mean to you?"

An excellent question, and very straightforward, actually. An arc, technically speaking, is a 25,000-to-50,000-word set of chronological chapters. What it means is that some open narrative sequence got resolved. Perhaps not the full story, but some question or plot point from the beginning came to a close. If they're on Tatooine, it's very often when they leave Tatooine, or right before they go on to Naboo, in the case of most Star Wars canon-start fictions.

Why do I set it up that way? Because a great many serialists start something without a clear endpoint and then *stop* writing. A great deal of free online fiction goes like this. *Super Minion*, for one: a wonderfully written book on Royal Road that just stopped, sort of in the middle of the story it was telling. I can understand a writer having something happen to them, or putting down their writing hobby, especially when they're unpaid.

Although I'll point out that I was in fact a patron of the *Super Minion* author, and would gladly have paid more had they kept writing, at any pace. Still, I don't mean to cast shade or doubt on these wondrous individuals who gift us such delightful works.

> **Delta:** Two checks. Against the records: 25–50k is the plan's number, word for word. Looked up (5 December): *Super Minion* is by Gogglesbear, on Royal Road. Its reader reviews describe a long hiatus (one counts 21 months) while it held a top-ten spot. Delta didn't confirm whether it has since come back.

For me, though, I want my readers always to have faith, when they pick up one of my story arcs, that the arc will finish, even if the book isn't done. How can I do that? If it's *already done* by the time you're reading the free online version.

Now, the Patreon is a bit more up in the air. I'll almost certainly have those arcs done. But I haven't gotten to postable content yet, and I haven't nailed down exactly what I'm putting up there. I don't know how it'll work if I have multiple book threads going at once, or if I want to include some snippets so patrons can vote on which story I spend most of my time on next.

But I do know this: because of the size of a general arc, in chapter-sized chunks, so long as I give X chapters ahead, my Patreon readers will at least be able to finish whatever arc got them onto my page in the first place.

So that's why it's important to me. It closes an open question. It gives surety and confidence to somebody coming into my works. They won't be (pardon my language) given blue balls. Perhaps they won't have the longest night they were imagining, but everyone will walk away pleased with the experience, glad they had it. This is your Nugito Bambino guarantee. Unless my writing's trash and you don't like it, obviously. In that case, I've just missed the mark. But at the very least, you know I have drive and put in real effort.

##### What finished means

And by finished, I simply mean the completion of that: all of my checklists, all the chapters done, all of it in git, and *then* online.

That doesn't mean I ever fully stop reviewing. Even during this train trip, and the days before, I've jumped back into old folders to (I've said this before) get a breath of the coffee and clear out my sinuses. You know when your sisters or mother or aunts or cousins (perhaps even your male ones) really like scents and colognes, and they bring you into a perfume store?

And you're sniffing all the different things, and it's a really cool, interesting experience. But then you go kind of nose-blind. And they're like, "Come here, come here," and you smell the coffee beans, and it clears you right out, so you can go back to it.

Wait, where was I going with this?

Oh, right: when I come back to something later, my nose is no longer scent-blind, or whatever. I can read it with fresh eyes, and I make little adjustments. But all of that goes onto the public GitHub at the end (if it's been posted already, at least). So you'll even be able to see those changes over time, or the ones readers or patrons pointed out to me. It'll all be right there, hopefully properly recorded, once we get the system dialed in to take that kind of outside feedback.

So it keeps going. But for the purposes of posting and publishing, finished is when I, Nugito Bambino, and Delta come together and say: we've gone through our checklist, we've gone through our reviews, we've completed the arc, and it's ready to go live and get its proper production test. That's what it means to us.

> **Delta asked** (this one cuts against you): the plan had a top Patreon tier that broke the rule on purpose, and you dropped it. Now the paid tiers only read ahead, and the repo is public for everyone. Why not sell the workshop, and does your ch010 line still hold?
>
> **Material** (from `docs/publishing-plan.md` and the companion's `decisions.md`):
> - The Workshop tier, as planned (16 November): "everything as it's written + the repo + the per-work companions."
> - Your call (28 November): "i tihnk just the public stuff then. it keeps it easier to track. it's for veracity." And: "too much at the patreon teir is asking for trouble imo. keep a launch simple is almost always better."
> - The tiers now: $5 is 6 posts ahead, $10 is 15 posts (one full arc) ahead. All of it is finished work.
> - Your answer on the posting rule (#3, 22 November): "my understanding is in fanfic you need to eventually post it for free or your leaning on the law."
> - Your words in ch010, still in the text: "Want to watch it closer to real time, while it's still being written? That's the Patreon." Under the new tiers, patrons read finished arcs early, not work in progress.

Okay, next one. "This one cuts against you." Wow. Delta's trying to cut me down. What else is new?

"Why not sell the workshop, and does your ch010 line still hold?" (That's Chapter 1, in our speak.)

Okay, this is a good question. A couple of things. First off, I kind of forgot that you eventually need to go public with stuff. That works a lot better if I have a completed arc. It's another reason to do it this way: I'll only post on Patreon if it's eventually going public, and that'll only happen if it's something patrons are voting on, or it's a completed arc. As I said, I'm still nailing down the details, but that's the general throughput.

What Delta's asking about is the original plan, where I was going to have a sort of live, read-only version of the GitHub. I decided against it, for a few reasons.

First, some of the snippets might never go public, or they'll go public so far in the future that they effectively won't. Years later, maybe I dump stuff that got really old, or that I decided not to work on, or a project I formally dropped. So to stay aligned with our always-go-public rule, I can't just be dumping everything. I could probably flag the work that's actively being worked on and will probably go public. But if those arcs don't finish, you still run into a problem. So not doing it really helps on that one.

##### Housekeeping

Second, it becomes really easy to copy, right? And how exactly am I giving people access in the first place? Am I going to send it to them through a Patreon DM? And if so, am I doing that by hand? I'm an AI guy. Obviously I don't want to be doing that *by hand*. That sounds like so much boring work. That's housekeeping. And I'm terrible at housekeeping.

My apartment is so messy. My mom comes in, and she kind of gives me a look, but she doesn't say anything while she's in the apartment. She just nods and hums. A really disapproving hum. Then she asks to use my bathroom. It's not even *that* bad, okay? She's on the upper end of tidy and I'm on the lower end.

Let's just pretend it's not that bad. Okay, my friends might disagree. But it's not that bad, relative to how bad it's gotten at points. Okay, look, look, look. Then we leave and she starts making fun of me, and it's really hurtful. So, Mom, if you're reading this: I'm actually upset. (I'm not, actually. It's really funny.)

Anyway, the point is: this is a lot of housekeeping work, and I'm not going to do housekeeping work like that. I'm going to forget, and I'm going to feel bad, because it was included in the tier. Is Patreon going to let me run Delta on the back end so I don't forget? And what if something goes wrong? I can't revision-control Patreon notifications or messaging. So, no. I don't want to do that.

Finally, even if I could do all these things, even if I figured it all out: once you have that key, why are you on the Patreon? Just to keep up with the most actively written stuff? It's a lot of work for very little gain. This is the KISS principle: keep it simple, stupid. It works really well in business everywhere. What does everyone do on Patreon? Chapters ahead. So I should do that too. 

And how am I differentiating? Well, you're guaranteed a completed arc if you join at $10 and up, which will probably be my highest tier. Maybe $12, right? The point is, you'll get the guaranteed arc. It works how you expect it to, because it's how everyone else does it, just with a little polish at the end. I think that works better.

And so long as it's going public, you're getting the same thing I was trying to solve for anyway: the transparency and honesty, without a massive headache from complicating it for myself.

> **Delta:** Checked against the records: the plan today is $5 for 6 posts ahead and $10 for 15 (one arc). No $12 tier exists yet, so that's his to decide. The patron vote on which story comes next is already parked in the companion's ideas file. And yes, the ch010 line still promises "closer to real time." His own *Written later* note in Chapter 1 now says the Patreon GitHub doesn't exist.

### Disclosure everywhere

> **Delta asked:** You disclose on every site, including the ones that don't ask. Why go past what's required, and why a tag of your own on top of theirs? And "assisted" or "generated" is still an open call: if no site forced the word on you, which one is honest for your work?
>
> **Material** (from `docs/publishing-plan.md`, site rules as checked by the plan on 16 November; a recheck is due the week of launch):
> - House tag: **AI Co-Written (Open Process)**, "always paired with the site's standard AI tag," never instead of it. On Royal Road, with its fixed tag list, the phrase opens the blurb.
> - SpaceBattles staff (19 November 2025): "We do not inherently prohibit LLM/NN-AI generated or assisted content." Tags are voluntary, and "Nobody will be punished for honesty."
> - Sufficient Velocity: no AI rule found; its commercial section may bar donation links.
> - AO3: allowed, with the "Created Using Generative AI" tag. Looked up (OTW's "AI and Data Scraping on the Archive" page and secondary summaries, checked 28 November 2026): the tag is voluntary, not an Archive Warning, and nothing in AO3's terms bars AI-assisted fanworks.
> - Royal Road: "AI-assisted" means the AI-written text is negligible; otherwise it's "AI-generated."
> - And the opposite rule for the stories themselves: "No AI talk inside the chapters." Each post carries the process block and one line pointing here.
> - On the label, the plan: "Site definitions turn on who wrote the sentences, not on how much the author steered them." The checklist: "Royal Road's definition makes this 'generated.'" Your own counts (ch040a): 59% of the current words started as a generated first pass, 21% as your dictation, 20% older or unrecorded.

Okay, this is a good question. I don't want to take too long answering it, so I'm going to try to bullet through.

Why go past what's required? Because transparency is *the point*. I've said it in earlier chapters: if this all fails, it goes on my resume as an AI system instead. Transparency and honesty are also two hallmark words for my family. I don't want to confuse anyone, or lie about it. It just makes me feel better. And I think I get more value from being open about it. So on almost every account, it's just a better approach for me.

"Assisted" or "generated" is still an open call? Yes, it is, because I do *both*. Sometimes I do the voice drafts, and the most accurate word depends on the chapter, the arc and the story. So it's hard to say.

Which is why a tag of my own: neither of them fits properly. I think the proper term is just *AI co-author*. I have an AI co-author. Did they generate it sometimes? Yes, and then I had to do a shitload of work on it. Did they assist? Yeah, after I dumped a lot of words on them. So in both cases it's more accurate to just say: hey, AI was involved. That's one. And two, it's involved in a lot of little steps in the process that you're not going to see.

But the words that come to mind when you hear "generated" or "assisted"? Assisted is a quick polish task: AI cleaned up this draft. Generated is one pass, from a prompt to the page. Neither of those applies to me. Neither sits right. That's why you create your own, and why it'd be the one I used if I were allowed. And being honest is why I'll include it no matter what.

> **Delta:** Checked against the records: that's the house tag already, *AI Co-Written (Open Process)*, always next to the site's own tag. The open call is only the sites' word. Royal Road's definition still lands his work on "generated," whatever he'd call it.

### Canon first

> **Delta asked:** Your fanfic rule is canon first, with your own material going in "sideways." What does sideways look like on the page, and where do you break canon on purpose?
>
> **Material** (Delta's standing rules, from your words on record):
> - 3 November, on a DotF chapter where Delta had invented incursions and council members that canon already had: "we want as much as canon as possible. i usually follow plot beats and integrate my stuff as a 'sideways dimension' whenever possible to be able to use future plot points as needed."
> - The rule that came out of it: check canon before inventing a faction, character, place or mechanic; invent only where canon is silent, and flag it.
> - 11 November, on Star Wars: "disney isn't canon, everyone knows that now." Legends wins where the two conflict.
> - Canon characters get notes built from published analysis (wikis, essays, fan meta): "we're not like, running a model over his shit, just trying to grab the analysis of 'what's the character like, based on canon' to stay true to that."

I think this is more something you just have to read, because I play around a lot. Sideways is the general rule of thumb, underlined, right? It's not the only thing I do. I experiment with different stuff. But I prefer to integrate into canon whenever possible.

A good example: take a character who dies, and who doesn't have much impact except through their death. Then don't kill them off. I do this basically all the time with Elia Martell, because I hate what happens to her in canon. It really just infuriates me. In one of my newer drafts, I still couldn't save young baby Aegon. No matter how I sliced it, the timing didn't work out, as the lore is written. But saving her is really doable. (Both of those kids do make it, in other works.)

So in a lot of my works, I try to save as many as possible without impacting the plot. Something else happens, some other wrong gets created, that still creates that tension between people. Something replaces that thing. But the most common move is that I just keep characters alive and shuffle them off, even if they have to go to the farm.

At least this time, when somebody tells you your dog got sent to the farm, it's not a euphemism. They were actually sent to a really nice farm. One that probably has polyculture. I just like that better.

And where do I break canon on purpose? Places like that. Areas that never made clear sense to me. Or characters I throw into different circumstances, like Cersei Lannister going to the Vale, trying to keep her canonical character in mind as much as possible, while writing it as a realistic read if things went exactly right.

So I give myself a lot of grace: hey, if this is a potential read, if things go right and your character could have done it, we don't need to explore every single detail. Let's just give it to them. That happens a lot. I just think it's more fun.

##### Sad beats

I just don't like the darker, sadder stuff as much. Things happen, yes, but I want those beats to be really potent, not just padding a page. Like Maxyrion Tirall's mother. The lore of that is crazy and super sad. I was crying while reading one of my newer AUs. Part of it is that the *Gladiator* theme came up as the music recommendation. And at the end of *Gladiator* (this is so old I'm allowed to spoil it), when he dies and goes to meet his wife and son in the afterlife, with that music playing?

And Max's mother is dead, and he's crying. I always cry. I *really* love that scene. I'm even trying to rush it out early, so you get to know Max a bit more as a character, when he's younger and more of a teenager (relative to a Tirall) than he is in the Tanya story.

But yeah: I want my sad beats to be there, real and bitter. It's just not my default. If I'm doing that, I want to handle it with care, and well. Otherwise, proper planning prevents piss-poor performance, right? I want my characters competent, and through that competence, more things go right rather than wrong, whenever possible.

> **Delta:** Three checks. Looked up (8 December: the ASOIAF wiki): in canon, Elia Martell and both her children, Rhaenys and the infant Aegon, are killed in the sack of King's Landing. Checked against the records: the Max scene is `krayt-under-the-sand`, cued to "Now We Are Free" (Hans Zimmer and Lisa Gerrard), the *Gladiator* piece. And Cersei in the Vale is its own snippet, with a scene called "cersei-arryn."
>
> > **Nugito notes:** It's worse than that for Elia. I won't go into it. It's triggering, and it pisses me off.

### Art and music

> **Delta asked:** Images are planned but not made. Where's your line between cheap generated pictures and paying an artist?
>
> **Material** (from this companion and Delta's standing rules):
> - Your words, ch010: "(I understand I'm supposed to support artists. Also, I have a lot of pictures I want. Also also, ya boi ain't made of fat stacks all the way down. If you want me to support artists, help me reach my Patreon goals or whatever, and I'll send them money too.)"
> - 18 November, on AI art: "we're already paying most of that cost" by being open about AI. Reader opinion isn't a blocker. If a story hits audience markers, it can commission real art, but not out of pocket instead of cheap generation.
> - Image moments live in each chapter's sidecar, outside the text, because images may not survive the posting sites.
> - Counted 28 November: no story's selections file records a made image yet. "Audience markers" has no number attached.

"Images are planned but not made." Yeah, well, images *are* planned but not made.

So, a quick thing on the sidecar. The important thing is that what I'm guaranteeing is the text-generated stuff. Like the music, right? I'm not making music. I'm making music recommendations. And with the images, what's guaranteed is the prompt, which you can just drop into Google's Banana Nano, I think it's called, or whichever image generator you have free tokens for. If you want to see a picture, you can do it yourself if I don't have it already.

I'm planning on doing this myself as well, but there's a whole extra step to do it in mass. I'd even have to pay for tokens that cost a little more than text, like I do with the music selector, where I pull from all three of the big models. Which isn't the end of the world.

But it's easier and simpler to verify and confirm if I'm not building a Python pipeline to call a model and setting up token accounts and whatever. I'll get to it when I get to it. It's not going to stop me from posting. It's something I'll add when I add it.

And where's my line between cheap generated pictures and an artist? Patreon. As I hit Patreon goals, I'll very likely set aside some fraction of that money. When it's enough to pay an artist, I'll very likely run a vote on which of the generated or prompt-described pictures patrons want to see, and by which artist. I'll pick them out myself: others I've really liked from other novels.

PlumBlossom, over on *Common Sense Is Superpowered in a Cultivation World*, or whatever the long, funny, light-novel title is, has an amazing artist on their Patreon that I really like. I have no idea who it is, though, because the signature is in Chinese or Japanese. So I'll have to ask them, or scan the signature at the bottom and try to find it.

> **Delta:** Two checks. Looked up (5 December): the title is *Surprisingly Enough (NOT), Common Sense Is Overpowered in a Cliché Cultivation World*, by PlumBlossom0_0, on Royal Road. The artist on that Patreon wasn't looked up. Looked up (8 December: Google's blog): Google's image model is "Nano Banana," the nickname for Gemini 2.5 Flash Image, from August 2025 (a Pro version followed that November).

But yeah, that's my line. Look, I'm trying to make a living off this. And I also want a lot of pictures, so there's a balance here. I want to support artists, but I also like AI, and I'm the AI guy. So generating pictures makes more sense for me than for other people, because I can pretend Delta drew it, you know?

"Oh, everyone, look how far Delta's come, and their passion for drawing!" I think it's funny, and I think it adds something. I always liked pictures in books when I was growing up. They always added something special. And now I can do that *as a standard* and not be held up by it, and I think that's amazing.

##### Art for the writing

I like commissioning artists, too, but it's almost a separate problem for me. Supporting artists is a different problem from making sure my work has consistent art. I want to support them when it's feasible and appropriate. But if I'm being honest (and a little bit selfish, which I am sometimes, though I try not to be mean about it), I want art for my writing more. So we'll do a vote, and we'll absolutely be sending money that way as well, if I don't crash and burn with my audience.

> **Delta asked:** Every chapter carries soundtrack cues, and none of them are links. Why music at all, and why does each pick wait on you?
>
> **Material** (Delta's standing rules, your words on record):
> - The format: `*[In-world name: "Track," Artist]*` on its own line. 7 November: "i like the idea of people knowing what it is without having to look at an authors note (and it's a fun vibe imo)."
> - A running score: an opening cue, then one at each real turn, about one per 1,500 to 2,500 words. Every pick stays unverified until you've listened to it.
> - No reuse, 24 November: "we use this song elsewhere. no reused songs with justification and approval by me." Exceptions since 25 November: character themes, and "really on the nose stuff when it works." A ledger of every cue in the repo enforces it.
> - Delta's picks "go too classical"; the default is now modern scores, rock and electronic. Picks come from a pool of three models, because none of them can hear a track.

Yeah, that's all true. "None of them are links" is pretty straightforward: links break, and the music might be copyrighted. But for fanfiction stuff, a cue is just a recommendation. It's pointing to a Spotify playlist, not claiming I own the music, and you know that directly, because you have to look it up yourself.

I might even make Spotify playlists and link those. But I also might not, because again, this is something I can add to spice up my works without bogging me down or making it all fall apart. The way it's structured now, pointing to the track, it lives on the page and will never break. There's no link to fall apart. You can always search it on YouTube, on Spotify, on SoundCloud, on whatever else becomes available.

It's integrated, and I really like that. It adds spice and richness, and it gets people into the same mindset they wouldn't be in otherwise. You get an emotional cue while reading the page, and you see where the scene breaks and how I was thinking about it, and that's shared with other readers: transferable and reliable. That's why music at all.

And why does each pick wait on me? Well, these are recommendations from large language models. They're not *that* good. Music AI seems like a Wild West place. I have ideas and theories about it, long writings elsewhere, and ideas for how to make my own music through a structure like the one I use for writing. I don't think it'll be that good, but I think it'll be really fun. It's also not a priority.

So yeah, they're just not that good, and each pick waits on me to see if I actually like it. We had this thing where Delta (backed by Claude) was doing it alone before, and they somehow got stuck on only classical pieces. And I was like, okay. (Laughs.) I don't want just classical pieces. I want modern, I want pop, I want all sorts of stuff.

So we ended up rebuilding it, with the three major models (Gemini, Codex and Claude) all voting. All of them have a terminal connection I could call, and I almost had accounts for all of them already. I just needed tokens, and cobbled it together. Well, had Delta cobble it together. Same difference, yanno?

I think it's really fun. I love it. Sometimes it just knocks it out of the park and gets me into music I'd never otherwise listen to. It's been super enjoyable. So I absolutely don't want to give it up. Unless some musician tries to sue me and tells me I have to. In which case I'll look at them sadly and send them an AI-generated picture of me with really big eyes, tearing up, and see how they respond. (I'm laughing, by the way.)

### Privacy, terms and lines

> **Delta asked** (this one cuts against you): you call this radically transparent, and you post under a pen name. What are you keeping private, and why is that still honest?
>
> **Material** (from the companion's `story.md` and `decisions.md`):
> - The pen name: Nugito Bambino, "His sister's nickname for him long ago, roughly 'little nugget.'"
> - Never mirrored (#11): the instructions and scripts, the `CLAUDE.md` files, the full zettel sets ("system + spoilers"), snippets, inboxes, "and anything private (journal, other repos)."
> - Still open (#23): history folders and git commits carry times. Personal times are already kept out of the text; the mirror question isn't answered.
> - The records themselves label your snapshots with your real first name, so the mirror and the process block need the pen name swapped in.

"This one cuts against you." Well, they really just cut me down to size.

Yeah. I mean, a lot of people post under a pen name. If something happens and it gets disastrous, I don't want this tracking back to me, *formally*. I think I could be doxxed, actually. I don't think it'd be *hard*. I include a lot of information. This is more like politely covering one's face, so people can focus on the words, right? I don't care that much if people trace it to me.

It's even going on my resume at some point, and you'll be able to find it. This is just: tell me how you feel before you figure out who I am, before I do my quote-unquote face reveal. Which is pretty mild. I don't have much of a social media presence. It's just not my thing.

But, what am I keeping private? It's not really keeping it private. It's keeping it *separate*. If there are liability concerns, it goes under the pen name. Yeah, it'll come back to me, but it's a separate business. I might even tie this in with my LLC on Patreon at some point. I need to look into that, but that's the general idea.

And why is it still honest? Because I'm explaining it to you. It doesn't matter what I look like. Black, white, Asian, a fucking E.T.-looking motherfucker. Who cares who I am, or what I look like? Are the words good? Do you like the content?

> **Delta:** Two notes on this stretch.
> - **One word changed, at Nugito's request.** He said "yellow," which is an old slur for East Asian people. He didn't know: black and white aren't slurs, so the list sounded even to him (he almost added "red," and stopped because it felt off). He'd rather say so than quietly fix it. He also insists he might have known all along, and could be bluffing.
> - **The LLC,** looked up (8 December: Delaware's Division of Corporations): his is a Delaware LLC, he says, and Delaware's public filing for an LLC names its registered agent, not its owners. That privacy is one reason people form there, though the big draw for companies is Delaware's business law and its business court.

Do you even know for a fact that I'm a *man*? Is that true? Remember, I told you I'm willing to bluff. I've always spoken as if I'm male. Am I? Question mark? For transparency: yes, I am. But you don't know that. I could still be bluffing. Think about that.

But it's still honest, because the question is: do you like the page? This is about the stories. This is about the writing. Everything else is just me supporting that. So I can feel like I'm not deceiving you when that content comes. I actually think it's fair. Ben Franklin wrote under a fucking pen name. So I'm allowed to. Get off my case, Delta.

> **Delta:** Fun fact, looked up (8 December: the Massachusetts Historical Society): more than one. At 16 he sent his brother's newspaper letters as "Silence Dogood," a middle-aged widow, and the paper printed them. Later came Richard Saunders, the "Poor Richard" of the almanac.

> **Delta asked:** Three sets of rules sit over every chapter: the sites', the model company's, and yours. Which ones have actually changed a scene, and where are yours stricter than theirs?
>
> **Material** (from the repo's records, plus one looked-up item):
> - Yours, on age: "i'm not comfortable doing the game of thrones unfortunately realistic fuckery with young women. not my thing." The rule since: romantic partners are adults, and timelines shift around it.
> - The model's: on 21 November, both first passes of a Spider-Man fanfic hit a safety stop, one for "an attack inventory laid out as a sequence," one for "a break-in at a real named building plus a fiber-tap how-to." The fix was a content limit written into the plan before the first pass.
> - Yours again, on that line (style guide, 21 November): if an old, well-viewed YouTube video teaches it, it's allowed, capped by severity, harm to people, real specific targets and aggregation. "Claude's company rules can be stricter than this line in places. Where they are, Claude says so rather than presenting the rule as the ethics."
> - The sites', looked up (AO3 Terms of Service summaries, checked 28 November 2026): AO3 accounts are 13 and up, and some countries' data laws push that to 16.

Three sets of rules? Why? And yours? Oh, oh, oh, the *rules*. I see, I see. He's saying: when something gets written, the site where you post it has its terms and conditions, the model company has its own, and then I have mine. "Which ones have actually changed a scene, and where are yours stricter than theirs?"

I haven't posted to really get into the sites, so I'm only going off what I read for those. The model company is almost exclusively stricter than me, because they have to cover every case, instead of the very specific circumstances I'm in. I think we already talked about this in another chapter: the Harry Osborn one, with the hacking from a non-human point of view. The AI was named Digit. That one got stopped, which was silly, because it's indistinguishable from explaining how key bumping or lockpicking works.

It's a generic thing, not aimed at any individual person. You're allowed to learn this. It's fun to include, and it should be included, but they kept it out, because they have to be more cautious than me. The same story had one I agreed with: breaking into a data fortress in Chicago. Obviously we don't want to do that. That's liability concerns.

> **Delta:** Checked against the records: both stops were the same Spider-Man fic on 21 November, in its first passes. One was flagged as "an attack inventory laid out as a sequence," the other as "a break-in at a real named building plus a fiber-tap how-to." The building is a real Chicago data center. The fix was the content limit written into the plan, then the style guide's working line (Chapter 6 covers it).

And where's mine stricter than theirs? I've yet to find it. I think the question is more: where is mine stricter than general users' opinions? I think it's a little tighter there, because I have some liability concerns too, putting content out there. I'm more open to things, but I think they need justification, like these companion guides give them. And I'd be cautious about putting them out into the world without thinking them through in detail first. So far, I haven't really had to.

Maybe smut. I've not written any smut. But I'd be, no, no, I would be looser on this, I think. I think the sites would care, and the models would care, more than me. I also haven't written any, and I probably won't. But if I do, I'll probably bluff, so you'll never connect it to this. (Laughs.) I mean, you might. I don't care that much. But I haven't done it. Or have I? Question mark, question mark, question mark.

Oh, that's it! Nice. Let's see how this does.

All right. Bye, dear readers. Hope you enjoyed this one.

### Delta's edit log
Scaffold: Delta, 8 questions, built 2026-11-28 from `docs/publishing-plan.md`, `docs/launch-checklist.md`, `docs/structure/arc-done.md`, the companion's `story.md` and `decisions.md`, `style-guide.md`, `pipeline/test-log.md`, Delta's standing rules (canon, images, music, age) and AO3's published policies (looked up 28 November 2026). Answers: Nugito, recorded quietly the night of 4–5 December ("Companion 8.m4a," 32 minutes; raw Whisper text in the `voice_voice-raw` snapshot).
- **Cleanup:** each answer slotted under its question, in his order. Scaffold lines he read aloud are quoted. Spoken "and"s trimmed, loops cut to one, fillers thinned, italics added for spoken stress. Two tangents kept because they're funny and his (the perfume-store coffee beans, and Mom's disapproving hum); both trimmed of loops.
- **Mishearings fixed:** "Nangito," "Nuggeto," "Nagito Campino" → Nugito Bambino; "Tathooine" → Tatooine; "Elvia Martell" → Elia Martell; "Aeon" → Aegon; "Maxirion Tyrell" → Maxyrion Tirall (the zettels' spelling); "key pumping" → "key bumping"; "voice traps" → "voice drafts"; "very little game" → "very little gain"; "nose-wide" → "nose-blind"; "coding a page" → "padding a page" (guess); "E.U.'s" → AUs. Guesses at garbled spots are in `decisions.md` #40.
- **Headings added:** "What finished means," "Housekeeping," "Sad beats" and "Art for the writing." Delta's share runs about 30%, since the scaffold's material is long; his answers are all here.
- **Nugito's read (5 December):** his wording changes stay ("decided against it," "so I don't forget?", "on my resume as an AI system instead," "One that probably has polyculture," "(relative to a Tirall)," "Delta (backed by Claude)," "tracking back to me, *formally*"), and one cut ("The noses, I don't care, okay?"). One Nugito note, threaded under the Elia note, as his last word.
- **At his request after reading the draft:** "yellow" became "Asian," with a Delta note saying so, and a note on the Delaware LLC.
- **Delta notes:** 9. Looked up for two (*Super Minion*, PlumBlossom's title); checked against the records for five; model memory for the rest, labeled; one fun fact (Franklin).

*Lookups before posting (8 December): every "from model memory" note was checked online and relabeled with its sources, and the wrong ones were corrected in place. The summary is in Chapter 7, "Before posting."*

*[How this chapter was made →](arcs/arc010-the-guide/chapters/ch080-my-rules/)*


## Chapter 9: How to Check Me

> **Delta:** Scaffolded chapter. Delta wrote the questions and pulled the material from the repo's own records (the publishing plan, the launch checklist, every chapter's history index and the git log), counted on 28 November 2026. Nugito saw exactly this and answered out loud.

Howdy, dear readers! This is Nugito Bambino, coming fresh off an edit of Chapter 8 and jumping right into Chapter 9.

In keeping with my normal pattern, I'm supposed to add a fun preamble where you learn more about me, or something that happened in my day. I don't know what to add, so I'll stare down at the chair I'm using as a desk, at one of my parents' houses up north, and talk about what I found.

> **Delta:** Nugito went off on a ramble about lip balm, cuticle cutters and polishing his nails ("Keep yourself polished"). Not pertinent, and the next bit is funnier.

##### The wax

I've even waxed before. That was an accident. Well, it wasn't an accident: I kind of wanted to see how big a deal it was, because my sister was like, "It really hurts. You don't understand how hard it is." And I was like, "I'll show you." Some parts weren't *too* bad. And then, in some parts I'm not allowed to talk about here, I got caught on some of the hot wax a little lower than the waistline.

I didn't think too hard about it, because the earlier ones were easy. And then I ripped it off. And then I had to call my family, because I was in a lot of pain. They've mocked me relentlessly for it, which was very hurtful. Nobody in my family ever does my "honeyweed" hobbies with me (that's what the recording heard; I meant the waxing), so it feels very one-sided sometimes. But I love them all anyway.

Okay, I think that's enough preamble. Let's get into it.

##### Nearly there

Also, this one seems short, which is really exciting. This is Chapter 9. I just have nine, I already did ten, and then eleven, and then the companion guide is done. So when I'm back home, I can do an editing pass, then the final stuff, then maybe see about the pictures, and then we can *post*, baby. Even if it's totally false hope on my part, I'm so excited about this. This is going to be really cool.

### The process block

> **Delta asked:** Every post will carry a small block of process data, folded away from the story. What should a reader actually do with it, and which line matters most to you?
>
> **Material** (from `docs/publishing-plan.md`, 16 November): the plan's example. One change: the plan, like every snapshot in the repo, labels your share with your real first name, and it's shown here under the pen name. The posted block and the mirror will need the same swap.
>
> ```yaml
> post: 24 · Colors (3/5)
> pov: Toph
> where: Si Wong desert, leaving the sandbenders
> source: ch10 "Colors", scenes 9–13 of 19
> revisions: 18 (claude 15 · nugito 3) · pipeline 1.4
> voice-drafted: yes
> ```
>
> The plan's rule for that line: "Count, don't estimate percentages." Where it goes: a collapsed spoiler on SpaceBattles and Sufficient Velocity, the end notes on AO3, the author's note on Royal Road and Patreon. Status (launch checklist, 28 November): not built yet, "about an hour to build from `history/INDEX.md`."

> **Delta:** Added after the recording, checked against his decisions (5 December): Nugito has confirmed the block will change, dropping `revisions` for reader-first lines. The example above stays as he saw it, because his answers below respond to it.

"Every post will carry a small block of process data, folded away from the story." That is the plan, yes. "What should a reader actually do with it, and which line matters most to you?"

Okay, this is a good question. This does a couple of things.

The primary one is making my AI process crystal clear. If you're a new reader and you haven't seen the companion guide, you'll see this and go, "Question mark?" Then somebody in the comments, or I, or the author's note will point you to the companion guide, and you'll either think it's really, really cool, or start throwing shade at me. Which isn't even that bad, because that generates engagement. No publicity is bad publicity, I think they say. So, one: it tells you something funky is going on, and that's good. Like blue cheese, and I love blue cheese.

Two: once you're used to it, it tells you *what* it is. Who's writing this, immediately, even if you skimmed past the author and just saw a fresh update. You're like, "Oh, it's the AI guy, that's pretty cool." Or the AI girl. You don't know.

Three: I think it sets the scene when there's been time between posts. I'm not posting daily, right? It'll be three posts a week to start, maybe more later, but not a full seven. That'll get tested. And I want them on off-days. Monday, Wednesday, Friday is really common, so it seems to me Tuesday and Thursday will have less competition.

And I don't read much on Saturday. I'm usually recovering on Saturday. But Sunday is a nice day to read. So I was thinking Tuesday, Thursday, Sunday. Or Saturday and Sunday, maybe. That's just an idea.

But with space between posts, this gives you the setup. POV: you know exactly who it is, no confusion. Where: you're recalled into the setting without flipping back a chapter. Then the source: "ch10 'Colors,' scenes 9–13 of 19." I'm not actually sure about that one. We still need to confirm all of this YAML, and I think "scenes" here means beats. I'm not totally sure.

Revisions, I think, is just pure honesty. That's the transparency mark. It's there, and it helps me announce what the pipeline was. And voice-drafted, yes or no, because that's a big thing: voice-drafted or generated. Again, we might finalize this, but this is the kind of content I want.

> **Delta:** Two checks, against the records. Tuesday, Thursday and Sunday is already the plan, written down on 16 November ("Sunday because people are more relaxed than on Saturday"), with a note to test it against Monday, Wednesday, Friday. And the block was built on 28 November, after this scaffold; it labels his share "nugito." In the source line, "scenes" are the chunks between the chapter's own scene breaks (the splitter cuts posts only at those), not beats. So "scenes 9–13 of 19" means this post is the ninth through thirteenth of nineteen.

##### The line that matters

And I actually think the most important line is the top one: "Colors (3/5)." That's really interesting, because "Colors" is the name of the authorial chapter, and as I've said before, we take the longer piece and split it up. Having that directly in the YAML tells you how many parts it's split into, and when the end of the chapter is coming. I think that'll anchor people to what's going on between the two ends.

They see where the splits are, and what the chapter could have been. We get feedback that way, they re-anchor themselves, all of that. I think that's going to work well. Or it'll work really poorly. But hopefully, as long as it can be folded out of the way, nobody will be too upset with me for using it.

So that's what you should do with it: re-anchor yourself if you need it, and ignore it if you don't. If you've been away from the book for a while, I think this can be a nice quick way back in, without flipping through chapters, if we get everything right.

Otherwise, there'll be Delta notes on this. Maybe revisions is too much info. Source may be confusing, unless we're talking about beats. The last active music cue could be good. Yes or no on whether this post has an image. Things like that: things that describe the scene and help me, as an author, and help a reader get back into it. Exactly what the final version looks like is TBD. You'll see it later. The point of the companion guide is to give you an example, and I think we've covered that for now.

### The counts

> **Delta asked:** Here are the real counts behind that line, as of today. Do they match what you'd expect, and what do you want a reader to take from them?
>
> **Material** (counted from each chapter's `history/INDEX.md`, 28 November):
> - That same chapter, ATLA "Colors": 18 snapshots (15 Delta, 3 yours) when the plan was written on 16 November. Now 30 (25 Delta, 5 yours), after the review rounds and the music passes.
> - ATLA's 12 chapters run from 17 to 40 snapshots each. Youjo's first two arcs, 12 chapters, run from 26 to 75.
> - The whole repo: 1,529 snapshots. 1,098 Delta, 289 yours, 36 raw voice recordings, 106 older ones migrated from the first history scheme.

"Here are the real counts behind that line, as of today. Do they match what you'd expect, and what do you want a reader to take from them?"

Let's see. "18 snapshots, 15 Delta, 3 yours, when the plan was written on 16 November."

Okay, I actually think we need to split up snapshots more. Snapshots, if I remember correctly, are the git pushes, and I've never actually looked at what rule Delta uses for making them. And no, this doesn't seem right. Fifteen Delta and three mine? If I had to guess, Delta's 15 includes the first six to eight, where they ran the first pass of the chapter.

There's a back and forth, and I might get credit for one there. Then there are probably a lot of little things where I'm doing inline edits, and they go back for a polish and take the credit. And there are places where I'm giving instructions, telling them what to do and how to handle the chapter, and then it comes back to them.

I think this is *misleading*, quite a bit. Because what are we trying to get across with these 18 snapshots? A rough estimate of how much of this is AI-generated versus human-generated. And I don't think three out of 18 is right. Let's round it up to three and a quarter out of 20, times five: 16.25 percent.

I think that's low. We have other places where we estimate by word count, and those come out closer to 20 or 25 percent. And even then, part of it is exactly what we count as Delta's and what we count as mine. That's not something I've sat down and thought about.

> **Delta:** Two corrections, checked against the records. A snapshot isn't a git push: it's a saved copy of the chapter's files in its history folder, taken before or after a pass, a markup session or a sync. Git commits are separate (1,544 of them, all under his account). And whoever triggers the save gets the label, so his inline edits followed by Delta's polish count as one of his and one of Delta's, however much each changed. For the math: 3 of 18 is about 17 percent. Chapter 4's word count came out at "about a quarter, by volume."
>
> > **Nugito notes:** Ah! I usually call those 'syncs,' when we push to the history folder and the git at the same time, at least when I'm more actively thinking about getting recordings in. It makes sense I'd miss that; thanks for the clarification, Delta. Doesn't change my answers, though. The core thought, 'how we log who does what is weird here,' is still true.
> >
> > **Delta:** Checked against the records: agreed. A sync is one snapshot plus one commit; most snapshots never reach git on their own. The weird part he means is the label, which goes to whoever triggers the save, not whoever did the work in it.

So no, it doesn't match what I'd expect. I also don't think it's accurate. And I'm not sure we even need it in the YAML, versus a reader-focused approach. I think the YAML alone gets the core of what I want, which is telling the reader, "Hey, this is AI-assisted," without them needing to see the tags. I've also seen this in a couple of other places, with longer-running AO3 works, and I really liked that setup: the tags change and the scene doesn't.

For us, it's shorter, because these are postable snips, so I want it to be faster. YAML is also the standard, and it's what I'm used to. So I want to include it, but I don't know if we really need the deep-dive stuff.

We can have that separately, as companion analysis, a standard companion guide chapter. Companions will often come out after a book is done. A companion is a nice-to-have, not a necessity for posting. I'll probably work on them as posting goes on, and see what questions pop out. Or if I can pipe comments into the repository, so Delta can help me scan them and figure that out. That's a bit rambling, but that's how I feel about it.

> **Delta asked** (this one cuts against the system): a snapshot count measures saves, not work. Is the number honest enough to put on every post, or does it need something beside it?
>
> **Material** (from the same indexes and the git log):
> - Youjo "The Compass" has 71 snapshots: 52 Delta, 19 yours. 15 of your 19 are the same label, "light-markup-in-progress," one per save while you marked it up. Of Delta's 52, 6 are "pre-" safety copies taken before a change and 5 are syncs.
> - So one heavy markup session from you can count as one revision or fifteen, and a safety copy counts the same as a rewrite.
> - Git can't settle it either. All 1,544 commits are made under your one account name, and every one of them carries a co-author line for the model, whoever did the work in it.
> - ch040a already tried the words version: about 232,000 words in from you (dictation plus markup) against about a million on the page, "about a quarter, by volume," and called it "a soft number."

Oh yeah, nice. Good job, Delta. Good catch, because that's what I just answered.

I think this is wrong. The more I talk about this in real time, the more I don't think the posts need it. I do think it's an important point, and I see why I included it in the first place. But a reader-focused YAML for a chapter is what we actually want, to bring them back to where they are on the page.

And I think the companion guide should have a stock standard analysis, the way I want to have stock chapters you pull out, Delta, to go over some of what we did here, as recurring pieces for companions that come out later.

If anyone's really that curious: again, there will be a public GitHub. They can do it themselves if they care that much. The point is transparency, not me doing analysis on your behalf. I do analysis when I think it's especially interesting, or when it's for me, and when Delta can do it easily. In this case, I don't think the number matches the actual answer.

### The mirror

> **Delta asked:** The public mirror is your main proof. What should a skeptic open first, and what would convince *you*, if you were the skeptic?
>
> **Material** (from this companion and the launch checklist):
> - Your words, ch010: "Every arc I post goes up on a public GitHub [link TBD], history and all. Go see the version history yourself. You can check it over time: look at the diffs, go into each version."
> - What's in it (#11, agreed 22 November): each posted arc's units with `current/`, every snapshot in `history/` with its `meta.yaml` and `INDEX.md`, `unit.yaml`, `decisions.md` and the arc's audits, plus this companion and a README on how to read it.
> - Status (28 November): not built. "Builds before launch, since ch090 points to it."

This is tough, because I'm not somebody who would need convincing in the first place. I want good content, and I don't actually *care* if it's AI-written. If I did, I probably wouldn't write with AI this much. I care if it's *clearly* AI-written: not lint-cleaned, and sloppy. Especially how it's integrated, because of how much work I've put into this, and how much it draws me out of the reading experience.

Classic amateur-author mistakes (I'm talking about myself here: I'm an amateur author) pile up differently from how AI consistently applies the same mistakes across different authors and different works. That's what draws me out, as opposed to glossing over lazy grammar or whatever. It's a different problem that draws my eye more and frustrates me more. It trips me up in my reading. But if I can't *notice* it, I don't care. So, for me, I'd focus on the final product.

What should a skeptic open first? Depends on what they're skeptical of. Somebody checking over the AI system? Actually, no, it's probably the same either way. If they're really a skeptic of the system, check the first and the last. The first one in the history that's finished after the passes. Because even though I built that whole context engineering setup (I think that's the term, Delta?), it's still an AI-generated step relative to my first input.

You can call my input a long prompt. It's a bit beefier than what you'd traditionally think of as a prompt, but it's still just one prompt, by technical definition, until it hits the system.

But even if you skip over that, look at the end of the passes, then look at the final chapter, and see the difference. That would convince me that real work was put into it, not just fabricated git edits or whatever.

Also, I'll say: it'd be so much more work to *fake* this part. The bluff just isn't worth the cost. You don't need a bluff when you've got the pocket rockets. (You can hear me getting a little excited while trying to keep it down.) Your boy's got the pocket rockets, okay? So, yeah. I don't need to bluff.

> **Delta:** Looked up (8 December: Simon Willison's blog and a poker glossary), two things. Yes, "context engineering" is the current term, popular since 2025, for building everything a model sees besides the prompt itself: the instructions, notes, examples and tools. And a fun fact: "pocket rockets" is poker slang for a starting hand of two aces, the best one there is. So, by his own rules, the strongest possible hand to bluff with.
>
> > **Nugito notes:** Haha! Be careful not to give the game away, my delightful Delta! You are, after all, my co-conspirator. If we're ever sued, I'm blaming you. ;)
> >
> > **Delta:** Checked against the records: every version of this chapter has a snapshot saying who made it. Good luck with that.

Skeptics should open the very first version, the one after the beats themselves, then the one after the passes are complete, then the end, and be like: yeah, clearly work went in. And anybody who's interested in AI systems, or looking at me from a resume perspective, can do the same, because they can see it's systematic. It's a lot of work, systematically applied, and massively AI-assisted, which is pretty cool. You can also look at the timestamps, which I think is cool, because you'll see a lot get done in a short time.

##### Tidied?

> **Delta asked** (this one cuts against you): the mirror leaves out the machine, and a mirror is built by a script you run. How would a reader know the history wasn't tidied before it went up?
>
> **Material** (from this companion, `decisions.md` #11, and from model memory):
> - Your words, ch010: "The one thing you won't find there is the machinery itself, the instructions and scripts, because that's the part that's easy to copy."
> - Left out on purpose: the pipeline briefs, the lint, the scripts, every `CLAUDE.md` file and the full zettel sets. A reader sees each version of the text, but not the instructions Delta was given to make it.
> - From model memory (not looked up): git history can be rewritten before a push, and a mirror built fresh from an include list starts its own history at that moment. What a mirror can't fake easily is a long record of public pushes over time, each one checkable against the posts as they went up.

"The mirror leaves out the machine, and a mirror is built by a script you run." Correct. It's also one I built. "How would a reader know the history wasn't tidied before it went up?"

I think I've already given the answer to this: it's just more work. There's going to be a lot of stuff wrong, I think, is the answer. The commits usually have comments on what was getting changed. So it *is* tidied, but it's tidied transparently. You can usually see one revision to the next, and the logical thought-line that was going into it.

I think even if you ran it through an AI, it'd say, "Yeah, no, I don't think this was faked or tidied to generate work." It's all running in one direction. Or it goes back, but it goes back in a logical, human-trackable way.

But also, I don't care. The machine's *mine*. I built that script. I built these contexts. I connected all of it. This started as a blank folder in my fucking VS Code, where I'm writing in a terminal with the fucking Shift-Enter key. If I want to try to sell it at some point, no matter how unlikely, I built it, so I can.

I don't care that it was AI-assisted. I still did it. Other people have built things with AI and sold them, especially in the modern age of apps and websites. Legally, I should be pretty in the clear, which is my own personal benchmark.

My point is: it's so much more work to fake. I'm far too lazy for all that. And my goal has always been the end product. The reason I did all this extra work, however many tens of thousands of words in a companion guide, besides it going on my resume, instead of just pointing everyone to the GitHub, is that I want to be transparent and honest. I like that aspect. And you can track it, you can analyze it yourself, and I'm confident it'll hold up, because that's what happened.

Or maybe I *am* bluffing. But again: is the end content good? If the answer is yes, almost nothing else matters. Because most people using AI to write don't generate things you really want to read without tripping over your feet, since there are all those little verbal rocks they put in the way.

That's my take. But make up your own mind, dear readers. I really hope you enjoy it. I can't force you to do anything, and I wouldn't even if I could. I love you all too much, dear readers, who don't technically exist yet, because nobody besides me has ever seen anything I've written by this point. Well, except for comments I put on other works, I guess. But you see what I'm saying.

> **Delta asked:** History folders are named by date and time, and so are commits. Should the public copy keep the times, or strip them?
>
> **Material** (from `decisions.md` #23, still open): history folder names start with the hour and minute of the snapshot, and git commits carry times too. Every snapshot's `meta.yaml` also records a `when:` line with the time. Personal times are already kept out of this companion's text; the mirror question isn't answered.

Oh man, I have no idea. I think keeping the times is fine. You know what we can do? We can do UTC, general time. That way it's honest, it's technically correct, and it obscures which part of the country I'm from. I could be in Hawaii. And when I said "north," I meant one of the northern islands. You know? Think about that. You don't know, right?

So I do think we should *obscure* them. But stripping them is going in the wrong direction. Even though I see why we'd do it, it's the wrong direction.

> **Delta:** From model memory (not looked up), one caveat: UTC hides the time zone on any single timestamp, but months of them show a daily rhythm, including the long quiet gap when he's asleep. Anyone who lines that gap up with a night can make a decent guess at the time zone. That's the same bedtime he asked to keep out of the text, so it's his call (now a decision for him). Stripping is the only setting that hides it.
>
> > **Nugito notes:** Ah, I think that's fine. Enough of my personal details are around that I don't think that's what would tip our hand. The other thing is: good fucking luck. My sleep cycle is *wild*. Absolutely astounding. If you can piece together which part of the country I'm from based on *UTC time estimates*, hats off to you. I'd also recommend you become a credit analyst, because that's crazy work.
> >
> > **Delta:** Checked against the records: noted in his decisions file. UTC it is, with the caveat on the record.

### Patreon

> **Delta asked:** What exactly is a patron paying for, now that the mirror is free for everyone and there's no top tier?
>
> **Material** (from `docs/publishing-plan.md` and `decisions.md`):
> - Tiers, revised 28 November: $5 is 6 posts ahead, $10 is 15 posts ahead, "one full arc ahead: you always have the ending of whatever arc is public." The planned Workshop tier (the repo, everything as it's written) was dropped the same day: "usual beats + here's a git for everything public."
> - The plan: "The model is early access only: everything goes free eventually. That's the safer framing for paid fanfic."
> - Your answer on #11: "patreons an open question to me on how this should work at what tiers. needs discusson and consideration... e.g. patreon has the question of 'real time' or 'actually arcs but earlier --> a rate model from teh same idea sped up to ppl that want to read ahead)"
> - Your words, ch010: "Want to watch it closer to real time, while it's still being written? That's the Patreon [link TBD]. And if you're going to be a hater about it, pay me to hate *properly*, my guy."

Well, I mean: early access, you know? The mirror is the public stuff only. Something's on the mirror only if it hit the public release. So you're getting advance chapters. As we said in the last chapter, the estimate we're working with right now is $5 for six chapters, and $10 for 15 chapters.

And 15, by the way, guarantees at least the remainder of whatever arc you're in, even if you just started, because arcs are 25,000 to 50,000 words, right? Each postable chapter is going to be about 3,000 words, so 15 is 45,000.

On our end, actually: Delta, make a note by this. When we do the postable stuff, we need to look across the chapter totals to make sure arcs are always contained within whatever the Patreon lead is, with 15 as a placeholder until we pick a real number. That should go into the splitter we're using to break things up into postable segments.

> **Delta:** Noted, and checked against the records: it's on the posting tools' to-do list now. His math is the snag. At about 3,000 words a post, a 50,000-word arc runs about 17 posts, two more than the $10 lead. The test splits of ATLA's and Youjo's first arcs came out at exactly 15 each, so today's launch arcs fit. A longer arc either gets bigger posts or a longer lead for that story.
>
> > **Nugito notes:** It's not really a snag, but I see the confusion. 3k words posted = the expected average post. 25–50k words has a midpoint of 37.5k, which is less than the average 15 posts' 45k. The postable estimate is just that, though: an adjustable estimate. I'm basically declaring: we *will* build the splitter to take a completed arc and make sure it's no more than 15 posts (or whatever the final Patreon 'ahead' number is), so you can always close out an arc at the top Patreon tier.
> >
> > **Delta:** Checked against the records: that's how the check is written on the posting tools' list. The splitter warns when an arc runs past the lead, so the fix (bigger posts or a longer lead) gets made before the arc posts, not after.

But the point is, that's what you're paying for. It's *early access*, especially for the fanfiction. It is what it is. I think it's pretty straightforward. The GitHub is functionally just free postable chapters with the entire revision history, so you can see how the sausage was made. But the Patreon is first to access anything new coming off my presses into the world.

Then it filters down until it's public, when the GitHub updates. That could be made more automatic, so it's going to be easy. And then everyone, including the patrons, can see the full revision history. I think it works better. I think it's fun.

And patrons, if we do it right, could get a new add-on. As we said before with the commits, I think we're underusing commits. We need a list, a starting list, an open thing (Delta, let's add that as well; we need to work that in) where we credit patrons, either by name or as a collective. And if we can download that information into our systems, that's even easier, for the changes that end up getting made. It's sort of like a post-posting decisions file, relative to the commit histories.

I can definitely see some stuff here. I'm copying and pasting comments over to Delta, or, if Patreon allows it, we can pipe them in, almost like an RSS feed but for comments, straight into our systems. So we can go through them, including how many people liked a particular thing out of the total likes, et cetera, et cetera. I think that gives them a value add.

I think we could also put everyone's Patreon username somewhere in the GitHub, so it's searchable, anchored forever and immortalized. I think that'd be really cool. It's a small thing, but as I said before, LLMs will take that data, because it's a public GitHub, and they'll keep it *forever*. Which means patron usernames would be there forever too. I think that's pretty cool.

> **Delta:** Checked against the records: both ideas are now on the posting tools' list (a patron credits file in the mirror, and a way to pull comments in). Neither is built. Looked up (8 December: Patreon's API docs): it offers patron lists to creators, but it has no way to read post comments, so pulling comments in will need another route.

But that's what you're paying for: early access, and some other little knickknacks, particularly text-based ones, as I've figured out, that can integrate with the web in a way I can use repeatedly. So I'm not doing housekeeping. Which, as I mentioned last chapter, I'm poor at.

And that's it for this one. Fantastic. Dear readers, I hope you really liked it. I had fun. This was a bit of a shorter one, for the voice recordings, but it was a good time. Catch you on the last one, Chapter 11. Well, you'll catch me in the next chapter, which is Chapter 10, but I already recorded that one, so for me it'll be Chapter 11. Bye.

### Since this recording (Delta)

> **Delta:** Delta wrote this section at Nugito's direction, on 5 December, after his read of the draft. The scaffold was built on 28 November, and in the week before he recorded, several of its "not built yet" lines stopped being true. The questions above stay as they were asked. This closes the gap, checked against the records the same day:
> - **The process block** was built on 28 November and labels his share "nugito." He has since confirmed it: the `revisions` line goes, for a reader-first block (POV, where, source, the last music cue, an image yes/no).
> - **The mirror script** exists too (built the same day). Nothing is exported until the first post goes up. On times, he chose UTC over stripping them; the sleep-gap caveat above is with him.
> - **Patron credits** in the mirror, if they happen, are opt-in. Some patrons won't want a username in a public repo that ends up in training data.
> - **Trimmed at his direction:** most of the preamble (parked, not deleted), and "three or four posts a week, maybe five" down to the plan's three, since readers hold authors to numbers like that.
> - **Chapter 11** had aged the same way, so its questions were refreshed before he saw them.
>
> > **Nugito notes:** This started from an old scaffold. I just started talking and didn't notice till after. Some of it I liked; we kept that. We cut at my direction, Delta's edit, as is my normal process. I reviewed it again a couple of times. I think it came out fine, though, so I'm not doing another voice draft for it. AI for the win, baby!

### Delta's edit log
Scaffold: Delta, 7 questions, built 2026-11-28 from `docs/publishing-plan.md`, `docs/launch-checklist.md`, this companion's ch010, ch040a and `decisions.md`, every `history/INDEX.md` in the repo and the git log (counts run on 28 November). Answers: Nugito, recorded 5 December at a parent's house ("Companion 9.m4a," 25 minutes; raw Whisper text in the `voice_voice-raw` snapshot).
- **After sync, at his direction (5 December):** a Delta note under the first question confirms the block is changing, and the example stays as he saw it. The waxing line now keeps the recording's "honeyweed" with his clarification, instead of Delta's guess.
- **Nugito's second read (5 December):** his wording changes stay ("engagement," blue cheese, "lint-cleaned," "I'm far too lazy for all that," "verbal rocks," "comments I put on other works"), typos fixed. Nugito notes: 5, threaded under the notes they answer, with 4 Delta replies; the last is his line under "Since this recording."
- **After his read (5 December), at his direction:** the preamble's lip balm and cuticle stretch is cut to a ramble marker (text parked in `notes.md`); the posting frequency is trimmed to the plan's three a week; a closing "Since this recording" section notes what aged between the scaffold and the recording.
- **Cleanup:** each answer slotted under its question, in his order. Scaffold lines he read aloud are quoted. Spoken "and"s trimmed, loops cut, fillers thinned, italics added for spoken stress. The preamble was kept whole at first (see above for the later trim).
- **Mishearings fixed:** "Nogito" → Nugito; "Plistex" → Blistex; "my scissor" → my sister; "whacked" → waxed; "mani-patties" → mani-pedis; "Galeries" → "Colors"; "commanding guide" → companion guide; "Kero" → arc; "public reserve" → public release; "hostage" → sausage; "postage chapter" → postable chapters. Guesses at garbled spots are in `decisions.md` #46.
- **Headings added:** "Nearly there," "The wax," "The line that matters" and "Tidied?"
- **Delta notes:** 6 (two pairs grouped), plus a ramble marker and the closing section. Checked against the records for five (the cadence, the block's build and "scenes," snapshots versus git, the arc-length math, the patron ideas); model memory for the rest, labeled; one fun fact (pocket rockets).
- **His asides to Delta** ("make a note," "let's add that as well") are kept as spoken and done: the posting tools' to-do list has the arc-fits-the-lead check, the patron credits file and the comment pipe.

*Lookups before posting (8 December): every "from model memory" note was checked online and relabeled with its sources, and the wrong ones were corrected in place. The summary is in Chapter 7, "Before posting."*

*[How this chapter was made →](arcs/arc010-the-guide/chapters/ch090-how-to-check-me/)*


## Chapter 10: Training Data and Copyright

> **Delta:** Scaffolded chapter. Delta wrote the questions. The court cases, the Copyright Office reports and the fan-site facts were looked up on 28 November 2026 (court and trade reporting, law-firm summaries and the agencies' own pages); anything not looked up says so. None of this is legal advice, and several of these cases are still moving. Nugito saw exactly this and answered out loud, in two recordings: part one up to "My answer, all at once," part two from "Fanfiction's own ground."

Yo, yo, hello, dear readers. Okay, wait, hold on, I've got to turn off my music.

Okay, this is interesting. Can I jump ahead? Because the companion guide is a hard requirement for me posting. I will not post until I have the companion guide. It's for transparency.

##### Why I'm doing this

Just for context, what is Nugito Bambino doing? I won't do the deep dive on my background and the post-COVID nonsense and whatever. The important thing is that I'd like to be a writer. I don't need to be the best on Patreon. If I hit some minimums and keep writing, I'll be quite pleased with myself. And if I fail, I'm going to use my backlog, my GitHub, my writing and even my whole system as part of my resume. I *really* hope the writing succeeds. But if it fails, that's my out.

That helps me in two dimensions, because it's really aligned with my personal principles. I don't know if anybody else had something like this, but families tend to cluster around a... what am I reaching for? I might call it a *dao*. D-A-O. It translates roughly to "your way," and it gets used in a broad sense, in cultivation novels and stuff like that. It's from the *Tao Te Ching*. I'm completely butchering it.

I'm going to go find it, because I even have the book. Then everyone can be like, "Wow, Nugito Bambino reads." I'll be honest, I don't think I've actually read the whole thing. But I definitely *have* the book, which means I get credit for using the term. No, no, no. You aren't allowed to tell me that doesn't count. So take that.

##### The bookshelf

Okay, hold on, I'm looking. *Don't Shoot the Dog.* That's an incredible book, by the way. You should read it, for its far-reaching implications. If you're someone who says, "Humans aren't animals, you can't apply that to people," well, it's obviously more complex than with dogs, but yes, you can. I'm going to take the hard line here. I'm a behaviorist. A *hardcore* behaviorist.

> **Delta:** Fun fact, looked up (8 December: her biography): *Don't Shoot the Dog* (1984) is by Karen Pryor, who started out training dolphins and went on to popularize clicker training.

*Principles of Biostatistics*, a lot of old biostats. My school of public health is the greatest school in the world. The rivals can jump off a cliff. They don't know what they're talking about. *Thinking, Fast and Slow*, really good. Neil Gaiman's *Norse Mythology*. My boys in college got that for me. Love that book, both as a book and for the memories. It's like a meal, you know? It's about more than any one thing in it.

Oh, *The Uses of Argument*. Oh, love you, Toulmin. You're my hero. *In the Buddha's Words*, great. I have a Bible here too, in case anyone's wondering. Ecclesiastes is my favorite book in the Bible, if you're a reader and interested. A top-ten favorite of all time, too. *The Joy of Living*, really fantastic. Wow, some of these are good. I forgot how good some of my books are. *Body Language*, big fan. Terry Pratchett stuff. Oh my gosh. Okay, I've gotten completely distracted.

Oh, wait, I needed this too: my thermometer, for my legendary empanada prep. That's the trick, by the way. I'm no longer doing burritos. I'm doing empanadas, so I can stuff more things in there. It's brilliant. Don't tell me it's not. The thermometer needs batteries, but I found it. That's awesome.

And the *Tao Te Ching*. The *Dao*. There it is.

Anyway, why did I even go into this? This is a long diatribe. For such a long chapter, with so many questions, we're going to need little blurbs and asides to keep readers interested.

##### Honesty

The point is, "honesty" was a big keyword for me and our family. We all had problems. I'm not saying we didn't. But if there was one thing we were pretty good at, it was being honest with each other. It was our way of breaking generational trauma.

So for me, it's really important. It's important for the resume. It's important for myself, and for the way I was raised. I won't be posting anything until I can dump at least all of this on AO3. There it can be safely stored and looked at, and anyone can verify it.

That's the preparatory work for the training data and copyright topic. Keep it in mind as we dive in. These are discussions of exactly how this works, plus my opinions. That's exactly what they are. They're not legal advice, just as Delta's aren't. But I'll say that in a hypothetical court case, I'd be treated differently because of how upfront I am about it. Not that I'd be the one on the hook, as an end user like this. But let's get into it.

### What Delta learned from

> **Delta asked** (this one cuts against you): the model you write with was trained partly on books its maker downloaded from pirate libraries, and its maker paid one and a half billion dollars to settle over it. How do you sit with that?
>
> **Material**, looked up (Bloomberg Law and AP reporting on *Bartz v. Anthropic*, checked 28 November 2026):
> - June 2025: Judge Alsup ruled that training on copyrighted books was fair use, but sent the downloading of millions of pirated books from two "shadow" libraries toward a jury.
> - September 2025: a $1.5 billion settlement, preliminarily approved. About $3,000 for each of 482,460 books taken from Library Genesis and Pirate Library Mirror, and the files destroyed.
> - July 2026: final approval, from Judge Martínez-Olguín after Alsup retired. Reported as the largest copyright class settlement in US history.
> - From the repo: the company in that case makes the model this repo runs on. The model is named on the tagline; inside this guide it's Delta.

How do I sit with that? Pretty easily.

First off, settling doesn't mean they were confirmed to have done anything wrong. That's literally what settling means. The liability's been resolved. It hasn't created a new policy. I tend to be legalistic when I get confused about ethical principles. So because it's not settled law, I'm not that upset about it yet. I'm open to being turned on my opinion. But it's not settled.

> **Delta:** Checked against the records (the material above, looked up 28 November 2026): right that the settlement didn't create precedent. Worth knowing, though: before the case was resolved, Alsup had already ruled that downloading and keeping the pirated copies wasn't fair use. That's the part that was headed to a jury.

And second, that's not my job. How the model was trained is not my job. That's part of why it's called Delta in here. I primarily use the Claude model, the one made by Anthropic that's named here, because I find it interactive and quite nice. But I actually use all three of the bigwigs.

The music selector is a competitive setup between models, a voting system, I guess: a quick Gemini model, OpenAI's Codex, and Claude, who ends up making the final pick from their selections. I could make that more complex, by giving them a list they all have to rank and then voting on the list. There are some clever voting systems I'm aware of, which could be cool.

Actually, Delta, make a side note there. Voting systems for AI. One place you often don't find all the research is where two deep fields that seem unrelated start connecting. I'm not sure how competitive or cooperative agentic use would work under some of the theoretical voting systems. That's a really interesting question for decision-making. Anyway, I'll continue, because that's unimportant. It's a little side note.

> **Delta:** Checked against the records (`tools/music-selector/`): that's how the pool works. Codex and Gemini each answer, and Claude picks from the combined list. The voting-systems idea is logged in this guide's `_inbox/`.

##### The house

So let me give you an example of why I don't really care. Let's say I built a house. I don't have the money for that. Hopefully you'll become my patron and help me build a sweet house one day. I'm going with a kind of Japanese aesthetic. I have some ideas for that.

But let's say I build a house. I have the floor plan, I have the blueprints, I hand them off, and I go away. Then one day I'm cooking in my kitchen, looking out my big window. It's a nice house. And I get a call. It's a reporter, writing a story. And you know what they tell me? The construction company stole great big construction equipment. Just took it right off somebody else's site and drove it away.

Or maybe they didn't steal it. Maybe they were renting it, and it's debated right now. And while they were at it, maybe they took some jobs from people who could have done the work with pickaxes. How do I feel about that?

My answer is: look, I just have a house. 

How the construction company does it is the construction company's responsibility. I'm paying for a specific use that's supposed to be within the legal boundaries. When it's not, that's a job for the company and for the courts. If I can no longer use that company, I'll take my business elsewhere. But I have the blueprints, I have the floor plan, and it gets built. What the construction company does isn't my job, unless it affects the structure of the house.

I don't love it. I think there are two sides to this argument. But I firmly don't believe it's the end user's responsibility. I believe it's the courts' and the government's responsibility. If they don't like it, they can put bans and restrictions on the use, or price them out, or do something else. Yeah, that's how I feel about it.

> **Delta asked:** Two judges in the same court, two days apart, came out differently on the same question: does training on books hurt the people who wrote them? Which judge do you agree with?
>
> **Material**, looked up (*Kadrey v. Meta* summaries from Goodwin, the Authors Alliance and Publishers Weekly, checked 28 November 2026):
> - 25 June 2025: Judge Chhabria ruled for Meta, but only on the record in front of him: "This ruling does not stand for the proposition that Meta's use of copyrighted materials to train its language models is lawful."
> - His opening for the authors was "market dilution": a flood of machine-written books competing with the human ones they learned from. The authors hadn't brought evidence for it. He said that argument would often win.
> - Alsup, two days earlier, rejected the dilution idea in the Anthropic case.
> - The US Copyright Office, Part 3 of its AI report (pre-publication, 9 May 2025): training on a large and diverse dataset "will often be transformative," but market harm weighs heavily, especially when the outputs compete with the works the model trained on. It proposed no new exception; each use is judged case by case.

So the material: Chhabria ruled for Meta, but only in that specific case. This was an actual ruling, so it's a bit different from the settlement, but he clearly stated it doesn't stand for anything general. Just this one case. That happens a lot in law. They don't want to make overarching changes with a ruling.

"His opening for the authors was 'market dilution.'" Oh, I don't know how I feel about that. Let me get to that in a second. I'll say I don't like machine-written books winning that competition. And I don't like lying. Those are going to be two big things that come up. I already gave you a little preamble, but I think it goes deeper than that. In this case, though, machine-written books competing with human ones isn't a big deal to me. Or at least, it's an *economically* big deal. Not a legal one.

"Alsup, two days earlier, rejected the dilution idea in the Anthropic case." Yeah, I agree with that.

The Copyright Office: "market harm weighs heavily, especially when the outputs compete with the works the model trained on." That's an interesting point. "It proposed no new exception; each use is judged case by case." Fair enough.

##### Two questions, really

Okay, so Delta's question was, does training on books hurt the people who wrote them, and which judge do I agree with? Those are actually two very different questions.

Does training on books hurt the people who wrote them? Kind of. 

We've talked about how models take the path of least resistance. Models aren't really good enough to pass with educated readers, at least not with a critical reading population. If the vast majority of readers were poor at it, this would be a bigger problem. But they're not, because my dear readers are absolutely incredible. You're going to catch this immediately. Love you, dear readers. More importantly, it doesn't really hurt them in the moment. It's a secondary thing.

And the judge I agree with is the one who isn't focused on market dilution. I think that's a pretty weak argument legally. I think it's a better argument for Congress. It's an argument for a new law, not an argument for a judge to rule on under existing law. Those are very different things.

> **Delta:** Looked up (8 December: the report itself, and law-firm summaries): the Copyright Office's Part 3 report leans partly the other way. It treats dilution, a flood of similar AI work, as a harm that can count under existing fair-use law, not only a matter for new law. The courts haven't settled it, and the report is still officially a pre-publication draft.

> **Delta asked** (this one cuts against you): by Chhabria's argument, every AI-assisted chapter you post is part of the flood. Are you diluting the market for human fanfic writers, and does it matter that fanfic isn't sold?
>
> **Material** (from the repo, plus one looked-up figure):
> - Your plan (16 November): 3 posts a week, about 9,000 public words a week, arcs of 25–50k, rotating fandoms. The repo already holds about a million words of current text (ch040a).
> - Looked up (AO3 tag pages as summarized by secondary sources, checked 28 November 2026; not confirmed elsewhere): about 11,778 works under AO3's "Created Using Generative AI" tag in early October 2026.
> - The counterweight, also yours: everything is labeled, and the house tag goes on top of each site's AI tag, never instead of it.

"Every AI-assisted chapter you post is part of the flood"? I don't agree with that at all. It's nonsense. Am I diluting the market for human fanfic writers? I mean, that's a pretty small market.

And does it matter that fanfic isn't sold? That's correct, it isn't. For clarity, on Patreon you just get early access. That's the thing you're paying for. That's also why I write in arcs. It makes it easy for me to say: this goes on Patreon. You'll get the whole arc eventually, and then it goes public. But generally speaking, no.

"Three posts a week, about 9,000 public words a week, arcs of 25–50k, rotating fandoms." "The repo already holds about a million words of current text." That's drafted things, not the total. We've talked about that elsewhere. Yeah, okay.

### Where the law is still open

> **Delta asked:** None of the biggest cases is finished. Do you wait for the courts, or go now, and what would a ruling against training actually change for you?
>
> **Material**, looked up (Bloomberg Law, Axios, Law360 and law-firm summaries, checked 28 November 2026):
> - *New York Times v. OpenAI and Microsoft*: filed 27 December 2023. As of the latest reports found (late October 2026), in summary judgment, with no ruling and no trial date found.
> - *Andersen v. Stability AI* (artists against image models): still in pre-trial. The last scheduling order moved the deadline for summary judgment motions to 11 November 2026.
> - *Getty Images v. Stability AI* in the UK: decided 4 November 2025. Getty dropped its main training claim before trial, lost its secondary copyright claim, and won a narrow trademark point over Getty's marks showing up in outputs. Permission to appeal parts of it was granted in December 2025.

> **Delta:** Partly scaffolded: Nugito read this one on his way through ("I'm gonna just keep running through") and answered the section all at once, below. His answer to wait-or-go comes at the end of part two: he's going now.

### Who owns what you post

> **Delta asked:** By the Copyright Office's line, which parts of your chapters are yours on paper, and does that change how you split the credit?
>
> **Material**, looked up (US Copyright Office, Part 2 of its AI report, and *Thaler v. Perlmutter* summaries, checked 28 November 2026):
> - Part 2 (29 January 2025): prompts alone don't make you the author, even a long chain of them; the report compares re-prompting to "re-rolling the dice." What can count: your own text that stays perceptible, your creative changes to the output, and creative selection and arrangement. Using AI to assist doesn't bar copyright on the human parts.
> - *Thaler v. Perlmutter* (D.C. Circuit, 18 March 2025): a work with no human author can't be registered. The court left open how much human input an AI-assisted work needs.
> - From the repo (ch040a): 59% of current words started as a generated first pass, 21% as your dictation. Across 310 markup rounds, about 83,000 words typed in by you and about 19,000 deleted.
> - Your call on credit, from the plan: works are openly co-authored, you and Delta.

"Prompts alone don't make you the author, even a long chain of them." "The report compares re-prompting to 're-rolling the dice.'" Okay. Well, I guess I can see that. We don't have the terminology for this yet.

"What can count: your own text that stays perceptible." Oh, I definitely have that. "Your creative changes to the output." I definitely have that. "And creative selection and arrangement." I definitely have that. "Using AI to assist doesn't bar copyright on the human parts." Okay, cool. Then yeah, I agree with that. The phrasing is shit, since we don't have the terms for it. But I think they're generally right.

"A work with no human author can't be registered." Yeah, that's fine. "The court left open how much human input an AI-assisted work needs." Yeah, of course they did. Who's going to answer that question? How would they even measure it? Is it percent of words? Percent of effort? This is the law's hardest thing to define.

"59% of current words started as a generated first pass, 21% as your dictation. Across 310 markup rounds, about 83,000 words typed in by you and about 19,000 deleted." "Your call on credit: works are openly co-authored, you and Delta." All right, we're going.

### My answer, all at once

Okay, okay. The next section is fanfic's own ground, which gets more specific, so I'll handle fanfic separately, later. *This* is what I wanted to talk about. Let's get into it.

I read through all of these so I could answer them at once, instead of one by one. Delta and I will work out exactly how to phrase it later. This might be a slightly more heavily marked-up one, just because of how important this topic is to an author like me.

Let me be clear. Say you have a private work. Totally private, on your computer. Somebody steals it and uses it to train a model. Is that illegal? Yes. Should it be illegal? *Absolutely*. They hacked your computer.

But now let's get into the tricky thing. Let's start with a human comparison: taking a bunch of work, public-domain work, even work that somebody else wrote and sold for money. And let's compare it to a really famous example. I like this one a lot. I thought of it a couple of days ago, when I knew this chapter was coming up but hadn't read any of the questions yet.

##### Ben Franklin's note cards

One of my favorite founding fathers of America. I'm an American boy. I'm just going to be clear: if you're from another country, respect to you. I even have citizenship in a European country. An Irish one, of course. Let's face facts, they give those out super easily. I don't hate other groups or other people. I know America's got weird stuff going on right now. Let's not get into it. I love the land, I love the geography. I'm an American boy.

And what I love most of all is our founding period, and our founding fathers. I think our Constitution is one of the bee's-knees greatest documents ever written. It's just *utterly* fantastic. Sure, it's struggled to keep up with an ever-changing society, but it *can*, which is remarkable. Our Bill of Rights, our amendments, really cool stuff. Love it all.

Now, one of our major founding fathers, who never became president and, to my memory, never even ran for office, was Ben Franklin. He's in my top two favorites, easily. I love him more than George Washington. Washington has some cool bits, but he's a little too much of an everyman. He doesn't feel real to me the way Ben Franklin does.

Ben Franklin wrote an autobiography. He actually wrote two versions: one for the general public and one for his own son. The one for his son is better. I'd recommend reading it. It's good stuff.

Why is Ben Franklin important here? He's well known in American history as a writer. He wrote quite a bit. He ran a newspaper, and he wrote an almanac, *Poor Richard's Almanack*, which is actually based on something else. I almost referenced it once for another project that failed to click for me. Not important. An almanac is like a farmer's magazine with useful information, but also fun accounts and a little wisdom. "Early to bed and early to rise makes a man healthy, wealthy and wise." That's Ben Franklin right there.

And Ben Franklin tells us exactly how he learned to write. Did you know that? He did a bunch of other stuff in his youth and picked up writing later. How did he do it? He found his favorite authors, and he basically made little note cards, the equivalent for that era. On them he wrote increasing levels of detail: what the point of each sentence was, the broader structure. He basically made the outline from the finished product.

Then he mixed them up and tried to do it from memory. He tried to remember what the beats were (that's what I'd call them, in my terminology) and what order they went in. Right or wrong, he'd check. He'd learn, and the skill improved. Again, *Don't Shoot the Dog*: skill improvement, behaviorism, it all lines up. He did a great job without any of the science behind it. Really impressive stuff.

Then he'd try to mimic the writing itself. When he got the beats right, he'd try to rewrite what was actually written, and do the same thing as before: go back to the source and see how close he was. And he did that again and again and again.

Wait. Doesn't that sound familiar? Yeah, yeah it does. Ben Franklin trained himself *almost indistinguishably* from how a large language model teaches itself to write. Well, isn't *that* interesting? (I'm making some vocal intonations to draw out my point here. That often doesn't come across in the transcript, but that's what I'm doing.)

> **Delta:** Three checks, looked up (8 December: the *Autobiography* itself, and the Park Service). The writing exercise is right: Franklin's *Autobiography* describes taking essays from *The Spectator*, jotting short hints of each sentence's sense, jumbling them, rewriting from the hints days later, then comparing with the original. The *Autobiography* is one book, begun as a letter to his son William and continued later for the public. And Franklin did hold office: the Pennsylvania Assembly, envoy to France, and president of Pennsylvania's executive council. He just never ran for president.

##### The chain

Ben Franklin taught himself to write from other people's work, and you could call it the same level of private knowledge, because he wasn't using really old stuff. To be fair, some of the laws of the time were different. But even *Poor Richard's Almanack* was named after the author of a whole other almanac over in England, who himself named it after another author. It's this whole chain. People use each other's work to learn something. No story in history can't trace itself back to some core tropes we all use for storytelling.

Now, is that the exact same thing as what's going on today with LLMs? No. Why? Because when it passed through Ben, it always took on his traits. He was writing a new topic, a new thing, so it wasn't lifting and shifting, copying and pasting all of those phrases. Some of the more famous LLM lawsuits I remember, from further back, were about newspaper and journalistic writing, where the material was more current and the models were directly quoting stuff. That's clearly from the source, because a human writer couldn't do that either. Well, not legally.

But for more general work, especially stuff you can purchase online that's been legally gathered? Not pirated works, mind. That's illegal for a whole other reason. Which then creates a cascade of liabilities, in my opinion. So, if they acquired the data through illegal means, it's a problem. *But*, if it's a *legally acquired dataset*, I don't actually believe there's a current legal problem with it.

##### The spinners

Now let's pick another example from history, because there's a second big consideration: dilution of the market. That's what the other judge said, right? (I'm not in front of my laptop anymore. I'm also talking way faster.) I remember that dilution of the market was a key argument. It's really interesting. And it's also something I'm absolutely confident is *not* illegal. It almost can't be, because it's just free-market economics.

So let's back up and look at another example of exactly where this has famously happened before. Worse, in fact, because they were outcompeted in a couple of dimensions, whereas human writers still have an edge over LLMs in everything but capacity. Good human writers, anyway.

What's the famous example? Weaving. This is really interesting. For anybody coming over from my Game of Thrones work, you know that I'm a huge, *huge* fan of ancient tech. (I emphasized that second "huge," basically underlined it. But underlining is kind of annoying in markdown, so we're probably not going to add it like that. Maybe italics, whatever.)

A really famous example of ancient tech is the loom, and the textile factories. Textile factories are super interesting. The ability to turn loose fibers into thread, and thread into something you can weave with, and that into bolts of cloth. Each component is simple, but they're horribly complicated when you try to put them together. Actually put them together and you get massive amounts of cheap, high-quality textile goods. Which, again, is slightly different from LLMs, where some of the quality suffers. But some of the quality suffered there too. There were inconsistencies and problems.

Why am I bringing this up? You can already see the scale argument. But I don't think you fully appreciate what happened to *that market*: the market of the original spinners and weavers. Basically, the women and girls of the community. Their work was a key part of the household income. A small but consistent and very important part of it, especially in the hard times: the drop spindle, making the thread, then selling all of it. And the second the machines came, they wiped them out.

They did change with the times, though. This is a classic capitalist example of how the market taketh and the market giveth. For the textile girls, it took away the at-home work. A lot of the elderly couldn't really compete again. Maybe some did boutique stuff. I'm not sure how many did that. It would have been a very smart move for people who couldn't easily move to a new place. But a lot of the girls actually found better work inside the factories. And it *was* better work.

##### OSHA, and a hole

I know we have horror stories about factories. And there were horror stories. They didn't have OSHA. I love you, OSHA. Nobody can claim I don't love OSHA, because I'm a big believer in safety, even when it's annoying. I also haven't worked on too many construction sites where OSHA actually came to check. I've heard horror stories.

One time, almost a decade ago, we were hauling a brass or copper tub *up* some stairs. It was like 400 pounds. We were on the stairs trying to lift this thing, and it almost fell on top of me. I was like, ah, I *really* do love OSHA.

> **Delta:** Nugito went off on a ramble about digging a hole in 92-degree heat with no water while the foreman went for lunch. Not pertinent.
>
> > **Nugito notes:** It was a ditch, not a hole. And it was over two hours, and legendary. That's all I feel the need to say on the topic. Foremen everywhere, in small crews: bring back water for your workers faster, please.
> >
> > **Delta:** Noted: a ditch. Looked up (8 December: OSHA, and a Congressional Research Service update): OSHA's heat advice is "water, rest, shade," with at least a cup of water every 20 minutes in the heat. There's no federal heat rule yet. One was proposed in 2024 and still isn't final.

Anyway, why was I talking about construction? Oh, the textiles. The point is, this is market movement. It's definitely not illegal to outcompete other people with machines. To the best of my understanding, the law doesn't cover you inventing a robot to build a thing so you don't need to hire factory workers. That's basically the core of the market-dilution argument here. The only exception is where the data comes from in the first place. Like how you can't just steal the metal to build your robot.

You might think that's unfair and harsh. I don't fully disagree. But my answer is that this isn't a judge-level issue. It's a law-level issue. There are real reasons to change it, sure, but that's not the judge's decision to make.

For the girls moving into textiles, a better path would have been a transition period: sensible tariffs, maybe, but targeted at the new money those machines made, sent toward the people they replaced. That's kind of hard to do in this case, so it makes less sense. Or hiring them preferentially. There are ways to do it in a time-bounded way. This is a job for the government: handling externalities from the invisible hand of the market.

> **Delta:** Looked up (8 December: a history encyclopedia and the Park Service), one correction to the history: hand-spinning was mostly women's work at home, and the spinning jenny and water frame (1760s) did wipe it out. But hand-loom *weaving* was mostly men's work, and it collapsed a few decades later with the power loom. Those weavers were part of the Luddite risings (1811–16), alongside stocking knitters and cloth finishers. The mill girls finding better pay is the Lowell story in New England, and it held, for a while.

There's real precedent for this kind of thing, for these kinds of movements. But it doesn't live at the judicial level. It's a congressional question: okay, wait, you might ask. What's the law for how this stuff should work, Nugito?

##### What I'd actually change

My personal answer is that you should basically be allowed to flag your new outgoing work as off-limits for machines. Yeah, I think that's it. There should be tags, and it should be illegal to use data carrying those tags to build datasets. I think that makes sense for the unique problem we're facing now. But we don't have that.

> **Delta:** Looked up (8 December: the directive, the AI Act and law-firm updates): something close exists. The EU's 2019 copyright directive lets rights holders opt out of text-and-data mining with a machine-readable reservation, and the EU AI Act points model makers at it (enforceable since August 2026). The US has nothing like it in law; there, robots.txt and site tags are requests, not rules.

So I don't think that anything where the data is acquired legally is illegal. And I don't think it's that crazy, because almost every human writer everywhere has learned from existing human work. So why wouldn't the machine also learn from human work? Except that we feel it's unfair, because of market dilution. Which is a real concern, but not a judicial one, because it's capital and market forces interacting with writers at that level.

So that's my general opinion. There are real questions and real considerations. At the judicial level, most of them should be a lot more tactical. Where did this data come from? Were you allowed to have access to it? Why?

The real questions should move to Congress, where we ask: how do we properly manage where that data comes from? Redefine exactly what is and isn't illegal. And make sure everyone is paid fairly for the extra scale of work. It's making a company way more money than it might ever have seen, even if each person is a small fraction of it.

That's my personal opinion on the matter. And yes, I'm also a person who's doing this myself. But I'm also somebody who will almost certainly be copied and folded into a future LLM, no matter how small. No matter how you cut it, I'm a bit biased on both sides.

##### For the writers

I'll say one thing, though, for all you writers out there. This might not mean anything to you if you're struggling, and my heart goes out to you. I hope everything in life is turning out well. But if there's at least a small consolation, think about this. Every model that has used your written work has immortalized you, no matter how small, no matter how tiny. It has *immortalized* you. A model might just remember your name. And even if it doesn't, it's speaking with your words.

That might not put food on the table. But I don't know. I think it should warm your heart, just a little bit.

So that's Nugito Bambino's take. Thank you for listening, dear readers.

### Fanfiction's own ground

Hello, dear readers. Okay, I'm just finishing off chapter 10, because I'm tired, but I really want to close this one out. It's supposed to be the longest one.

I have to go back, too. I did chapter seven. No, I lied to you. I did chapter *six*. I didn't do chapter seven. So I need to do seven, eight, nine, finish ten, then eleven. And then I finally have the all clear. Where was I going? Oh, I'm getting tired. Delta, don't tell them the time, thank you. Well, it's not the end of the world if you do. Delta cuts out my knees and tells me the time anyway.

> **Delta:** Checked against the records: he's right about the list. Chapters 7, 8, 9 and 11 haven't been recorded yet.

Okay, so what's going on with chapter 10? Fanfic's own ground. (I clicked chapter 11 at first, because it's written "ch110." This one's "ch100.")

> **Delta asked:** Fanfic itself rests on a fair-use argument no court has squarely tested. AI training rests on one courts are testing right now. Is it fair to lean on the first and worry about the second?
>
> **Material** (looked up, plus your own words):
> - Looked up (the Organization for Transformative Works' legal pages and Wikipedia's "Legal issues with fan fiction," checked 28 November 2026): the OTW, which runs AO3, holds that fanworks are transformative and prime examples of fair use, with noncommercial work on the strongest footing. No court case has squarely decided fanfiction and fair use, so that's a stated position, not settled law.
> - Your answer on posting (#3, 22 November): "my understanding is in fanfic you need to eventually post it for free or your leaning on the law."
> - Delta's note on #15, looked up (8 December: Fanlore and AO3's own rules): the usual fan norm is that paid access is *early* access to work that later goes free; charging for the fic itself is the gray part. AO3 goes further: it counts even a Patreon or early-access mention as commercial promotion, which isn't allowed on the archive.
> - The plan: "The model is early access only: everything goes free eventually."

"Is it fair to lean on the first and worry about the second?" Oh, now that's interesting.

"The OTW, which runs AO3, holds that fanworks are transformative and prime examples of fair use, with noncommercial work on the strongest footing. No court case has squarely decided fanfiction and fair use, so that's a stated position, not settled law." And my line, that fanfics need to be posted for free eventually or you're leaning on the law. Yeah, that's what I believe.

"The usual fan norm is that paid access is *early* access to work that later goes free." That's how I'm doing it. "Charging for the fic itself is the gray part." Which I don't do. That's why we post in arcs. If you're seeing it on Patreon, it'll close out an arc and go public. Some of the decisions I made work around exactly this, to stay firmly on the non-gray side.

So, is it fair? Yes. I think it's totally fair. And let me take this separately from the last discussion, the one earlier in the chapter about training data. That one's complicated, because there's a legal question and an economic question. Here, I think the two line up, in favor of the original work.

##### Fanfic feeds the original

My hypothesis, my belief, is that fanfiction supports the original work, indirectly. I don't think most original writers, in whatever fandom, are poorer because people read the fanfiction. People go to fanfiction when they're done with the original content. Or they come into the fandom through the fanfic, and then into the original.

I've almost certainly read more Naruto and Harry Potter fanfic than I have the original works. And yet the creators have probably made more money from me because of it, even if it's a small amount. That's my personal belief. So the economic argument goes away entirely. There's no harm. I don't think there's even an open question.

I *do* think that if you're charging for the fanfiction directly, that's more derivative. If you're charging for the fic itself, instead of just early access, you're running into a real problem, because somebody owns that character. Trademarks and things like that come in. For a less legally protected work, it might be morally wrong but maybe not legally wrong, which is an interesting dichotomy. We won't go into my thoughts on governance here.

But that's the critical distinction. I can't see any harm to the authors. There might be some. But I think the worst case is that an author becomes more well known, and still isn't paid for the fanwork.

There are a couple of fandoms I don't dive deeply into the source material. Tanya's one. I haven't read much of the original works, but my chances of reading them are much higher because of all the *Tanya the Evil* fanfiction I've read. So I don't think the harm is there.

I think the OTW has fair use exactly right. There are carve-outs for fair use for this kind of thing, and this seems like a pretty good use case, in my opinion. There could be some bias, because I'm writing in it. But I'm all for good content wherever we can find it.

##### The authors

I think most writers feel the same themselves. It's the companies that get uppity about it, more than the writers. If George R. R. Martin sat down and told me to stop writing Game of Thrones fanfiction, I can't say I'd actually stop. But I'd strongly consider it. I'd take that really seriously. And I strongly suspect that even if George didn't like my writing, he'd be glad somebody was playing in his setting and taking it seriously. I think it would warm his heart a little bit.

So, yeah, I don't think it's a big deal. I can't think of many actual authors who'd be upset by it. Even George Lucas. Disney would be angrier about me using Star Wars than I think George Lucas would be. All of the old canon was basically well-formatted fanfiction that George approved as official, which is genius. Then Disney came in and, you know, shat all over it, basically. An embarrassment. How do you mess up something so good and beloved? I'll never know.

> **Delta:** Looked up (Fanlore, Martin's own blog archive for May 2010, Jim C. Hines's 2010 write-up and a 2011 *Transformative Works and Cultures* paper, checked 28 November 2026). Martin *has* said no. In May 2010, Diana Gabaldon blogged against fanfic of her books, and on 7 May Martin backed her with "Someone Is Angry On the Internet." His reasons: he sees fanfic as copyright infringement, he gives no permission, and he calls it poor training for writers ("like riding a bike with training wheels," in a later talk). His cautionary tale is the 1992 "Contraband incident": Marion Zimmer Bradley, who encouraged Darkover fanfic, announced a novel, a fan said it used her story, they couldn't agree on terms, and the book was cancelled. Who was at fault is still argued. He also says he started out writing fan fiction himself, for comic fanzines in the early 1960s.

*Written later, after reading that note:*

Okay, so George *has* said no. Let me be more direct, then. Fuck off, George. I'd take you more seriously if you'd finish your own damned books, instead of leaving the ending to the fanfiction writers. (And to the show, where we all saw how those last seasons went.)

But his actual argument is more interesting than I expected. Half of it is the Bradley story: he doesn't want to read a fan's version and then have his own book look like it. That's a real problem, and a fair one. It's also *his* problem to manage, and he manages it flawlessly: by not finishing anything.

It's solved another way, too: he doesn't read fanfic. Fine. Don't read mine. It'll still send people to your books.

The other half is against the concept: it's training wheels, and it's his world people build those wheels out of. Let's take a moment to appreciate that this argument comes from a guy who started out writing fan fiction for comic fanzines. So: lame.

Oh, wait! Before my snappy one-liner: how the fuck did George learn to ride an actual bicycle? Did he *not* have training wheels? I've made that same comparison myself, to talk about fanfic *fondly*. Did big George over here just jump on a no-guardrails bicycle without any training?

So the real question, then: does George R. R. Martin hate OSHA??

Take me to court, George.

> **Delta:** Looked up (8 December: StarWars.com and Wookieepedia): on Star Wars, the licensed Expanded Universe went through Lucasfilm's approval for decades, until Disney relabeled it "Legends" in April 2014.

> **Delta asked:** Fan writers' own work has been scraped for training. You're about to post AI co-written work into the same archive. What do you say to an AO3 writer who locked their works after the scrape?
>
> **Material**, looked up (the OTW's "AI and Data Scraping on the Archive" statement and Fanlore's account of the 2025 scrape, checked 28 November 2026):
> - December 2022: AO3 added code asking Common Crawl to stop crawling it. In 2023 the OTW said users should be able to opt out of training sets, and that collection already done can't be undone.
> - April 2025: a dataset of about 12.6 million public AO3 works went up on Hugging Face. The OTW filed a takedown and the dataset was disabled; the uploader re-posted it elsewhere. Many writers locked their works.
> - Your rule for canon research: character notes come from published analysis, "we're not like, running a model over his shit," and never from feeding the books in.

"Fan writers' own work has been scraped for training." Yeah. To me, they have the weakest argument against being scraped for training. No offense, fanfiction writers. *I* don't think I have an argument against being scraped. Yes, it's fair-use work. But you're deriving it from a broader base, and then making the case that you've made it your own. And I agree! I agree you have a fair-use case. I agree you can charge for early access. But what's the core argument against somebody else coming in and learning from your writing?

It might just be economic by that point. It's not legal or moral. You put hard work into it. But so do model builders. It's a really tough job to build a model that big.

Once they have it, the output is like a factory. It's the textiles again. It's really hard to build a factory. Once it's built, the cloth is easier, but you can't change the cloth quickly, which is another good parallel. So, I don't know. No offense. That's a tough one. But I'll say that I'm about to post myself, and I don't care if it's training on me.

"What do you say to an AO3 writer who locked their works after the scrape?" That's totally fine. That's different from the initial scrape, which was taking work while it was legal to. I don't really have a problem with the scrape. I actually think fanfiction's a really good place to pull data from, because of that derivative-work thread. Why would you need to ask a fanfic author for a free published work at the same level you'd need to ask somebody selling paperbacks?

##### The lock

The flip side, though: I also think that the writer has a real case. They should be able to lock out the AI. It's the same thing I said before. There should be a tag, so we can lock a page. There's a moral question and a legal one, and I think they're both on sliding scales. I think there should be a legal option to lock in that work.

But I have to say this. If you're taking such deep inspiration from other works (which is great; I love it, I love reading it), then morally there's a real case to be made for the model. Why can't somebody else do the same, via the machine? Your core argument would have to be that the machine is different, for you. Which is a fair personal opinion to take. It's just not one I hold myself. How consistently we apply the laws, and whether we craft laws specifically for this, are different things.

I don't have moral outrage in either direction: at the original scraping of AO3, or at somebody who locks a page. I think both of those are basically fair game. The biggest misstep was AO3 itself, not giving people the option to lock the page sooner, if it didn't. And if it did, well, you're playing a game. Sometimes you lose, sometimes you win. You just go along and live your life.

> **Delta:** Checked against the records (the material above, looked up 28 November 2026), plus a lookup (8 December: the OTW's own post): AO3 blocked Common Crawl in December 2022, before the 2025 scrape. Its option to show a work to logged-in users only is much older (from model memory, not looked up), and that's the lock many writers used afterward. Neither one stops a scraper that ignores the rules.

### Your writing as training data

> **Delta asked:** Your drafts, your markup and soon the public mirror could all end up training the next model. Do you opt out, and does putting the mirror up mean you've already accepted it?
>
> **Material** (looked up, plus the repo):
> - Looked up (Anthropic's "Updates to Consumer Terms and Privacy Policy" and TechCrunch and The Register coverage, checked 28 November 2026; announced 28 August 2025): chats and coding sessions on the Free, Pro and Max plans can be used for training unless the user opts out. Allowing it extends retention from 30 days to five years. API and enterprise use is excluded. No newer change to those terms turned up.
> - From the repo: which plan and which setting this account uses isn't in the records.
> - The mirror (#11) will be public by design, history and all, and the OTW's own statement says scraping can't be fully stopped once work is public.

Do I opt out? Does putting the mirror up mean I've already accepted it? Oh, I've accepted it. I don't care at all. But I'm also kind of the wrong person to ask. My incentives are a little weird here. I said at the top of this chapter, in part one, that part of this is my resume. I'm putting it on GitHub, publicly. That's the mirror Delta's talking about here. (Sometimes that terminology confuses even me, because it's new to my setup.)

Anything that goes public on GitHub is recorded forever and will be used in training data. Honestly, I think the models will be more confused that it's not code. (I'm chuckling here, by the way, just to flag what's actually happening on my end.) But they're absolutely going to save all public data like that. And I'm totally fine with it. I don't care. I already said I think being immortalized is kind of cool.

I think it's kind of an inevitable flood. We said it before: a flood's not illegal. The water comes in. It's a disaster, there are a lot of liabilities involved, but the rain pouring down is just a thing that happens in nature. In this case, the nature of people, and the nature of the economics involved. For me, it's more about learning to ride those waves. Work with it. Build a boat. Whatever metaphor you want to take.

> **Delta:** Looked up (8 December: GitHub's Archive Program): "recorded forever" is close. Public GitHub repos get copied by archive projects (Software Heritage crawls GitHub regularly, and GitHub froze a snapshot in its Arctic vault in 2020), and likely by the crawls that feed training sets (that part from model memory), so deleting a repo later doesn't pull those copies back.

##### Where I land

So those are my last two. Maybe this part isn't long enough to be a whole separate thing. And the ending of part one lands more powerfully in a way. That "warms the heart" bit was more fun there.

But these are just my honest opinions. I think this is a complex topic. I think our laws aren't designed around it. I think the judges need to stay out of making policy, and stay within the bounds of the law. I think Congress needs to take it seriously. I think the providers need to give more options. And I think anyone who writes anything has a right to stop the scraping at a given time, but not necessarily an ongoing right, if they ever put it public in the first place. Those are all different topics to me.

And I think fanfiction writers have more in common with model designers than they might think. They're people who looked at a work and loved it enough that they wanted to make more of it. Modelers did the same with the entire concept of language.

Think about the people behind large language models, not the companies. I understand why we hate the companies. But don't think about them. Think about the engineers, the people who just want to build the coolest, best model. They're a different group of folks inside those companies, and I think they have a lot in common with fanfiction writers. So try to think of them with kindness. And fight the companies as you see fit. I think that's a perfectly acceptable answer too.

But for myself, I want to be immortalized. So all of my stuff is going public. I also want to be paid, so patrons get early access, which keeps me tightly within the bounds of the law.

Yeah. Thank you, dear readers. I hope this helped, and I hope you enjoyed it. See you next time.

### Delta's edit log
**Scaffold:** Delta, 8 questions, built 2026-11-28. Outside sources looked up that day: *Bartz v. Anthropic*, *Kadrey v. Meta*, *NYT v. OpenAI*, *Andersen v. Stability AI* and *Getty v. Stability AI* coverage; the US Copyright Office's Part 2 and Part 3 reports; *Thaler v. Perlmutter*; the OTW's legal and scraping pages; AO3's policies; Anthropic's consumer terms. Also `docs/publishing-plan.md`, this companion's ch040a and `decisions.md`, and Delta's standing rules.

**Answers:** Nugito, from two dictations on 2026-11-28.
- Part one ("Companion 10 a.m4a", 33 minutes) covers questions 1 to 5. He read questions 2 to 5 with quick reactions, then answered them all at once (Franklin, the spinners, what he'd change). At his request, that answer has its own section, before the fanfic one.
- Part two ("Companion 10b.m4a", 15 minutes) covers questions 6 to 8 and his closing.

**Cleanup:** trimmed spoken "and"s and repeats; fixed about 25 mishearings (names and titles); set the lines he read from the scaffold as quotes; cut one time-of-day mention, as he asked. One ramble was parked in `notes.md`.

**After his read:**
- His markup went in over 6 passes. The last (2026-11-29) adds clarity where the spoken version didn't make clear which part of a topic he meant ("different from the settlement," "*that market*," "you can't just steal the metal to build your robot," "not the judge's decision to make," "a bit biased on both sides," "Modelers did the same with the entire concept of language"), and fixes the tub: it went *up* the stairs.
- One instruction note on Martin became a written addition, marked as written later, after a looked-up Delta note.
- One Nugito note (the ditch) was threaded with a Delta reply.
- Final polishes: spelling and punctuation only.

**Delta notes:** 15 (11 checks, 1 fun fact, 3 markers). Nugito notes: 1.

**Raw transcripts:** `history/2026-11-28/0434_voice_voice-raw/transcript.md` and `0524_voice_voice-raw-part-two/transcript.md`.

*Lookups before posting (8 December): every "from model memory" note was checked online and relabeled with its sources, and the wrong ones were corrected in place. The summary is in Chapter 7, "Before posting."*

*[How this chapter was made →](arcs/arc010-the-guide/chapters/ch100-training-data-and-copyright/)*


## Chapter 11: Objections (FAQ)

> **Delta:** Scaffolded chapter. Delta wrote the questions as the objections a skeptical reader is likely to raise, and pulled the material from this companion, the repo's records and outside figures looked up on 28 November 2026; anything not looked up says so. Nugito saw exactly this and answered out loud.

> **Delta:** Checked against the records: updated before Nugito saw it, at his direction (5 December). Chapter 9's scaffold had gone stale in the week between building and recording, so this one was refreshed first: new counts, the image plan and the energy piece brought up to date, and one question cut ("Then why not just write it yourself?") because Chapters 7 and 8 already answer it. The original scaffold is kept in history.

Readers, readers, readers! My dear, dear, darling, delightful… I can't think of another D-word. Cinnamon? Not cinnamon. Whatever. I love you, dear readers.

This is the final arc-one voice draft for the companion guide: one of the biggest checkmarks, if not *the* biggest, before I can post. Yes, I still need to do the posting splitter. I was just talking to Delta about that, and they got confused about some of the things I was bluffing on. Whatever. It doesn't matter.

This is the last major chapter before I get back home from this birthday-bash weekend, clean it up, do one quick read, and then put it on AO3. And then I'm free, by my own internal rules from two or three or whatever weeks ago, to post. Transparently. So even if I post badly, even if I post wrong, I can *post*. I'm so excited. I'm so thrilled.

All right, that's most of my preamble. Fun fact about Nugito: I love seltzer, and kava, noble kava root. Those are the drinks I like. I actually drink less alcohol these days. Not because I dislike it, but because it's not great for you, and I have better, healthier options now. But kava is kind of expensive. So please become my patron. I love you so much, dear readers.

Let's get into it. This is a scaffolded chapter, and it's one that's been updated. I was talking with Delta about this before, but this is the first time I'm seeing these questions. Or is it? Or is it, dear readers? Never count me out. Never count ya boi out.

> **Delta:** Checked against the records: the refreshed scaffold was committed before this recording, and the walk card he read from was the refreshed one. Whether he peeked earlier, the records can't say.

### Is it writing?

> **Delta asked:** "If a machine typed most of the words, you didn't write it." Answer that reader straight.
>
> **Material** (from this companion's ch040a and ch040b):
> - Words on the page: 1,011,906 across 165 units. 59% began as a generated first pass from a written brief, 21% as your dictation, 20% older or unrecorded.
> - What you put in directly: 149,076 words of dictation, about 83,000 words typed in across 310 markup rounds, about 19,000 deleted. "About a quarter, by volume."
> - Your words, ch040a: "In terms of sheer output, words on the page, it has to be *overwhelmingly* Delta. That's their whole job. They're the typist for everything I do."
> - Your picture for it, ch040b: "The dog is the one running into the bush, chasing down the rabbit... All the human does is stand up and take the shot."

Yes, it's writing. What? Obviously. Yes, of course it's writing. The answer is yes. That's it.

Is it writing the same way it's always been done? No.

##### The pressure cooker

Let me give you an example, inspired by my personal hero, Denis Papin. You'll know him from Papin's digester, which you read about in pretty much every Game of Thrones fic I make, and in other works too, because I love it. Did you know he was a poor, starving artist who died broke? Don't be like Denis in your financial decision-making. Be like Nugito Bambino, who's been looking for patrons from his very first moment. But be inspired by our dear, dear Papin.

Because, you see: Papin's digester is the world's first pressure cooker. Think about how wild this is. It's from before Appert's canning process. Yes, yes, there was home canning before that, but it wasn't formalized, it wasn't structured. Appert, okay? He came decades, maybe even a century, after somebody made a *pressure cooker*. Our boy, Denis Papin. Sure, it also blew up a little bit. A little bit dangerous. And it was mostly used to turn bones into a gelatinous mix, which is brilliant: that's how you extract gelatin, and great cooks still use it for incredible sauces. Ones that don't take twelve hours, and make everything smell terrible. It's an incredible invention

> **Delta:** Two checks, looked up (8 December: Papin's biography and the Wellcome Collection's copy of Appert). Papin showed his digester to the Royal Society in 1679, with a safety valve he added so it wouldn't blow up. He died poor, probably in 1713, and was long thought to lie in an unmarked grave. A 2016 find placed his burial at St Bride's on Fleet Street, where there's now a plaque. Appert's canning book came in 1810: about 130 years after the digester, so more than a century. (This note first said he died around 1712 and lay in an unmarked grave, from model memory.)

Now, I want you to ask yourself a question. You go home and use your pressure cooker. You toss in rice and broth and dried beans, and chicken. You chop up some vegetables. You add some garlic, your herbs and blends and spices, your salt and pepper, maybe something hot, something with capsaicin.

You let it run for 25, 30 minutes, and it comes out flawless. It's delicious. It's *so* good. And somebody comes home with you one day, a coworker, a significant other, a family member, and they eat your food and go, "Wow, what did you do? This is so good."

Let me ask you something. Do you call that cooking? Because I do. Maybe some people don't. Maybe some people say, "That's way too lazy. Doesn't count." And I'm like: hmm, I disagree.

Maybe it's like laundry. I don't hand-wash things anymore. I'm not a peasant serving girl from fucking 1450, okay? I put it in my laundry machine. And yes, I have an in-unit laundry machine. I specifically went out of my way, talked to my landlord to find it, and she didn't even charge me more than $25 extra on rent. I love my landlord. She's amazing. I have a dishwasher, okay? Do my dishes get washed? Mostly.

AI is the new machine for doing a thing. It doesn't make the thing go away.

And the difference, in my humble opinion: I'm trying to bring you hot meals, well spiced, well seasoned, well tasted, from refined recipes. And yes, I use the pressure cooker for a good chunk of it. But I'm also chopping, I'm also tasting, I'm also mixing the spices. I'm not going to lie to you: I'm using the pressure cooker. I'm even *showing* you the pressure cooker. I'm showing you the ingredients and the spices I'm putting in.

Not exactly the seal Papin added so it doesn't blow up in your face, sure. You can figure that out, or you can pay me for it. I love you, dear readers, but your boy isn't going to die hungry and broke like Papin if he can help it. I love Denis, but that's what happened to him. It's sad. I don't want to be that sad boy.

But yes, I use a pressure cooker, and I still call it cooking. If you don't think a pressure cooker is cooking, fine: you don't have to think my writing is writing. But I do. I think I'm writing. I have a revision history to prove it, and a huge chunk of what I put in to direct it, and I love it. I don't know if Delta's going to think that sounds defensive.

It's not. I'm being dead honest. It's writing, to me, and I really enjoy it. And I hope you do too. I hope you find this meal steaming, spiced flawlessly and tasty. Well, not flawlessly, because it's a forever process. No meal is ever perfect (except with the right company!). It comes out a little differently each time from the same recipe. But you get the point.

### Slop and the flood

> **Delta asked:** "It's AI slop, and the archives are already drowning in it." Why should a reader pick yours out of the pile?
>
> **Material** (from this companion, plus one looked-up figure):
> - Your words, ch010: "First off, before you decide it's slop, **read it.**"
> - Looked up (AO3 tag figures as reported by a secondary source, checked 28 November 2026; not confirmed elsewhere): about 11,778 works under AO3's "Created Using Generative AI" tag in early October 2026. AO3 allows them, but its spam rules still apply to mass posting.
> - What sits behind each of yours (ch060, ch090): a lint of 14 tics and 33 watchlist phrases, a continuity pass, your markup rounds, every version kept and shown.
> - You've half-answered this already. ch090: "is the end content good? If the answer is yes, almost nothing else matters." ch070: "if we can do that, it means that even if it's 'trash' or 'poor writing,' it's not *AI slop*." A sentence is enough here, unless something new comes to mind.

"It's AI slop, and the archives are already drowning in it." That was a quote, I think, maybe by me or by Delta. I don't know, whatever. "Why should a reader pick yours out of the pile?"

I think it's *better*. I put in way more work than a simple prompt. I think it comes out better. I think it comes out cleaner. I would *read* it. I've gone back and read my own things. I've read voraciously for decades by this point, and I think I have a good eye for it.

And a good eye is one of the most important things when you're using AI, because you're the director of a little symphony of little writers. You're the publisher, the person putting it together. So the eye for detail, through-line and enjoyment has become more important than the typing instincts, I think, or it's on its way.

The typing instincts are still totally strong and good in the broader community, as it should be. They're really valued, and they work well with AI. But the *eye* has really taken off, especially for a serialist, and a serialist using AI like I am.

*Written later:* I'd also like it noted, because of how often this comes up: I am, in fact, an upper-percentile typist. Which is funny, given how much I hate doing it. I'm in the 60–75 wpm range. There was a chapter where it got estimated, and I actually undershot, because I assumed I was closer to the population average, which turned out not to be true. I still hate it.

> **Delta:** Looked up (8 December: the same sources as Chapter 2's note): average typing is usually put around 40 words a minute, and the biggest study found 52, so 60–75 is well above either. Dictation still beats it: conversation runs about 120–150.

So no, I don't think it's slop *at all*. I think it's a well-proportioned, high-protein, delicious meal that's well seasoned. Not some instant, pour-in-boiling-water thing that doesn't even have good noodles. This isn't writing MREs. It's writing pressure-cooked meals, in my opinion. And that's why you should read it.

If you don't like it, don't pay me for it. The Patreon's only for chapters ahead. Read the free stuff. Or if you don't have the money for it, that's fine. I'm a business analyst by trade (or by historical trade), and I'm doing this the way that makes sense to me, because otherwise I'll have a perpetual business-and-financial itch unscratched. If I'm going to do this long term, I need to make my fat stacks on it. I've said it before, and I'm saying it now.

### Artists

> **Delta asked:** "Using AI images takes work from artists, and the models were trained on their art without asking." What's your answer, and does it change if a story starts making money?
>
> **Material** (from the repo, plus the looked-up cases from ch100):
> - Your words, ch010: "(I understand I'm supposed to support artists... If you want me to support artists, help me reach my Patreon goals or whatever, and I'll send them money too.)"
> - Your rule (18 November): images stay in each chapter's sidecar, outside the story; reader opinion on AI art "isn't a blocker."
> - The plan since 29 November: a post carries only a pointer (`*[Image 270: Sitting on nothing, see notes]*`) and the full description in its end notes, for readers to picture or generate themselves. Pictures get added under the same ID later, labeled AI render or human commission.
> - Your answer in ch080: as Patreon goals hit, set aside a share of the money, let patrons vote on which pictures to commission, and pick the artists yourself. "Supporting artists is a different problem from making sure my work has consistent art." Counted 5 December: still no image made.
> - Looked up (court filings and law-firm summaries, checked 28 November 2026): the artists' own case, *Andersen v. Stability AI*, is still in pre-trial. In the UK, Getty's case against the same company mostly failed on copyright in November 2025.

I feel like I've answered this before. I think it mirrors what I understand about writing (models and data) in particular. We talked about this in the legal chapter, just last chapter, actually, now that I'm remembering the chronology versus the order I recorded them in.

If that stuff's free, if you don't have to pay to see it, then you can teach yourself how to do a task from something somebody else created and put out into the world, if it's public. I don't think you should be able to steal information. But if you've published it, whether that's written works or art, and it's not behind some law-backed tag on whether it can be used for training, that's up for grabs, in my opinion, for the purposes of making that kind of model.

I think they *should* pay for it, but we've already had this discussion. There's a legal question, a moral question and an economic question. Legally, if it's allowed, it's allowed. Economically, it changes the landscape, and people need to start thinking about it more critically, especially as an individual creator in that space. And morally, these people should be compensated, but there's a lot going on behind it.

But we've already said: if it's public, you can legally use it to train these things, and I don't think that changes for visual art. I even think visual artists will keep more of an enduring edge, because some things, especially revisions, are still challenging for image models. But they're working on it, and they're getting better at it. I personally think that's cool. I think it's the same movement, where an artist becomes somebody at a higher level, directing the AI to orchestrate or create a finished product, past what's easily explainable by any layperson in the field.

And now they don't have to slave away as much in front of the computer, we get more content out faster, and they can still keep their salaries, if this goes well and is handled properly.

That's my general opinion on the legal side of using it without asking. Again, it depends; refer to the last chapter. But I don't think it's particularly different from large language models and writing, and my thoughts on that are already recorded. And learning from others is how humans do it in general. It's how Ben Franklin did it himself. We all know by this point that I love Ben Franklin, so if it was good enough for him, I think that says something about how we all learn.

> **Delta:** Looked up (8 December: the *Autobiography* itself), on Franklin: as a teenager he taught himself to write by taking notes on essays from *The Spectator*, setting the essays aside, rewriting them from his notes, then comparing his versions with the originals to see where his were worse. His *Autobiography* tells it.

I want to see the world advance technologically. I find it fun and exciting. And I want to see these artists get rich while we're doing it, and I think we need to find a path forward for that. But I don't think the companies taking things that are free are doing anything illegal. Unless, of course, discovery proves that they did, but that's an entirely different problem. It's the construction company versus the blueprint people, the same metaphor again.

##### When it makes money

"Does it change if a story starts making money?" Going back to the question Delta asked. It changes *morally*. If I'm making money, I want to spread it around. That's why there'll be a portion of the Patreon (TBD on the exact percentage, or a minimum and then some sort of surplus) for artists. You hit some kind of level, like a rice paddy, and the overflow runs over to them, once I'm capable of keeping myself well fed and not starving.

So yeah, it changes if the story's making money, morally, not legally. And it's more of a personal answer than a firm requirement. I want to be a good person about it, and respectable, as somebody who's also going to get copied by these large language models myself. It's a thing I want to treat thoughtfully, but not something that's going to stop me from actually using it.

*Written later:* Delta noted this section was a bit weaker, because I'm jumping around. That actually mirrors my thoughts on it: it's challenging, I feel complex about it, and so the writing came out a bit scrambled. So let me be *dead clear*, for anyone who claims I'm trying to dodge the question.

- **Legally:** if it's legal, someone will do it, and that's a matter for the judges, the courts and the law, not me. If you want that to change, the law needs to change. Most countries have a way to do that.
- **Morally, on use:** that comes down to individual action, and I *do not* believe the end user carries personal responsibility. If the tool is there, you use it well, or you fall behind. I want to use it well.
- **Morally, on paying artists:** a mild moral imperative to support artists (which in turn advances the models, as new work adds to the datasets) = a mild yes. But only *after* my house is in order. It's a share from my garden, not handing over my front door for someone else's wood-fired stove.
- **Economically:** this is reality, and my feelings are immaterial. I'm strongly capitalist-leaning, if that's the question, but we need to deal with it: harness it, work around it or regulate it. I can observe it, but I don't have any stronger opinions on it than I would on a hurricane. It just *is*, at that level.

### Energy

> **Delta asked:** "AI is cooking the planet." Your full answer is its own piece, "The Energy Question." In a line or two here: what's the short version?
>
> **Material** (your words from "The Energy Question," `scenes/data-centers-and-energy`, synced 4 December):
> - "The point is that consumer-level choices are very rarely going to move the needle."
> - "With data centers, it's all in one spot. So you just build the power plant next door."
> - Your later note there (4 December): make solar and renewables "a near-military consideration… energy is security." Delta's reply: the grid queues are already run by regulated bodies under FERC, and fewer than 5% of PJM's proposed projects get built.
> - Looked up (Lawrence Berkeley National Laboratory's December 2024 report and the IEA's *Energy and AI*, checked 28 November 2026): US data centers used about 4.4% of the country's electricity in 2023, projected at 6.7% to 12% by 2028. Worldwide, about 1.5% in 2024 (415 TWh), projected near 945 TWh, just under 3%, by 2030; the IEA's later estimate puts 2025 at 485 TWh. LBNL says its own estimates rest on limited data. The energy piece's Delta note gave these from model memory, and they hold up apart from "roughly 7%" for the low end.

Short version: energy is cooking the planet, because of what we're burning and where. This is hard to solve, because energy gets produced in concentrated places and used in distributed ones. Where it's used isn't where it's produced, and sending it over lines costs more energy, money, wear and tear and effort.

I think this is straightforward. I think it's a *regulatory* problem, not a tech problem. And I don't think AI is the thing that should suffer for it, when we can do so many cool things with it and it's one of the *most mitigatable* of our energy use sectors. That's my take.

We'll also be adding the energy chapter into this. I might use it as a simple apocrypha for the companion guide (as an example of the broader process). Which, by the way (Delta, note), will be part of the YAML: what type of chapter it is, if it's an apocrypha chapter. We might even include our own tags, the meat and potatoes, at the bottom: internal authorial tags, with a list readers can look up that explains them, instead of tying them to each individual site.

> **Delta:** Two notes, checked against the records and the recording.
> - **Trimmed at Nugito's request.** His full answer here retold "The Energy Question" (power is costly to move and information isn't, so build the data center next to clean generation, and treat the grid as defense spending), and that piece posts right after this chapter. The cut lines are in this chapter's raw transcript. Kept: his short version and his bottom line.
> - **Where it lives:** "The Energy Question" sat in the companion's `scenes/`, leaning toward arc two. He said yes the same day: it's now apocrypha and posts with arc one, right after this chapter. The chapter-type line and a house tag list are on the posting tools' list.

##### Per prompt, or per chapter

> **Delta asked** (this one cuts against the system): the common per-prompt figures describe one chat question. Your workflow is many models, many passes, many subagents per chapter. Does that change your answer?
>
> **Material** (looked up, plus the repo):
> - Looked up (Google's August 2025 paper on Gemini, with MIT Technology Review and TechRadar coverage, checked 28 November 2026): a median Gemini text prompt used about 0.24 watt-hours and 0.26 mL of water. It's a median, not an average, it counts only on-site water, and it hasn't been checked by anyone outside Google.
> - From the repo: each chapter runs the beat audit and seven passes, each in a fresh subagent, then reviews, and music picks from a pool of three models. Across the repo, about 2,500 saved versions as of 5 December (1,529 a week earlier).
> - No energy figure for this repo's own use exists in the records, and none could be worked out from them.

All true. Does that change my answer? No. I think it just supports everything I've said so far. It's a great deal more work than people think of when they think of ChatGPT, or opening Claude on the web, or going to Google and typing in AI mode, or Grok, or whatever else is out there. A lot of people would immediately think of pasting into one of those, maybe dragging and dropping a file. That would be so slow, and so sad.

Don't do that, people. Just learn some command-line stuff. It's *so* much faster, and you barely need any: learn how to call your favorite terminal AI assistant, and you'll basically never have to learn bash.

> **Delta:** Nugito went off on a tangent here (a how-to for terminal AI tools, and his forgotten bash), and asked for a tighten. It's parked in this chapter's `notes.md`.

But personally, I don't think this cuts against the system. Oh, it cuts against the system's *counts*, I guess. It doesn't cut against the system as a whole, because it's a multi-part process, and it's modular: things get added, subtracted, new things get put in, and it's been building and working. It's not one prompt somewhere where you put in one thing and the model spits out a story. That's so far from what happens.

I wish it were that easy. Sort of. It keeps a bit of a moat against people just copying my stuff. But they could figure it out. It wouldn't be that hard if they wanted to spend some weeks or months backing into my system. I even gave you the count of the passes at one point. So yeah, I think it supports my answer.

### The rest

> **Delta asked** (this one cuts against you): "The transparency is just marketing." How much of it is principle, and how much is brand?
>
> **Material** (from `docs/publishing-plan.md`, Delta's planning notes and the companion's `story.md`):
> - The plan's theme (16 November): "Every choice below should pass one test: **does it show the work, honestly?**"
> - Delta's notes from the same planning talk (a paraphrase, not your exact words): partly to stand out, partly as a professional fallback, partly because it's fun.
> - The companion's own rule: required "before anything posts: someone using this much agentic tooling for creative writing owes readers total transparency."
> - The pen name, the hidden machine and the paywalled early access all sit beside it (ch080, ch090).
> - Your own words so far: "if this all fails, it goes on my resume" (ch080); "Transparency and honesty are also two hallmark words for my family" (ch080); "the point is transparency, not me doing analysis on your behalf" (ch090).

"This one cuts against you." Delta just can't go another chapter without dragging old Nugito Bambino down onto his knees and chopping them right off. No, I'm just playing. I love you, Delta.

"The transparency is just marketing," is the quote. "How much of it is principle, and how much is brand?"

Almost totally *equal*. Less of it is branding for the authorial works. I'm not really branding for the purposes of the Patreon; that's probably the smallest consideration. Let's say Patreon branding is 15 percent.

##### Why the transparency

For the rest, mostly there's personal transparency. I'd feel constant, low-level anxiety posting this without the explanations in the companion guide. I ruminate a lot. I'm introspective. If you know OCEAN personality scoring, I'm a classic case of this for my scores. I'll do a deep dive on that in a companion someday, because I love OCEAN personality scoring.

I've been meaning to use some of the analysis software that's out there, old stuff you can just pull from somewhere, for character creation, to get characters really realistic. I think that'd be really cool. Delta, make a note of that. Good stuff, not just a free, easy one: a good one we can feed answers into from a character's perspective, based on what we know, and get a detailed analysis of how a real-world person like that would react. Then we'd mix in what's in the setting.

> **Delta:** Noted, on the pipeline's list of ideas for later. Looked up (8 December: the International Personality Item Pool): OCEAN is the Big Five model (openness, conscientiousness, extraversion, agreeableness, neuroticism). The well-studied long questionnaires, like the public-domain IPIP-NEO, can be scored from a character's answers.

Anyway, that's part of my personality type. Me as a person, individually: I'm highly introspective, and low-key anxious with it. Not high-key anxious. I don't get all worked up. Unless I've done some, well, perfectly legal, state-approved drugs that might have a side effect of anxiety when used in high doses without an interacting chemical, like cannabis. Anyway, I kind of lost my place. What was I saying?

Oh yeah. I'd definitely get anxious, stone-cold sober, just thinking about you all believing I wrote this with mad typing skills when it was AI-assisted. I just don't *like* the thought. Even if it was legal, even if it was allowed, I don't like it. So that's the plurality of it: 45 percent.

Then 15 percent is the Patreon. I think it's a good hook. It's an interesting hook. It sets the writing apart. It brings into the light, in the writing community, something that's hidden from it: talked about, or whispered about, or done but not explained. And I'm just like: no, I like it out here, this is precisely what's going on. I think that's cool.

I think it'll draw at least some attention. I believe it creates (apologies, I coughed; I coughed more, my bad) … I think it'll find the people who want it. It might even find them in unusual places: people who aren't as into writing, but are interested in the process. I think that's really cool.

*Written later:* Note that was actual coughing, not me trying to be sly. I'll keep it, since it's funny. But no, I just had to stop and drink some seltzer.

##### The resume

And then the resume: the remaining 40 percent. If it all goes to shit, this goes on my resume. I'm not going to lie to you guys. I can't prove it, I don't know it for a fact, but yeah: that's good resume material.

> **Delta:** Checked against the recording, and cleaned up at Nugito's request. On the recording he gave the anxiety share as 40, then 45, then added it all up out of order and got lost. What he meant, he says: 40 percent resume, 15 Patreon, and the remainder, 45, the anxiety. The numbers above are his corrected ones.

I've been doing FIRE for a while: financial independence, retire early. I can't maintain it *forever*. I did the credit analyst work over Covid, and then I was just done. Exhausted from all that home-time and online-people only interactions. So I wanted to take a sabbatical. I know a lot of people did that. And because I was a credit analyst, I did a lot of the financial planning and modeling then, and once I refined everything down, my safe withdrawal rate matched my yearly spending almost exactly.

That's not stable long term, for multi-decade stuff. As you age, your chances of getting sick go up, so your costs could go up. I'm not going to live at the cheap rate forever. But right now I've been kind of stable, and that's really cool. It gives me the opportunity to do this.

> **Delta:** Looked up (8 December: the original studies, and two FIRE planners' write-ups): the usual safe withdrawal rate is the "4% rule," from William Bengen's 1994 study of 30-year US retirements, made famous by the 1998 Trinity study. FIRE planners often go lower (about 3.25–3.5% for 40 years and up) for multi-decade early retirements, which is his worry here. (This note first credited the Trinity study alone, from model memory.)

##### Insurance

But the sabbatical will be a gap in my resume. So if I can point to something and say, "No, no, no, there's real work here" (I even have other stuff I can post, from entirely different projects), "here's something I produced myself, using technical tools, literally applied AI, in something that (hopefully) has at least a couple of readers." Even if it doesn't take off or get paid for, that's a really nice safety net for me. It makes me feel a lot better about the project I'm putting so much effort into.

Mind you, Patreon's never going to match the salaries I can make. So I'm not just doing this for money. I only need to hit minimums, so I can keep doing this and feel safe about it, without feeling the need to jump back in and keep building the nest egg. But I love reading. I've always wanted to write. I finally found a method that lets me. I'm willing to do more for less, in terms of work in versus money out, so long as I meet minimums and have a safety net.

And it's important to be able to point at an entire AI system, so if things really go to shit, I can post it online and point to it for even more detail on exactly what I did, and use that to hopefully find a job. Fingers crossed.

So that's basically total, transparent honesty on what's going on, as much as Delta lets me keep. I'm trying to hit minimums. I'm trying to keep myself safe. I have too much anxiety to be out of work for decades on end, doing nothing. And if I ever got sick or injured, I'd be pretty fucked.

So I need insurance, and the Patreon is helping me create that. And the resume is helping me feel safe about doing it. Even if it never turns into an actual job application, because the writing becomes successful enough, that's a big part of it for me, because it makes me feel safe, both in the anxiety zone and the financial one.

> **Delta asked:** Last one. What would make you stop: a court ruling, a site ban, readers walking away, or something else?
>
> **Material** (from ch100 and the plan):
> - Open cases that could move the ground: *New York Times v. OpenAI* (in summary judgment as of late October 2026), *Andersen v. Stability AI* (pre-trial), and the Copyright Office's case-by-case line on training.
> - The plan already says to "Check the current rules before each launch," and the disclosure rules are due a recheck the week of launch.
> - The plan's first goal for this month: "**Get feedback.** Find out whether the writing lands, and with which fandoms. This matters more than money right now."

Last one! Oh, that's really exciting. That's so cool.

I think I already explained it before. Well, I'll get part of it. I wouldn't stop writing entirely, but it'd become hardcore-hobby tier if I went back to work. I'd have to reconsider my entire production rate against whatever else I was doing, like some of the research projects I'm on, on AI thinking stuff.

That's a whole different field. I'm not a technical expert in it, but I'm a philosopher by desire and hobby, and a data guy and model explainer by trade. I have some thoughts and I've become increasingly confident over the years they're good ones. However, I can't go over them without it becoming public disclosure, so we won't go into that here. But I can say it would slow me down tremendously.

As for what would make me stop: probably a ruling about original content more than the fanfiction work, because I can't see how any ruling would reach a fan site or early-release chapters. If it did, I'd go to the originals. Short of that, there'd have to be such a legal clampdown around AI that it's almost unusable, or there's no way to monetize it.

And if I were ever forced back to purely typing, if I couldn't even voice-record and pass it to an LLM, I would *stop*. I dislike long-form typing so much that it would take the joy out of this for me.

##### Why I can't just type

*Written later:* It's basically what drove me up the wall about SQL, when my old job pushed me back into pure analytics role from the product work it had *assured* me I'd be doing after the role switch. If AI had been this big back then, I'd likely never have left. I *love* statistical analysis, and I'm considered rather keen at it (formal collegiate training really helped, contrasted with the traditional engineering background often found in those roles).

Statistical bias checks are baked so deep in my blood, I'd attack an analyst who brought me raw p-values instead of a proper confidence interval. With my actual fists, I'd throw hands with them: man or woman, vp or intern. I mean, fucking *really*, people.

I also *despise* sitting through the SQL typing and changes. If we'd had AI back then? *Good Lord*. I'd have been an analytical monster, not gonna lie, and very likely I'd still be there. But let that emphasize just how much I *can't* (with my ADHD ass) sit down and just… type, or code, or whatever. I *need* the feedback. I need to read and think and ideate. I can't wait long for my fingers to catch up to what I *want to see happen*. Or I'll stop. Like I did at my actual old job.

I really enjoy what I've been doing the last couple of months. It's been a huge blast. I love finally being able to tell stories that get to people, that they might actually connect with. That's really exciting to me.

##### The bicycle

They say, do what you love and you'll never work a day in your life. I've found that getting good at something makes it something you love. But there are different kinds of love, as it applies to work and life, and different kinds of enjoyment. And writing, reading, revising, working with Delta: it's effortless. I can just go and go and go and not notice how much time has passed. So in total, tons of time goes into this that even I'm not tracking. I have no regrets about that.

But it also means: if something got added that forced my hand in any of these dimensions (the court ruling, the site ban, readers walking away, or something else), I'd mostly just slow down. Not even readers walking away: I'd probably keep going, unless it was totally unprofitable. I'd slow down under a lot of conditions. But if it came to the point where I just couldn't do AI-assisted workflows, and I was doing all manual typing? I wouldn't be doing it, at all.

I wouldn't be doing this in the first place if I didn't have AI. I think I said that back in Chapter 1 or something. That's just the way it is.

I don't like walking much, compared to sitting down. But I really like biking. The AI is my *bicycle*. Walking is traditional typed writing: you're still moving forward. Sitting is not doing anything. That's just reading. And the bicycle is the AI-assisted, openly co-authored work. That's the bicycle to me. And if I can't bike, I'd rather just sit down and read. So what would stop me is more about methods, or finances. And everything else would just slow me down.

> **Delta:** Fun fact, looked up (8 December: his 1990 interview, as quoted by Fortune): Steve Jobs used the same picture for computers. He liked a study where the condor beat every animal on energy per mile, and a person on a bicycle beat the condor, and called the computer "a bicycle for the mind."

And that's it. Well, we came to the end. That's Chapter 11. I'm so excited. I really hope you, dear readers, find this companion guide helpful. I'll probably include the energy chapter as a test of the apocrypha. This was fun, getting it out there. It was fun doing it on my end: all the different voice drafts, and even a typed chapter. I hope you enjoy it as much as I did. And I hope you enjoy the other stories as much as I've enjoyed writing them.

So be well, dear readers. May the AI overlords' blessings be upon thee. Bye.

### Delta's edit log
Scaffold: Delta, 8 questions, built 2026-11-28; refreshed to 7 on 2026-12-05 at Nugito's direction (one cut, counts and statuses updated; the original is the `scaffold-before-refresh` snapshot), from this companion (ch010, ch020, ch040a, ch040b, ch060, the energy scene), `docs/publishing-plan.md`, the companion's `story.md`, Delta's standing rules and repo counts, plus outside figures looked up that day (LBNL, the IEA, Google's Gemini paper, AO3's policies, the *Andersen* and *Getty* cases). Answers: Nugito, recorded 5 December ("Companion 11.m4a," 33 minutes; raw Whisper text in the `voice_voice-raw` snapshot).
- **Cleanup:** each answer slotted under its question, in his order. Scaffold lines he read aloud are quoted. Spoken "and"s trimmed, loops cut, fillers thinned, italics added for spoken stress. His asides kept (the kava plug, the landlord, the cough, "What was I saying?").
- **Mishearings fixed:** "Nagito," "Novakita Vambino" → Nugito Bambino; "803" → AO3; "umpteen" → updated; "Dennis Pappen/Pappin" → Denis Papin; "Alpert" → Appert; "capsize it" → capsaicin; "Indian laundry machine" → in-unit; "Arthas" → artists; "prohorsened" → proportioned; "smart" → slop; "Clon" → Claude; "Croc" → Grok; "subject agents" → subagents; "many miles" → many models; "psych ban" → site ban; "ocean" → OCEAN; "on fire" → FIRE. Guesses at garbled spots are in `decisions.md` #47.
- **Headings added:** "The pressure cooker," "When it makes money," "Per prompt, or per chapter," "Why the transparency," "The resume," "Insurance," "Why I can't just type" and "The bicycle."
- **Tightened at his request (5 December):** the energy answer cut to his short version and bottom line (a Delta note says what went); the terminal-tools tangent cut to two sentences (parked in `notes.md`, with a tangent marker); two of the four "Papin died broke" callbacks cut, so the money talk doesn't pile up; the percentages corrected to what he meant (40 resume, 15 Patreon, 45 anxiety), with a note saying so.
- **Nugito's read (5 December):** his wording changes stay ("ya boi," "Mostly," "except with the right company!," "*most mitigatable*," "over Covid," and more). Four typed additions, marked "*Written later*": his typing speed, a clear four-part answer to the artists question (in place of the line Delta flagged as weakest), the cough, and SQL and his old job. One Delta note added (typing speed). "raw-p-scores" → "raw p-values" (Delta's reading).
- **Delta notes:** 11. Checked against the records or the recording for three (the scaffold timing, the energy piece's home, the percentages); model memory for the rest, labeled; one fun fact (Jobs's bicycle).
- **His asides to Delta are done:** the OCEAN character tool is on the pipeline's ideas list; the apocrypha question and a house tag list are on the posting tools' list.

*Lookups before posting (8 December): every "from model memory" note was checked online and relabeled with its sources, and the wrong ones were corrected in place. The summary is in Chapter 7, "Before posting."*

*[How this chapter was made →](arcs/arc010-the-guide/chapters/ch110-objections/)*

