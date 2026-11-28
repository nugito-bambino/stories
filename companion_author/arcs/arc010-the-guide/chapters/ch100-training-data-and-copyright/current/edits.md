# Chapter 10: Training Data and Copyright

> **Delta:** Scaffolded chapter. Delta wrote the questions. The court cases, the Copyright Office reports and the fan-site facts were looked up on 28 November 2026 (court and trade reporting, law-firm summaries and the agencies' own pages); anything not looked up says so. None of this is legal advice, and several of these cases are still moving. Nugito saw exactly this and answered out loud.

## What Delta learned from

> **Delta asked** (this one cuts against you): the model you write with was trained partly on books its maker downloaded from pirate libraries, and its maker paid one and a half billion dollars to settle over it. How do you sit with that?
>
> **Material**, looked up (Bloomberg Law and AP reporting on *Bartz v. Anthropic*, checked 28 November 2026):
> - June 2025: Judge Alsup ruled that training on copyrighted books was fair use, but sent the downloading of millions of pirated books from two "shadow" libraries toward a jury.
> - September 2025: a $1.5 billion settlement, preliminarily approved. About $3,000 for each of 482,460 books taken from Library Genesis and Pirate Library Mirror, and the files destroyed.
> - July 2026: final approval, from Judge Martínez-Olguín after Alsup retired. Reported as the largest copyright class settlement in US history.
> - From the repo: the company in that case makes the model this repo runs on. The model is named on the tagline; inside this guide it's Delta.

<!-- answer -->

> **Delta asked:** Two judges in the same court, two days apart, came out differently on the same question: does training on books hurt the people who wrote them? Which judge do you agree with?
>
> **Material**, looked up (*Kadrey v. Meta* summaries from Goodwin, the Authors Alliance and Publishers Weekly, checked 28 November 2026):
> - 25 June 2025: Judge Chhabria ruled for Meta, but only on the record in front of him: "This ruling does not stand for the proposition that Meta's use of copyrighted materials to train its language models is lawful."
> - His opening for the authors was "market dilution": a flood of machine-written books competing with the human ones they learned from. The authors hadn't brought evidence for it. He said that argument would often win.
> - Alsup, two days earlier, rejected the dilution idea in the Anthropic case.
> - The US Copyright Office, Part 3 of its AI report (pre-publication, 9 May 2025): training on a large and diverse dataset "will often be transformative," but market harm weighs heavily, especially when the outputs compete with the works the model trained on. It proposed no new exception; each use is judged case by case.

<!-- answer -->

> **Delta asked** (this one cuts against you): by Chhabria's argument, every AI-assisted chapter you post is part of the flood. Are you diluting the market for human fanfic writers, and does it matter that fanfic isn't sold?
>
> **Material** (from the repo, plus one looked-up figure):
> - Your plan (16 November): 3 posts a week, about 9,000 public words a week, arcs of 25–50k, rotating fandoms. The repo already holds about a million words of current text (ch040a).
> - Looked up (AO3 tag pages as summarized by secondary sources, checked 28 November 2026; not confirmed elsewhere): about 11,778 works under AO3's "Created Using Generative AI" tag in early October 2026.
> - The counterweight, also yours: everything is labeled, and the house tag goes on top of each site's AI tag, never instead of it.

<!-- answer -->

## Where the law is still open

> **Delta asked:** None of the biggest cases is finished. Do you wait for the courts, or go now, and what would a ruling against training actually change for you?
>
> **Material**, looked up (Bloomberg Law, Axios, Law360 and law-firm summaries, checked 28 November 2026):
> - *New York Times v. OpenAI and Microsoft*: filed 27 December 2023. As of the latest reports found (late October 2026), in summary judgment, with no ruling and no trial date found.
> - *Andersen v. Stability AI* (artists against image models): still in pre-trial. The last scheduling order moved the deadline for summary judgment motions to 11 November 2026.
> - *Getty Images v. Stability AI* in the UK: decided 4 November 2025. Getty dropped its main training claim before trial, lost its secondary copyright claim, and won a narrow trademark point over Getty's marks showing up in outputs. Permission to appeal parts of it was granted in December 2025.

<!-- answer -->

## Who owns what you post

> **Delta asked:** By the Copyright Office's line, which parts of your chapters are yours on paper, and does that change how you split the credit?
>
> **Material**, looked up (US Copyright Office, Part 2 of its AI report, and *Thaler v. Perlmutter* summaries, checked 28 November 2026):
> - Part 2 (29 January 2025): prompts alone don't make you the author, even a long chain of them; the report compares re-prompting to "re-rolling the dice." What can count: your own text that stays perceptible, your creative changes to the output, and creative selection and arrangement. Using AI to assist doesn't bar copyright on the human parts.
> - *Thaler v. Perlmutter* (D.C. Circuit, 18 March 2025): a work with no human author can't be registered. The court left open how much human input an AI-assisted work needs.
> - From the repo (ch040a): 59% of current words started as a generated first pass, 21% as your dictation. Across 310 markup rounds, about 83,000 words typed in by you and about 19,000 deleted.
> - Your call on credit, from the plan: works are openly co-authored, you and Delta.

<!-- answer -->

## Fanfiction's own ground

> **Delta asked:** Fanfic itself rests on a fair-use argument no court has squarely tested. AI training rests on one courts are testing right now. Is it fair to lean on the first and worry about the second?
>
> **Material** (looked up, plus your own words):
> - Looked up (the Organization for Transformative Works' legal pages and Wikipedia's "Legal issues with fan fiction," checked 28 November 2026): the OTW, which runs AO3, holds that fanworks are transformative and prime examples of fair use, with noncommercial work on the strongest footing. No court case has squarely decided fanfiction and fair use, so that's a stated position, not settled law.
> - Your answer on posting (#3, 22 November): "my understanding is in fanfic you need to eventually post it for free or your leaning on the law."
> - Delta's note on #15, from model memory (not looked up): the usual fan norm is that paid access is *early* access to work that later goes free; charging for the fic itself is the gray part.
> - The plan: "The model is early access only: everything goes free eventually."

<!-- answer -->

> **Delta asked:** Fan writers' own work has been scraped for training. You're about to post AI co-written work into the same archive. What do you say to an AO3 writer who locked their works after the scrape?
>
> **Material**, looked up (the OTW's "AI and Data Scraping on the Archive" statement and Fanlore's account of the 2025 scrape, checked 28 November 2026):
> - December 2022: AO3 added code asking Common Crawl to stop crawling it. In 2023 the OTW said users should be able to opt out of training sets, and that collection already done can't be undone.
> - April 2025: a dataset of about 12.6 million public AO3 works went up on Hugging Face. The OTW filed a takedown and the dataset was disabled; the uploader re-posted it elsewhere. Many writers locked their works.
> - Your rule for canon research: character notes come from published analysis, "we're not like, running a model over his shit," and never from feeding the books in.

<!-- answer -->

## Your writing as training data

> **Delta asked:** Your drafts, your markup and soon the public mirror could all end up training the next model. Do you opt out, and does putting the mirror up mean you've already accepted it?
>
> **Material** (looked up, plus the repo):
> - Looked up (Anthropic's "Updates to Consumer Terms and Privacy Policy" and TechCrunch and The Register coverage, checked 28 November 2026; announced 28 August 2025): chats and coding sessions on the Free, Pro and Max plans can be used for training unless the user opts out. Allowing it extends retention from 30 days to five years. API and enterprise use is excluded. No newer change to those terms turned up.
> - From the repo: which plan and which setting this account uses isn't in the records.
> - The mirror (#11) will be public by design, history and all, and the OTW's own statement says scraping can't be fully stopped once work is public.

<!-- answer -->

## Delta's edit log
Scaffold: Delta, 8 questions, built 2026-11-28 from outside sources looked up that day (*Bartz v. Anthropic*, *Kadrey v. Meta*, *NYT v. OpenAI*, *Andersen v. Stability AI* and *Getty v. Stability AI* coverage; the US Copyright Office's Part 2 and Part 3 reports; *Thaler v. Perlmutter*; the OTW's legal and scraping pages; AO3's policies; Anthropic's consumer terms), plus `docs/publishing-plan.md`, this companion's ch040a and `decisions.md`, and Delta's standing rules. Answers: Nugito, not yet recorded.
