# Ops OS Site and GitHub Publishing Protocol

Use this protocol for every change to the Ops OS website, including authorized weekly library releases, design changes, link fixes, and structural edits.

## Destinations

- **Live site:** `https://dumbass-to-badass.cladpaver.chatgpt.site`
- **Sites project:** `appgprj_6ae7719c20648191bae02afe1b0b67a1`
- **GitHub mirror:** `dumbasstobadass/dumbasstobadassplatform` (public)
- **Canonical working source:** the Sites source repository and its checked-out project files.

The public GitHub mirror contains the published site source, including its static files, images, fonts, hosting manifest, and this protocol. Keep unpublished editorial files in the Sites source repository. Never include credentials, tokens, local `.git` data, or other secrets in GitHub.

## Every update

1. Read the current live site, the source checkout, and this protocol. Confirm the project and GitHub destination before editing.
2. Make the requested change in the source checkout. Keep content and design consistent with the live site and the editorial standards. For research, favor peer-reviewed studies, systematic reviews, meta-analyses, and large well-designed studies; link the primary source and summarize limitations. For talks, link the exact original video or official talk page, not a search-results page.
3. Review the complete diff. Check navigation, anchors, grouped content, and every changed external link. For research batches, verify each source and keep the plain-language summary under 1,000 words where practical.
4. Commit the finished source state and push it to the Sites source repository. Mirror the published site files and assets from that commit to the default branch of `dumbasstobadass/dumbasstobadassplatform`. Preserve unrelated GitHub content.
5. Package the deployment archive from the exact pushed source commit. Save a Sites version from that commit and deploy that saved version to production, preserving the site's current audience.
6. Verify both destinations before reporting completion:
   - Sites reports a successful deployment for the expected live URL and saved version.
   - GitHub shows the expected default-branch commit and updated files. Read back at least `dist/index.html` and this protocol, and confirm any updated media URLs or article titles are present.
7. If either destination fails, keep working through supported recovery paths. Do not say the update is complete until both the live site and GitHub mirror are verified. If a credential or access step requires Mike, preserve completed work and request the specific secure handoff; never ask him to paste a password or token into chat.

## Content batches

Prepare one weekly article each for Self-Improvement and Dating & Relationships and one reel under 20 seconds for each article. Use the first and third Sundays for a Self-Improvement founder video and the second and fourth for Dating & Relationships. Mike chooses the fifth Sunday topic. Keep the founder video to 10 minutes with a bullet outline. The external Video of the Week selection is separate.

Recurring jobs prepare private drafts. Before releasing articles, confirm independent review and Mike’s explicit approval of the exact versions and release dates. Stagger the two pairs and release each article before its reel.

## Completion record

Report the live site, GitHub repository, updated content or files, source commit, Sites version/deployment result, and GitHub verification result. State plainly if either destination is incomplete and identify the exact remaining action.
