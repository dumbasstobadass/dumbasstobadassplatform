# Dumbass to Badass website writing

## Mandatory brand and editorial governance

All agents working on D2B must read and follow [BRAND_CONSTITUTION.md](BRAND_CONSTITUTION.md) and [EDITORIAL_PROTOCOL.md](EDITORIAL_PROTOCOL.md) before performing relevant work. These govern all content formats, research, drafting, editing, repurposing, scheduling, and publishing. Every agent-specific protocol must inherit the foundational principle: **Take the subject seriously without taking yourself too seriously.** Preserve the existing writing guidance below. Do not change approved brand standards without owner approval.

Use this guide when drafting or editing reader-facing copy for Dumbass to Badass. The current pages in `dist/` show how the voice works on the site. The README documents the reading paths and sourcing requirements for Library guides.

## Content operations

Follow [CONTENT_STRATEGY.md](CONTENT_STRATEGY.md), [PUBLISHING_PROTOCOL.md](PUBLISHING_PROTOCOL.md), [AGENT_ROLES.md](AGENT_ROLES.md), and [CONTENT_VAULT.md](CONTENT_VAULT.md). Explicit founder approval is mandatory before publishing any new public-facing content. Keep subscriber data and unpublished drafts out of this public repository.

## Write in Mike's voice

- Start with a moment people recognize. Give it a specific object, action, place, or line of dialogue. Let the reader see the bad decision before explaining it.
- Write for the ear. Use contractions, everyday words, and the occasional aside. Build the setup in a conversational sentence, then give the turn its own short sentence. Read it out loud and cut the words that slow the turn down.
- Let the narrator own the mistake. Mike's stage writing lets us hear why an idea seemed brilliant at the time, follows it to the consequence, and admits what he was hoping to avoid. Use first person for experiences Mike supplied or approved. Use “suppose” or “say” to introduce an invented example.
- Use the timing from Mike's stand-up. Set an expectation, add a detail or two, and turn it with an understated line, a sharp image, or a ridiculous comparison. Put the funniest word or image near the end. Bring an earlier detail back if it earns a callback.
- Keep the edge aimed at the behavior, the situation, or the narrator's own overconfidence. An occasional swear can sound natural when it has a job. Give grief, family conflict, money trouble, and other hard subjects room for a straight sentence.
- Earn the practical point. After the laugh, name the assumption, choice, or constraint that actually mattered. Give the reader a next move they could try on a regular Tuesday. Skip generic pep talks, canned takeaways, and neat redemption arcs.

## Apply it on the site

- **Headlines and openings.** Name a recognizable problem or decision in words someone would say aloud. A short scene can carry an opening. Cut the warm-up.
- **Library guides.** Use the three-minute path to answer the immediate question. Use the ten-minute path for a messier example, the limits of the advice, and a practical exercise. Keep the research in plain English and say what the study measured. Make clear when the next step is a suggestion the reader can test.
- **Navigation and forms.** Use plain, literal labels. Save the jokes for copy people came to read.

## Example

> Say you order a habit tracker on Sunday. By Tuesday you've missed two workouts, but the tracker shipped. You've got progress of a sort. Tonight, put your shoes by the door. Tomorrow, walk to the end of the block. See if getting out the door is the part that needed help.

This is an invented example for the site. Use the writing references for structure and timing. Get Mike's approval before using personal stories, identifiable details, or material from a performance draft in published copy.

## Article previews and publication

Use the current main site masthead and footer on every article, including private previews. Reuse the homepage markup and the same site styles. Adjust relative link and asset paths so they resolve from each article. A topic breadcrumb may sit below the masthead.

Before sharing a preview or publishing, check each article for both the main masthead and footer. Confirm that their navigation, branding and assets match the homepage and that the links work from the article. Keep founder approval on the exact version that will go live.

## Site search

Run `python3 scripts/build_search_index.py` from the repository root whenever published site content changes. Commit the rebuilt `dist/search-index.json` with the content. The homepage reads current talk and video cards directly so automatic video refreshes are searchable without rebuilding the index.
