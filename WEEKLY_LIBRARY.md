# Sunday Library update

The Sunday automation publishes to `main` in `dumbasstobadass/dumbasstobadassplatform`. This is the development source. Deploying the public ChatGPT Site requires separate authorization. The original Sites mirror protocol is historical.

## Research and write

1. Start from the latest remote `main`. Read `AGENTS.md`, the README, the homepage, and relevant existing guides. Look for a practical question the library hasn't already answered. Pick one for each of the four sections: Motivation & discipline, Career & Financial Prosperity, Dating & Relationships, and Hard seasons & healing.
2. Open and verify three to five sources per guide. Include a peer-reviewed meta-analysis, systematic review, or large relevant study. Use original research and credible practical sources, including a reputable publication when it adds something. Check the population, what was measured, and what the analysis can actually establish. Check for corrections or retractions when relying on a study. Treat video advice as a companion to the evidence and label it accordingly. Paraphrase and link to the originals. Choose a different topic if the evidence won't support the guide.
3. Follow the existing guide markup. Give the three-minute path a recognizable scene, a useful answer, and one action. The ten-minute path builds on it with a messier example, limits, and an exercise. Put the source links and descriptions at the bottom. Follow the writing guide for humor and get permission before using Mike's personal stories. Add a relevant original talk when there's a good fit. Keep the first run's new Talk Library entry separate from Mike's own YouTube feed. Later Sunday runs may include a relevant talk inside a guide without adding another homepage video.

## Verify and publish

1. Use the Sunday date in Pacific time as the batch key. Check remote history for `Weekly library batch YYYY-MM-DD` before starting and before publishing. Skip a duplicate run. Put the four new pages and homepage changes in one commit with that subject. Choose unique slugs.
2. Put each new card first in its section. Keep at most three cards in the featured grid, with earlier entries under **More guides** in their existing order. Add that disclosure when a section first exceeds three guides. Preserve existing guide URLs, on-site search, video embeds, and the separate YouTube feed. For new Talk Library videos, insert the newest card first in `#featured-talks`, keep only three cards there, and move the displaced card to the beginning of `#archived-talks` under More videos. Preserve search across both grids.
3. Review the diff, validate guide and source anchors, and test the homepage, guide navigation, and overflow using a local preview when available. For a new video, verify the original upload and test the existing player. If evidence or essential validation is missing, resolve it before pushing. If a batch still fails, leave the remote alone and report the blocker.
4. Push one fast-forward commit to the development repository and verify it on the remote. If another commit arrived, integrate it, recheck for a duplicate run, and repeat validation before retrying. If you lack authenticated write access, report that clearly and provide the completed material when available.

In the run report, include the commit or blocker, four short newsletter blurbs, and a social hook for each guide. Mike sends the newsletter and publishes his social posts.
