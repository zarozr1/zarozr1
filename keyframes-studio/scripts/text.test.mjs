import assert from "node:assert/strict";
import { test } from "node:test";
import { endsPhrase, forDisplay, isArabic, normalizeWord } from "../src/lib/text.ts";

test("Arabic words match across tashkeel, hamza and punctuation", () => {
  assert.equal(normalizeWord("إصبعَك،"), normalizeWord("اصبعك"));
  assert.equal(normalizeWord("الشاشة؟"), normalizeWord("الشاشه"));
  assert.notEqual(normalizeWord("قلم"), normalizeWord("إصبع"));
  assert.notEqual(normalizeWord("والقلم"), normalizeWord("القلم"));
});
test("English words match as before", () => {
  assert.equal(normalizeWord("Don't,"), "don't");
  assert.equal(normalizeWord("4K!"), "4k");
});
test("display, script and punctuation", () => {
  assert.equal(forDisplay("مُدرِّس"), "مدرس");
  assert.equal(forDisplay("أصلاً"), "أصلاً");
  assert.equal(normalizeWord("أصلاً"), normalizeWord("اصلا"));
  assert.ok(isArabic("شاشة iPhone") && !isArabic("iPhone 4"));
  assert.ok(["ليه؟", "طيب،", "so,"].every(endsPhrase) && !endsPhrase("كلمة"));
});
