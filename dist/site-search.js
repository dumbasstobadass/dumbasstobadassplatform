(() => {
  "use strict";

  const form = document.getElementById("site-search");
  const input = document.getElementById("site-query");
  const panel = document.getElementById("search-results");
  const status = document.getElementById("search-status");
  const list = document.getElementById("search-matches");
  const stopWords = new Set("a an about and are as at be can do for from how i in is it me of on or should the to was what when where who why with you".split(" "));
  let indexRequest;
  let activeSearch = 0;

  function normalize(value) {
    return value.normalize("NFD").replace(/\p{M}/gu, "").toLowerCase()
      .replace(/['’]/g, "").replace(/[^\p{L}\p{N}]+/gu, " ").trim();
  }

  function terms(value) {
    const words = normalize(value).split(" ").filter(Boolean);
    const significant = words.filter(word => !stopWords.has(word));
    return [...new Set(significant.length ? significant : words)].slice(0, 20);
  }

  function oneEdit(a, b) {
    if (Math.abs(a.length - b.length) > 1) return false;
    if (a.length > b.length) [a, b] = [b, a];
    let index = 0;
    while (index < a.length && a[index] === b[index]) index++;
    if (a.length !== b.length) return a.slice(index) === b.slice(index + 1);
    if (a.slice(index + 1) === b.slice(index + 1)) return true;
    return a[index] === b[index + 1] && b[index] === a[index + 1] &&
      a.slice(index + 2) === b.slice(index + 2);
  }

  function termScore(query, word) {
    if (query === word) return 1;
    if (Math.min(query.length, word.length) >= 3 &&
        Math.abs(query.length - word.length) <= 4 &&
        (word.startsWith(query) || query.startsWith(word))) return 0.78;
    if (Math.min(query.length, word.length) >= 4 && oneEdit(query, word)) return 0.56;
    return 0;
  }

  function prepare(entry) {
    const title = normalize(entry.title);
    const blocks = entry.blocks.map(text => ({text, words: termsForIndex(text)}));
    return {
      ...entry,
      titleText: title,
      titleWords: termsForIndex(title),
      blocks,
      bodyWords: [...new Set(blocks.flatMap(block => block.words))]
    };
  }

  function termsForIndex(text) {
    return [...new Set(normalize(text).split(" ").filter(Boolean))];
  }

  function rank(entry, query, phrase) {
    let score = 0;
    let matched = 0;
    let close = 0;
    for (const word of query) {
      const title = entry.titleWords.reduce((best, candidate) => Math.max(best, termScore(word, candidate)), 0);
      const body = entry.bodyWords.reduce((best, candidate) => Math.max(best, termScore(word, candidate)), 0);
      if (title || body) matched++;
      if (Math.max(title, body) >= 0.78) close++;
      score += Math.max(title * 5, body * 2);
    }
    if (!matched || (query.length >= 2 && matched < Math.ceil(query.length * 0.6))) return 0;
    if (matched < query.length && close === 0) return 0;
    return score / query.length + (matched === query.length ? 3 : 0) +
      (entry.titleText.includes(phrase) ? 9 : 0) +
      (query.length > 1 && entry.blocks.some(block => normalize(block.text).includes(phrase)) ? 5 : 0);
  }

  function snippet(entry, query) {
    let best = entry.blocks[0]?.text || "";
    let bestScore = 0;
    for (const block of entry.blocks) {
      const score = query.reduce((sum, word) => sum + block.words.reduce(
        (maximum, candidate) => Math.max(maximum, termScore(word, candidate)), 0), 0);
      if (score > bestScore) {
        bestScore = score;
        best = block.text;
      }
    }
    if (best.length <= 220) return best;
    const lower = best.toLowerCase();
    const hit = query.map(word => lower.indexOf(word)).filter(offset => offset >= 0)
      .reduce((earliest, offset) => Math.min(earliest, offset), best.length);
    const start = hit > 170 && hit < best.length ? best.lastIndexOf(" ", hit - 60) + 1 : 0;
    const end = best.length <= start + 215 ? best.length : best.lastIndexOf(" ", start + 215);
    return (start ? "…" : "") + best.slice(start, end > start ? end : start + 215) +
      (end < best.length ? "…" : "");
  }

  function videoEntries() {
    const cards = document.querySelectorAll("#talk-results .card, #socials .latest-upload");
    return Array.from(cards, card => {
      const title = card.querySelector(".talk-title");
      const link = title.closest("a") || card.querySelector("a[data-youtube-id]");
      const noteKey = card.querySelector("[data-transcript]")?.dataset.transcript;
      const relatedNotes = noteKey && typeof notes !== "undefined" ? notes[noteKey] : null;
      return {
        title: title.textContent.trim(),
        url: link.getAttribute("href"),
        kind: card.classList.contains("latest-upload") ? "Video" : "Talk",
        blocks: [
          ...Array.from(card.querySelectorAll(".tag, p, .speaker-tools"), node => node.textContent.trim()),
          ...(relatedNotes ? [relatedNotes.title, ...relatedNotes.text.split("\n\n")] : [])
        ]
      };
    });
  }

  function readIndex() {
    if (!indexRequest) {
      indexRequest = fetch("./search-index.json")
        .then(response => {
          if (!response.ok) throw new Error("Search index unavailable");
          return response.json();
        })
        .then(entries => entries.flatMap(entry => [
          entry,
          ...(entry.links || []).map(link => ({
            ...link,
            kind: "Source link",
            parent: {title: entry.title, url: entry.url},
            blocks: []
          }))
        ]).concat(videoEntries()).map(prepare))
        .catch(error => {
          indexRequest = undefined;
          throw error;
        });
    }
    return indexRequest;
  }

  function linkTo(title, url) {
    const link = document.createElement("a");
    link.href = url;
    link.textContent = title;
    return link;
  }

  function resultItem(entry, query) {
    const item = document.createElement("li");
    const type = document.createElement("span");
    type.className = "search-result-type";
    type.textContent = entry.kind;
    const heading = document.createElement("h3");
    heading.append(linkTo(entry.title, entry.url));
    item.append(type, heading);
    const detail = document.createElement("p");
    if (entry.parent) {
      detail.append("In ", linkTo(entry.parent.title, entry.parent.url));
    } else {
      detail.textContent = snippet(entry, query);
    }
    if (detail.textContent) item.append(detail);
    return item;
  }

  function clear() {
    activeSearch++;
    panel.hidden = true;
    list.replaceChildren();
    status.textContent = "";
  }

  form.addEventListener("submit", async event => {
    event.preventDefault();
    const raw = input.value.trim();
    const phrase = normalize(raw);
    const query = terms(raw);
    if (!query.length) {
      clear();
      return;
    }

    const run = ++activeSearch;
    panel.hidden = false;
    list.replaceChildren();
    status.textContent = "Searching…";
    status.focus();
    try {
      const entries = await readIndex();
      if (run !== activeSearch) return;
      const matches = entries.map(entry => ({entry, score: rank(entry, query, phrase)}))
        .filter(result => result.score > 0)
        .sort((a, b) => b.score - a.score);
      list.replaceChildren(...matches.map(({entry}) => resultItem(entry, query)));
      status.textContent = matches.length
        ? `${matches.length} ${matches.length === 1 ? "result" : "results"} for “${raw}”.`
        : `No results for “${raw}”. Try a topic, name, or a few keywords.`;
    } catch {
      if (run === activeSearch) status.textContent = "Search is temporarily unavailable. Try again in a moment.";
    }
  });
  input.addEventListener("input", () => {
    if (!input.value.trim()) clear();
  });
  document.getElementById("search-clear").addEventListener("click", () => {
    form.reset();
    clear();
    input.focus();
  });
})();
