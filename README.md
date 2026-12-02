# Dumbass to Badass

Recovered from the original ChatGPT Sites Git repository. The public site matches saved Sites version 26, source commit `4680259c892c510335228c3ac3d30ad5feb5a233`. Version 19 was preserved in the original repository at `47916c87e68a9071488618639b26fbc5ed68e291`.

## Local development

This is a buildless static site. The editable markup, CSS, JavaScript and site content are in `dist/index.html`. The local hero image is in `dist/images/`. Serve `dist/` with Python 3 from the repository root.

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Open http://127.0.0.1:8000/. Check section navigation, topic disclosures and reading-guide dialogs and downloads. The site loads Google Fonts stylesheets and speaker images from their original external URLs. Talk and reference links also point to their original external sources.

For in-page YouTube playback on Windows, run `py scripts/preview_site.py`.
The launcher opens the site over loopback HTTP on an available port. Keep the
terminal open while you use the site. YouTube requires a browser referrer for
embedded playback, which browsers generally omit when opening `index.html`
directly from disk.

## Recovery notes

- `.openai/hosting.json` records the original Sites project and document root. This import does not deploy to it.
- The original tree contains two unreferenced Copperplate Gothic font binaries with all-rights-reserved notices. They were recovered locally and are excluded from this public repository pending confirmation of redistribution rights.
- `OPS_OS_GITHUB_PUBLISH_PROTOCOL.md` preserves the later source-only workflow document with its private mirror identifier redacted. Its publishing instructions describe the historical workflow.

## Library guide standard

Guide pages live in `dist/guides/` and share `guide.css`. Give each guide a three-minute read and a ten-minute path that adds examples, limits, and a practical exercise. The reading paths build on one another and times are approximate.

Use three to five relevant sources. Include at least one peer-reviewed meta-analysis, systematic review, or large study. Add reputable reporting or expert guidance where it contributes a distinct perspective. Identify what each source supports, distinguish research findings from practical suggestions, and link to the originals at the bottom.

On the homepage, list guide cards newest first in each topic. Put up to three in the visible grid and place the rest under **More guides**. The initial guides share a publication batch and retain their existing order.

## Contact links

The homepage and Contact Us page use Gmail compose links for email and content suggestions.

## Recent YouTube uploads

The **Refresh latest YouTube video** workflow checks the public uploads feed
every 30 minutes and updates the three most recent video cards in **Watch Dumbass to Badass**.
Run it manually from GitHub Actions to refresh sooner. If YouTube stops
resolving the channel handle, set the repository Actions variable
`YOUTUBE_CHANNEL_ID` to the public channel ID. A failed fetch leaves the
existing cards in place. The workflow updates GitHub only. Any separately
hosted copy needs its normal deployment to pick up a new card.
