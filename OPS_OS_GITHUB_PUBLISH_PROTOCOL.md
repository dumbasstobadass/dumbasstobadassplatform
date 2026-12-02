> Historical Sites workflow. The migration did not run its publishing steps. The private mirror identifier is redacted.

# Ops OS Site and GitHub Publishing Protocol

Use this protocol for every change to the Ops OS website, including daily library entries, design changes, link fixes, and structural edits.

## Destinations

- **Live site:** `https://dumbass-to-badass.cladpaver.chatgpt.site`
- **Sites project:** `appgprj_6ae7719c20648191bae02afe1b0b67a1`
- **GitHub mirror:** `[private mirror redacted]` (private)
- **Canonical working source:** the Sites source repository and its checked-out project files.

The GitHub repository is a complete source mirror, including the static site, images, fonts, hosting manifest, and this protocol. Never include credentials, tokens, local `.git` data, or other secrets.

## Every update

1. Read the current live site, the source checkout, and this protocol. Confirm the project and GitHub destination before editing.
2. Make the requested change in the source checkout. Keep content and design consistent with the live site and the editorial standards. For research, favor peer-reviewed studies, systematic reviews, meta-analyses, and large well-designed studies; link the primary source and summarize limitations. For talks, link the exact original video or official talk page, not a search-results page.
3. Review the complete diff. Check navigation, anchors, grouped content, and every changed external link. For research batches, verify each source and keep the plain-language summary under 1,000 words where practical.
4. Commit the finished source state and push it to the Sites source repository. Mirror that same source state to the default branch of `[private mirror redacted]`. Include all tracked project files and assets. Do not publish an incomplete mirror or overwrite unrelated GitHub content.
5. Package the deployment archive from the exact pushed source commit. Save a Sites version from that commit and deploy that saved version to production, preserving the site's current audience.
6. Verify both destinations before reporting completion:
   - Sites reports a successful deployment for the expected live URL and saved version.
   - GitHub shows the expected default-branch commit and updated files. Read back at least `dist/index.html` and this protocol, and confirm any updated media URLs or article titles are present.
7. If either destination fails, keep working through supported recovery paths. Do not say the update is complete until both the live site and GitHub mirror are verified. If a credential or access step requires Mike, preserve completed work and request the specific secure handoff; never ask him to paste a password or token into chat.

## Content batches

For the recurring library build, add one distinct entry to each of the five Library for Real Life categories and one Talk Library entry. Avoid duplicates, favor a broad range of voices, include a previously unfeatured impactful voice at least once each week, and omit any section that cannot be sourced responsibly. A partial batch is not a completed batch.

## Completion record

Report the live site, GitHub repository, updated content or files, source commit, Sites version/deployment result, and GitHub verification result. State plainly if either destination is incomplete and identify the exact remaining action.
