# Nugito Bambino: stories, written openly with AI

Fiction by Nugito Bambino, co-written with AI, with the whole process in the open. Every chapter here comes with its full history: the plan, each draft, every round of my markup, and what changed between them.

Stories go up free for everyone, and patrons read ahead on Patreon (where to read: below). A chapter shows up here, history and all, once it's public. The companion guide is free here from day one.

## What's here

| | What it is | Start here |
|---|---|---|
| **The Mountain Comes Looking** | *Avatar: The Last Airbender* fanfiction. Toph ran away with the Avatar; her father came after her himself. | [`ff_atla_au_lao_mountain/`](ff_atla_au_lao_mountain/) |
| **Nugito Bambino's Authorial Companion Guide** | How I write fiction with an AI co-author, in my own words. | [`companion_author/`](companion_author/) |

## Where to read

- **SpaceBattles:** https://forums.spacebattles.com/threads/the-mountain-comes-looking-avatar-the-last-airbender.1353501/ (The Mountain Comes Looking)
- **Patreon**, to read ahead: https://www.patreon.com/cw/nugito_bambino
- **AO3:** each arc, once it's fully posted

**Just want to read?** Open a story's folder: its front page links a one-page copy of each finished arc. Everything below is for seeing how it was made.

## How to read a chapter's history

Each chapter is a folder, `.../chapters/ch010-<name>/`:

- **`current/draft.md`**: the finished text, as posted.
- **`unit.yaml`**: the chapter plan: what happens, whose point of view, what each character wants.
- **`decisions.md`**: questions Delta (the AI) asked me while writing, with my answers.
- **`current/sidecar.md`**: the extras: music picks with the reasons, and full image descriptions.
- **`history/`**: every saved version, one folder per day. Each snapshot is named `HHMM_<who>_<what>`:
  - *who*: `nugito` (my markup or answers), `claude` (a drafting or revision pass), `voice` (a raw transcript of me talking it through).
  - *what*: what that version is, e.g. `heavy-markup-polish`, `sync` (the version that became the clean draft).
  - Times are UTC. `history/INDEX.md` lists every snapshot in order, so start there.

The git history shows the same work over time: each commit carries its original date.

## The Process block (v1)

Every post ends with a short block. What each line means:

- `block`: the format version, so older posts still make sense if the fields change.
- `post`: the post number and title.
- `from`: the chapter it comes from, and which part.
- `pov`: whose point of view.
- `when`: where it sits in the show's timeline.
- `made`: who did what (how many rounds of my markup; what the AI drafted).
- `history`: a link to that chapter's folder here.

## On AI

Tagged everywhere as **AI Co-Written (Open Process)**, plus each site's own AI tag. I plan the stories and the beats and mark up every chapter by hand; Delta, my AI system (mostly Anthropic's Claude for now), drafts and revises with me, and I decide what stays. The companion guide covers the how, the why and the hard questions. The writing pipeline itself isn't here: that part's a trade secret, transparently.
