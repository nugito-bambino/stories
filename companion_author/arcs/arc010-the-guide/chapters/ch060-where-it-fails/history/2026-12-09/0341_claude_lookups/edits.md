# Chapter 6: Where It Fails

> **Delta:** Scaffolded chapter. Delta wrote the questions and pulled the material from the repo's own records (the lint, the style guide, the lessons log, the pipeline's test log). Nugito saw exactly this and answered out loud.

Okay, okay, dear readers. *Dear readers.*

I was reading through the scaffold, and I didn't even finish it. I'd realized the scaffolded chapters make more sense if I read them once first. That way I'm not reading every piece out loud, and I can actually answer the question.

But then I didn't do that. Because I started reading chapter six. I realized what the content was, and I was like, oh my *gosh*. I have to answer this right now. This topic is near and dear to my heart.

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

So what's chapter six? What are we talking about here? We're talking about the lint file.

#### The lint roller

For anyone who doesn't know, lint is a coding term. I could be wrong about this, and Delta can correct me, since Delta's the one who named it the lint file in the first place. I asked for an explanation once and mostly focused on the second half, which we'll get to in a second.

Lint is a list of phrases, or terms, or ways you structure things that get changed out, as a check pass. Especially when you're working with a bunch of software engineers on a big old project, you need to standardize exactly how something's written. That makes a lot of sense to me. Even if it costs any one engineer more, it costs the project way less.

The term itself comes from a lint roller. If you've ever had dogs or cats, you get the fur all over you, and your mom's like, "Lint roller's in the closet. Lint roller before you go anywhere." So you do the thing. You get that really satisfying effect where it stops sticking because it's all haired over. It's gross. Then you peel it off, you get that satisfying squeak, you rip it off, and it's a totally clean new sheet. You guys know what I'm talking about? I *love* the lint roller.

