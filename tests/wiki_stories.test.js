const { test } = require("node:test");
const assert = require("node:assert/strict");
const { readFileSync } = require("node:fs");
const vm = require("node:vm");

const filename = require.resolve("../scripts/wiki_stories/stories.js");
const { outcome } = require(filename);

test("stories.js parses as a classic browser script without the CommonJS wrapper", () => {
  new vm.Script(readFileSync(filename, "utf8"), { filename });
});

test("each till delay gives the arrival time and its relation to the 22:10 departure", () => {
  const arrivals = ["22:07", "22:08", "22:09", "22:10", "22:11", "22:12",
                    "22:13", "22:14", "22:15", "22:16", "22:17"];
  for (const [delay, time] of arrivals.entries()) {
    const message = time < "22:10" ? 0 : time === "22:10" ? 1 : 2;
    assert.deepEqual(outcome("bus", delay), [delay, time, message]);
  }
});

test("each disassembly fee gives the full quote and a distinct message at exactly 2500", () => {
  for (let fee = 0; fee <= 400; fee += 50) {
    const message = fee < 100 ? 0 : fee === 100 ? 1 : 2;
    assert.deepEqual(outcome("quote", fee), [fee, 2400 + fee, message]);
  }
});

test("both players' changes show explicit signs except at zero and average −20 ms", () => {
  function readChange(text) {
    assert.match(text, /^(?:0|[+−][1-9]\d*)$/);
    return Number(text.replace("−", "-"));
  }

  for (let change = -60; change <= 20; change += 5) {
    const [first, second, message] = outcome("pair", change);
    assert.equal(readChange(first), change);
    assert.equal((change + readChange(second)) / 2, -20);
    assert.equal(message, 0);
  }
});
