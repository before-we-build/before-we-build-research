const { test } = require("node:test");
const assert = require("node:assert/strict");
const { readFileSync } = require("node:fs");
const { runInNewContext } = require("node:vm");

const script = readFileSync(require.resolve("../scripts/wiki_reader.js"), "utf8");
const local = { lang: "uk-UA", localService: true, voiceURI: "installed" };

function element(tag, ...children) {
  const node = Object.assign(new EventTarget(), {
    tagName: tag.toUpperCase(), nodeType: 1, selectedIndex: 0, children,
    childNodes: children.map(item => typeof item === "string" ? { nodeType: 3, nodeValue: item } : item),
    append(...items) { children.push(...items); },
    insertBefore(item, before) { children.splice(children.indexOf(before), 0, item); },
    setAttribute(key, value) { node[key] = value; },
    matches(css) { return css.split(", ").includes(tag); },
    fire(type) { node.dispatchEvent(new Event(type)); }
  });
  return node;
}

function reader(voices = [local], lang = "uk", paragraphs = []) {
  const spoken = [];
  const speech = Object.assign(new EventTarget(), {
    getVoices: () => voices,
    speak: item => spoken.push(item),
    pause() { this.paused = true; },
    resume() { this.paused = false; },
    cancel() { this.cancelled = true; }
  });
  const window = Object.assign(new EventTarget(), {
    speechSynthesis: voices && speech,
    SpeechSynthesisUtterance: class { constructor(text) { this.text = text; } }
  });
  const panel = element("details");
  panel.open = true;
  const answer = element("details", element("p", "Answer"));
  const scene = element("details", element("summary", "Fictional story"), element("p", "Dialogue"), answer);
  const article = element("div",
    element("p", "English · Русский · Українська"),
    element("h2", "Start", element(".anchor-link", "#")), ...paragraphs,
    scene, element("h2", "End"), element("p", "Conclusion")
  );
  article.querySelector = selector => selector === ".reading-scene" && scene;
  const document = {
    documentElement: { lang }, createElement: element,
    querySelector: selector => ({ ".wiki-audio": panel, ".article-body": article, ".article-header h1": element("h1", "Title") })[selector]
  };
  runInNewContext(script, { document, window });
  const [label, play, stop] = panel.children[0].children;
  const select = label?.children[0];
  function read(index) {
    select.selectedIndex = index;
    select.fire("change");
    play.fire("click");
    const result = [];
    const start = spoken.length - 1;
    for (let i = start; i < spoken.length && result.length < 100; i++) {
      result.push(spoken[i].text);
      spoken[i].onend();
    }
    return result;
  }
  return { window, panel, speech, select, play, stop, scene, answer, article, spoken, read,
    status: panel.children.at(-1) };
}

test("no API still shows a localized, accessible fallback", () => {
  const { panel, status, play } = reader(null, "ru");
  assert.equal(panel.hidden, false);
  assert.equal(status["aria-live"], "polite");
  assert.match(status.textContent, /экранный диктор/);
  assert.equal(play, undefined);
});

test("wait for a local voice matching the page, never auto-start, stop on voice loss", () => {
  const voices = [{ lang: "uk-UA", localService: false }, { lang: "ru-RU", localService: true }];
  const { speech, play, status, spoken } = reader(voices);
  assert.equal(play.disabled, true);
  assert.match(status.textContent, /української/);
  voices.push(local);
  speech.dispatchEvent(new Event("voiceschanged"));
  assert.equal(play.disabled, false);
  assert.equal(spoken.length, 0);
  play.fire("click");
  assert.equal(spoken[0].voice, local);
  assert.equal(spoken[0].lang, "uk-UA");
  voices.pop();
  speech.dispatchEvent(new Event("voiceschanged"));
  assert.equal(speech.cancelled, true);
  assert.equal(play.disabled, true);
});

test("article retains inline terms, skips code blocks, navigation, URLs and closed answers, and labels table values", () => {
  const table = element("table");
  table.rows = [{ cells: [element("th", "Food"), element("th", "Count")] },
    { cells: [element("td", "Bread"), element("td", "Two")] }];
  const { read } = reader([local], "uk", [
    element("nav", "Skip"), element("pre", "Skip"),
    element("p", "See ", element("a", "notes"), " https://example.com/", element("code", "SLI")),
    element("ol", element("li", "First"), element("li", "Second")), table
  ]);
  assert.deepEqual(read(0), ["Title", "Start", "See notes SLI", "First", "Second", "Food, Bread. Count, Two", "End", "Conclusion"]);
});

test("a scene opens only its outer disclosure, and sections end at the next H2", () => {
  const { select, scene, answer, read } = reader([{ ...local, lang: "EN_us" }], "en");
  assert.deepEqual(select.children.map(item => item.textContent),
    ["Whole article", "Fictional conversation", "Start", "End"]);
  assert.deepEqual(read(2), ["Start"]);
  assert.deepEqual(read(1), ["Fictional story", "Dialogue"]);
  assert.equal(scene.open, true);
  answer.open = true;
  assert.deepEqual(read(1), ["Fictional story", "Dialogue", "Answer"]);
  assert.deepEqual(read(3), ["End", "Conclusion"]);
});

test("pause and resume, then ignore obsolete callbacks after stop and a restart", () => {
  const { play, stop, speech, spoken, status } = reader();
  play.fire("click");
  play.fire("click");
  assert.equal(speech.paused, true);
  play.fire("click");
  assert.equal(speech.paused, false);
  stop.fire("click");
  assert.equal(stop.disabled, true);
  play.fire("click");
  spoken[0].onend();
  spoken[0].onerror();
  assert.equal(spoken.length, 2);
  assert.equal(stop.disabled, false);
  spoken[1].onerror();
  assert.match(status.textContent, /Не вдалося/);
  assert.equal(stop.disabled, true);
});

test("cancel on picker change, collapsing disclosures or player, and pagehide", () => {
  for (const trigger of ["select", "article", "panel", "window"]) {
    const state = reader();
    state.play.fire("click");
    if (trigger === "window") state.window.dispatchEvent(new Event("pagehide"));
    else {
      state[trigger].open = false;
      state[trigger].fire(trigger === "select" ? "change" : "toggle");
    }
    assert.equal(state.speech.cancelled, true, trigger);
    state.spoken[0].onend();
    assert.equal(state.spoken.length, 1);
  }
});

test("split long paragraphs into bounded utterances without dropping words", () => {
  const long = "Сьогодні нам є що обговорити. ".repeat(21).trim();
  const { read } = reader([local], "uk", [element("p", long)]);
  const parts = read(2).slice(1);
  assert.ok(parts.every(part => part.length <= 180));
  assert.equal(parts.join(" "), long);
});
