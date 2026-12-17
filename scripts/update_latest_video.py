"""Refresh the three most recent public YouTube uploads."""

from datetime import datetime
from html import escape
from pathlib import Path
import os
import re
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET


CHANNEL_URL = "https://www.youtube.com/@DumbasstoBadass"
CHANNEL_ID = r"UC[A-Za-z0-9_-]{22}"
VIDEO_ID = r"[A-Za-z0-9_-]{11}"
NAMESPACES = {"atom": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}

START = "<!-- Latest YouTube upload: start -->"
END = "<!-- Latest YouTube upload: end -->"


def fetch(url):
    request = Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept-Language": "en-US"})
    retry_delays = (2, 5)
    for attempt in range(len(retry_delays) + 1):
        try:
            with urlopen(request, timeout=25) as response:
                return response.read()
        except HTTPError as exc:
            if exc.code not in {429, 500, 502, 503, 504} or attempt == len(retry_delays):
                raise
            reason = f"HTTP {exc.code}"
        except (URLError, TimeoutError) as exc:
            if attempt == len(retry_delays):
                raise
            reason = type(exc).__name__
        delay = retry_delays[attempt]
        print(f"YouTube request failed ({reason}); retrying in {delay}s.", flush=True)
        time.sleep(delay)


def channel_id():
    configured = os.environ.get("YOUTUBE_CHANNEL_ID", "").strip()
    if configured:
        if not re.fullmatch(CHANNEL_ID, configured):
            raise ValueError("YOUTUBE_CHANNEL_ID is not a valid YouTube channel ID")
        return configured

    page = fetch(CHANNEL_URL + "/videos").decode("utf-8")
    patterns = [
        rf'"channelMetadataRenderer":\s*\{{[^}}]*?"externalId":\s*"({CHANNEL_ID})"',
        rf'<meta\s+itemprop="channelId"\s+content="({CHANNEL_ID})"',
        rf'/feeds/videos\.xml\?channel_id=({CHANNEL_ID})',
    ]
    for pattern in patterns:
        match = re.search(pattern, page)
        if match:
            return match[1]
    raise ValueError("Could not resolve the channel handle. Set YOUTUBE_CHANNEL_ID to the channel’s public ID.")


def latest_videos(identifier):
    feed = ET.fromstring(fetch(f"https://www.youtube.com/feeds/videos.xml?channel_id={identifier}"))
    feed_id = feed.findtext("yt:channelId", namespaces=NAMESPACES)
    atom_id = feed.findtext("atom:id", namespaces=NAMESPACES)
    # YouTube may omit the UC prefix in the feed-level channel ID.
    if feed_id:
        valid_channel = feed_id in {identifier, identifier[2:]}
    else:
        valid_channel = atom_id in {f"yt:channel:{identifier}", f"yt:channel:{identifier[2:]}"}
    if not valid_channel:
        raise ValueError(f"Unexpected YouTube feed identity: channel={feed_id!r}, atom={atom_id!r}")
    print(f"YouTube channel {identifier}: {len(feed.findall('atom:entry', NAMESPACES))} public feed entries")
    videos = []
    for entry in feed.findall("atom:entry", NAMESPACES):
        video_id = entry.findtext("yt:videoId", namespaces=NAMESPACES) or ""
        title = (entry.findtext("atom:title", namespaces=NAMESPACES) or "").strip()
        published = entry.findtext("atom:published", namespaces=NAMESPACES)
        if not re.fullmatch(VIDEO_ID, video_id) or not title or not published:
            raise ValueError("The YouTube feed contained incomplete video metadata")
        videos.append((datetime.fromisoformat(published.replace("Z", "+00:00")), video_id, title))
    return sorted(videos, reverse=True)[:3]


def card(video):
    published, video_id, title = video
    return f"""<article class="card latest-upload">
  <a href="https://www.youtube.com/watch?v={video_id}" class="latest-upload-link" data-youtube-id="{video_id}">
    <span class="speaker-media"><img src="https://img.youtube.com/vi/{video_id}/hqdefault.jpg" alt="" loading="lazy"><span class="media-play">Play video</span></span>
    <span class="tag">Dumbass to Badass</span>
    <h3 class="talk-title">{escape(title)}</h3>
  </a>
  <p><time datetime="{published.date().isoformat()}">{published:%B %d, %Y}</time></p>
</article>
"""


def main():
    page = Path(__file__).resolve().parents[1] / "dist" / "index.html"
    original = page.read_text(encoding="utf-8")
    if original.count(START) != 1 or original.count(END) != 1:
        raise ValueError("The featured video markers are missing or duplicated")
    before, _, rest = original.partition(START)
    existing, separator, after = rest.partition(END)
    if not separator:
        raise ValueError("The featured video markers are out of order")
    if not existing.strip():
        print("The homepage has no active YouTube upload cards.")
        return
    rendered = "".join(card(video) for video in latest_videos(channel_id()))
    updated = before + START + "\n" + rendered + END + after
    if updated != original:
        page.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()