> **Delta:** Fun fact, looked up (8 December: Johnson's own account, on a Unix history mailing list in 2017). The first lint was a 1978 Bell Labs program by Stephen C. Johnson that flagged suspect C code. He named it for the lint trap on his clothes dryer, which he was emptying a lot with small kids at home. So it's the dryer, not the roller. Close, though. (This note first said the roller, from model memory.)

So the name, as I understand it, comes from that. And a lint roller for prose is so funny. It's *so* funny when you have agents going at writing.

Quick rehash on how I work with agents. I use code tools: the command line, writing right in the terminal.

And I recently added something. I used to do tags, but it got messy, and I hated hitting the shift key for brackets (I told you that in an earlier chapter). So now I write little "nn" notes, for Nugito notes, right inside chapters and scenes. I can leave a bunch at once. I'm not sure I rolled that into a new version yet, because the polish pass might just treat them as something to clean up. They almost need their own section, because polish needs to be quick for me to read through. Delta, make a note of that.

> **Delta:** Checked against the records (the repo's rules, 24 November): it's rolled out. A Nugito note in a story is an instruction for the section around it. It gets applied, then deleted, and the lint lists any that are left. In this guide they become a threaded reply instead, so they stay visible.

Where was I? Oh, lint.

#### The tells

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

#### How models work, the short version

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

#### The Nugito Bambino hypothesis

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

#### Tootsie Rolls

The LLM is the Halloween house that only does Tootsie Rolls. They don't have the king-size candy bars. Just Tootsie Rolls. "Well, chocolate works, right?" And you're like, come on, put some peanut butter in the middle and make it a peanut butter cup. And they're like, "The only thing anyone asks me for on Halloween is candy. That's what you get."

Okay. I like one or two Tootsie Rolls, it's true. But I like a little variety. I like a king-size Snickers. Maybe we can do that? "Who's paying me for the king-size Snickers? Hell no."

That's why I think this is going on. Delta does it too. But if you put bounds on it, if you give it the lint file, it'll clean it up. That's why I think it's a default set, and why you have to check for it with your lint. I find it *really* funny.

## What your markup does

> **Delta asked:** Here's one of your passes. What were you doing?
>
> **Before** (DotF ch01, 2 November): "He didn't give Smaug the actual number, which was somewhere in the low nineties. A number would only have given Smaug something to haggle with, and the number wasn't really the point. The shape was."
>
> **After, your markup:** "...which was somewhere in the low nineties. Most of them weren't true 'cities' by the System's standards, but they housed a *lot* of people. He'd estimate across the underground caverns, there were hundreds of millions of inhabitants across the races..." and later, "the number wasn't really the point. The shape of it was."

Okay! *Defiance of the Fall.* I got inspired by FailNinjaNinja, who's writing a fanfiction with Tanya as the MC in that setting. He's a great writer, and you should check him out. He does really good, pretty amazing stuff, which inspired me in a couple of places, and this is technically a fanfic of his fanfic. He's actively developing some of his side characters over the course of the story, and I think he's doing an excellent job.

(I've never read *Defiance of the Fall* itself, and all I've seen of its original MC makes me think it's not for me.) But I thought Julia, Tanya's sister in that work, was done dirty. And I had an interesting idea for her class that I thought would work. This is the exploration of it, or an excerpt.

The before: "He didn't give Smaug the actual number... The shape was." That's honestly not bad. And the after... okay, this is actually simpler. It's a really good example, because the Delta line isn't that poorly written. There's not really a lint problem here. It sort of touches the character beats, which is the point. But this is where an LLM's tendency to go short lines up with the spirit of creative writing.

#### Mentats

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

#### Disgust, not fear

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

#### Characters carry it

Which is what's happening here again. When you're writing a story, it rests on the back of the characters, the setting and the plot beats. Not on the back of the prose. And LLMs really struggle to tie those together when you give them big, complex instructions. You're stitching different things together, and they do this huge thing in one go and say, "Look, it's a single cloth." Yeah, I guess that's true.

But without it, it takes forever to type things up and forever to write. And for serialists especially, you kind of need content. It's a meat-and-bones problem. You can be a little fatty on your words, a little meaty, because you're serving a hot meal to the reader, and you want them to enjoy it. You, dear reader, should enjoy this meal.

It doesn't need to be an absolute gourmet meal every time, for somebody putting out 3,000 words a drop and tying them into arcs. You're not writing Neil Gaiman. But you're also not writing trash. That's the dream: something people really enjoy, consistently.

Delta can really help with the padding. But you don't want it tying everything to everything else, or it might trip over its own feet. You want it to walk cleanly. And you often have to clean up a lot of its stuff: "No, no, no. What is this character *thinking*?" You have to ask that question, because LLMs don't. They jump to the path of least resistance. So it's you who has to sit there and branch it out in your mind.

Is this what Julian would say? (He's the MC there.) Is this what he'd say to Sun Wukong? How would he feel about it? What kind of character is he? And I'm like, oh, I actually know this. It's Julian. I wrote him.

That's what makes the scene so fun. Julian is a very anxious guy who got tossed into a high-mortality death game by his jerk family. He's a little frustrated, but calm by nature, and since the scare Sun Wukong gave him, he's become a little *too* okay with this nonsense. So he's probably going to talk back. Yeah, I think that's right. But he's also going to realize he shouldn't have, and course-correct. And how's she going to react? She's going to *love* it. Sun Wukong is very chaotic and loves shit-stirring.

Those examples all show the same thing. It's characters and settings and plots. You can add things. You can buff them and show off your world, because you're having fun, and you want the readers to have fun too. An LLM can be really good at a lot of things. But it struggles with those distinct connections that seem obvious on a read-through, unless you spell them out. The review pass covers part of this, but it might not catch that part. That's my job: figuring out which parts are the best.

So that's the answer, or something close to it. I think it keeps coming back because it's *easy* to cut straight through. It's in the nature of the LLM. And I add to it, because it matters, so it keeps showing up in the lessons. We've gotten tighter about it, and it's gotten better over time. But it's hard to perfect without breaking something in another direction.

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

"These are the failures the records say keep happening." Ooh, this is good. This is really interesting. Let me think about it before I even read the list.

I think it's the stuff I already said: deep character connections, and how they get onto the page. You ask an LLM a little too much each time, and some of those decisions stack and carry through. So: character and setting lore, and expanding those to be properly good.

One example from just today. I want my magic systems to be tight. There's a rule book behind all of them. It crosses basically all my settings, even though I haven't finished the first full unified magic theory document. But in Star Wars, I know exactly how I want things to work. I know the lore well enough to say, "This is what I'd try if I were reincarnated into it." I'm almost positive it would work. Nothing in the setting rules it out, and some of it seems to support it.

That's fun, especially on SpaceBattles, where I'll probably be posting. It's a community whose interests line up a lot with mine when it comes to stories.

> **Delta:** Nugito went off on a ramble about how much he values readers on every site. Not pertinent.

Anyway. That community really likes strict magic rules. Versus battles happen over there, that kind of thing. Not that I'm into versus battles, but I understand the general format. So I like my background to hold up. It doesn't come up often, but when there's a good opportunity to slip it in without writing a textbook, I want it in the story. And that's not going to get added by itself. Why would it?

#### The list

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

#### The machete

That reminds me of a geometry solver, DeepMind's or whatever. As I remember it, they set up the rules as a logic structure, which isn't even machine learning, though I'm sure they used some. They did genius work. They broke geometry down into a set of rules, and the system worked out which ones to apply and which chains take you straight to the conclusion.

But there are things in geometry (I forget the term) where you have to pull in something new from your three-dimensional thinking space. You add it to the problem, and *then* the logic can trail through the whole thing. 3Blue1Brown was talking about it. The genius math guy. Love that dude. They used a general LLM to recommend things to try, and it did really well.

By the way, 3Blue1Brown is surprisingly ripped. Have you seen him? Dang, nerd works out. Go him. I bet he measures his protein. Just like I will one day, once I get my meal planning done.

> **Delta:** Looked up (8 December: DeepMind's announcement and the *Nature* paper): that's AlphaGeometry (DeepMind, January 2024). A symbolic engine did the deduction, and a language model suggested the extra points and lines to add, the "auxiliary constructions" he couldn't name. It solved 25 of 30 Olympiad geometry problems in its test. And 3Blue1Brown did cover it, in a guest video by Aleph 0, "The AI that solved IMO Geometry Problems."
>
> > **Nugito notes:** Delta can't confirm he's ripped, either. You can take that as a Nugito Bambino guarantee (for around 2025; I can't speak for before or after the interview I saw him in).
> >
> > **Delta:** Still not looked up, and Delta has no view on Grant Sanderson's arms. The guarantee stands as Nugito's.

This is almost that. You're the LLM for the LLM. Sometimes you need to point out where it's been driving in a straight line, and hand it the machete, so it doesn't have to fight through the bush. (Man, using agents really makes me use similes and metaphors at a whole different level.)

#### Content limits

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

## Where the lint is wrong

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

#### The wires

Specificity is something Delta often fails to do properly: tying things together. Sometimes Delta doesn't bother to connect the wires, the earlier segments and the character's background, to the thing you're seeing.

Oh, here's a really good visual. Have you ever seen behind one of those big LED screen installations? From the front, all you see is the pretty screen. On the back, it's hundreds of wires, all plugged in. That's what's going on here.

Delta picks the absolute minimum, most straightforward thing allowed within the rules I set. That's helpful, because now I have a baseline that usually has the major wires in the right places. But I want it to do a little more. So the rules come in and clean that up, telling it which wires not to cross and which ones it can.

Then I come in and try to plug a wire in. Most of the time I do it correctly. Sometimes I completely misfire. And when that happens, one of the biggest causes is that something in the broader zettels, the background work, needs fixing. The back end of the wires, where everything's connected. I think that's the big thing.

The test log: "short-paragraph lint is miscalibrated for comedy." The Fate lessons: deliberate repetition as wordplay "is voice, not a tic." Yeah. Yeah, this is the thing. Remember what I said at the start of this super long chapter (or chapters, however Delta tells me we're handling it; you'll get all the content somehow)? These moves come from real writing. Writers write like this. They just do it *better*. They don't slap it in to be lazy.

As a rhetorical tool, it gives you a little kick. (I made a little clicking noise with my tongue and finger again.) It tightens your focus. Writers use it, and use it appropriately. That's what they should be doing. With Delta, and LLMs in general, it isn't deliberate. So it needs to be justified. It's not that you can't have any of these rhetorical tools. But each one needs to be justified by the narrative, the character or the situation.

#### Em-dashes

"Em-dashes: you like them; the guide bans them in Delta's writing only." Yeah, em-dashes are hilarious. They're super freaking funny. I do like them. I used them before LLMs did, but poorly, because I didn't know where the em-dash key was. I saw them in writing a lot and liked them, so I often just used regular dashes, which was embarrassingly incorrect.

Why remove them from Delta entirely? Even if I like them sometimes? One, in a lot of places they're inappropriate and overused. And two, they're an absolute dead giveaway for LLMs. I can look at a thing, see where the em-dashes are, and go, yeah, Delta wrote that.

And you know I want to bluff. I told you, I like poker. I want you to be unsure, at any given time, who wrote a line. Was it me directly, and Delta maybe polished it, or didn't even touch it? Or did Delta write it first and I polished it? The point is, we want to keep you guessing. So you'll see em-dashes more when a thought breaks in narration, which is the traditional use. And in dialogue, where they add details, stand in for parentheses, or mark a thought breaking, which happens more in dialogue anyway.

#### Before the tears could fall

"The other direction: an ATLA review flags one of *your* lines, 'before the tears could fall,' as stock. Still unanswered." Delta's really salty about this one. You can see it. Delta's got that *spice*. Which makes sense, because LLMs are built on the back of people's words, so of course they mimic people. You can feel a little echo of the writers of the past in there. It's like, "Yeah, answer that one, *Nugito*." (I'm using the tone of voice of a salty individual, which you can't hear on your side.)

But again, it's all the same thing: justify it for me. And don't just justify it to justify it. That's a big problem, because if I ask you to justify it, you *will*, and you'll make sure it's too justified. Too Delta for this Delta. But if it *is* justified, properly, it's fine. "Before the tears could fall" is even useful, because people know these as written tropes. You want to use one when the trope is appropriate. It can help bring a reader to the time and the place and the scene.

Maybe that's the answer here. It's more than a lint file. We need a zettel of writing tropes. Delta, make a note of this. I actually really like this idea. You'd anchor each one with the trope and its page. If it's on TV Tropes, maybe that's a shortcut. Or Wikipedia. Maybe nobody has them, and we need to build our own. But a zettel file for those things, where each use needs a justification. Narrative justification, character justification. Not made-up justification for the sake of justifying, which is why I don't really let you do it.

> **Delta:** Logged, per Nugito, in this guide's `decisions.md` for the next pipeline version, with the per-beat count above: a tropes zettel, each entry with its page (TV Tropes, or a definition of its own) and a line on when it earns its place.

#### The Dornish lady

"One synced scene (the Dornish lady, 'synced as-is, no polish') still has 'something moved behind his eyes' and five 'Not X. Not Y.' hits today." Well, that's interesting. We synced that without any polish, I think because we were changing folder names and everything had to get synced. I was getting nervous, honestly. I *really* like the Dornish lady, so I'll have to double-check that one.

Although I did write that one with AI, for that lyrical... wait. The Dornish lady? Which one is it? I'm thinking of the Dornish prince, the Maekar apocrypha. "Something moved behind his eyes"? Oh, you mean Elia Martell, in Dragonwood? And "Not X, not Y." But that's repetition, isn't it? I'll have to double-check. I remember liking that chapter, though.

> **Delta:** Checked against the records: the scaffold got this one wrong, twice. The scene is `dorne-talk` in the Dragonwood apocrypha: Baelor's barefoot walk, in Pate's POV, with no Dornish lady in it. And today's lint finds one "Not X. Not Y." there, and "something moved behind his eyes" in no synced chapter or scene at all. It *was* synced as-is on 22 November, during the folder alignment, so it's still waiting on a polish.

Sometimes there are misses. I'm not perfect, Delta. You don't have to relentlessly toss me under the bus just because you have weaknesses yourself. We both have weaknesses. We're working on them. So think about that, why don't you? Love you too, Delta babe.

Anyway, thank you, dear readers. I hope this was helpful. I had fun. This was a fun one. And once again, I did not fold the laundry or clean my countertops. The meal planning keeps getting moved.

## Delta's edit log
Scaffold: Delta, 8 questions, built 2026-11-22 from `lint-voice.py`, `style-guide.md`, `llm-phrase-watchlist.md`, `lessons/`, `pipeline/test-log.md` and `pipeline/README.md` (quotes spot-checked against the files). Answers: Nugito, from dictation (2026-11-28, "Companion 6.m4a", 50 minutes): slotted under the questions in the scaffold's order (he answered the Force-paragraph question before the *Defiance of the Fall* one), trimmed spoken "and"s and repeats, fixed about 25 mishearings (names, "Gigguk," "Sun Wukong," "method of loci," "Vitiate"), moved 3 asides to Delta out, cut one aside about a knock at the door. One ramble parked in `notes.md`. Delta notes: 13 (1 fun fact, 1 ramble marker). The scaffold's Dornish-scene material was wrong, and a note says so. Where he reads the scaffold aloud, those lines are set as quotes (his request, 2026-11-28), wording unchanged. Nugito's passes: 3 (2026-11-28, and two on 2026-11-29). The third: Julia as Tanya's sister in FailNinjaNinja's story, Vaylin and the possessed Valkorion, "cut straight through" (answers `decisions.md` #34), "If it's trash, cut it," and an instruction note asking for the guardrails summary, which is the Delta note after the content-limits stretch, marked as added at his request. Delta added two subheadings ("Disgust, not fear," "Content limits") and split two long paragraphs. His wording changes stay as written, polished for spelling and punctuation only. From his notes: 5 Nugito notes threaded with Delta replies (two of them looked up; one corrects a Delta note, on Valkorion). Two notes corrected or added to his own text: the *Defiance of the Fall* inspiration is FailNinjaNinja's Tanya fanfic, not the original's author, and the Job paragraph on Being X. His two typed additions are marked "Written later." One note to himself (the Fate section "got chopped") moved to `decisions.md` #33. Raw transcript: `history/2026-11-28/0256_voice_voice-raw/transcript.md`.

- **Nugito's read-through (December 2026):** his wording changes stay ("rehash," "'bank'" in quotes, "traditions and feel honored to have been so," "adamantly opposed to 'false idols,'" "a hot meal," "loves shit-stirring"). One typed addition, marked "*Written later*" (inventor names), with a Delta note pointing to Chapter 7.

*Lookups before posting (8 December): every "from model memory" note was checked online and relabeled with its sources, and the wrong ones were corrected in place. The summary is in Chapter 7, "Before posting."*
