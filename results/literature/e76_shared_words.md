# E76: do Lakalei and Idaté share words found nowhere else? (Addendum 33)

## Rules, written before the test

Committed on 25 December 2026, after E74 and E75 failed. This is the fifth idea tried in this round.

**Why.** Grimes and Edwards (2026, section 4.4) put Lakalei and Idaté together on shared sound changes and "at least five lexically specific innovations" (table 04-17: 'road', 'far', 'land', 'fire', 'egg'). All five are inherited words with an irregular sound. They list no word that the pair has *replaced*. New words shared by two languages and by no neighbor would be separate evidence for a common ancestor.

**The claim (H).** Lakalei and Idaté share at least five words that no other language of the region has and that are not inherited from an older stage.

**Not blind.** The word lists have been open throughout this study, but nobody has counted such words. The count is not known.

**Step 1, by program.** LexiRumah 3.0.1, all concepts. Lakalei `laka1255`; Idaté `idat1237` and `idat1237-cribas` together.

- Forms are simplified: glottal stops, length, stress, hyphens and raised letters are removed.
- *Match*: edit distance divided by the longer length is at most 0.4. Forms shorter than three segments are left out.
- *Found nowhere else*: no variety between 122.7° and 127.6° east and between 11° and 7.4° south, Austronesian or Papuan, has a form for that concept within 0.5 of the Lakalei or the Idaté form. At least 15 other languages must have the concept.
- **Chance.** Idaté's meanings are shuffled 1,000 times (seed 20261229), and the count is repeated.
- **Yardstick.** The same count for every pair of Austronesian languages in the box that share at least 150 concepts, as a share of those concepts. The varieties of one language are pooled.

**Step 2, by hand.** A word is struck out if any of these holds, and the reason is recorded:

1. The *Austronesian Comparative Dictionary* or Grimes and Edwards (2026) has a source for it, in this or a near meaning, dating from before Lakalei and Idaté.
2. A similar word with this or a near meaning is in any other language of LexiRumah, in the study's own lists (`data/d1`), or in Grimes and Edwards (2026).
3. It is a loan from Portuguese, Malay or Tetun.
4. It is transparently made of words that neighbors share (a compound or a derived form), or it imitates a sound.

**Verdict.**

- **H holds** if at least five words survive step 2 and the count of step 1 is above 99% of the shuffles.
- **H is weakened** if three or four survive.
- Otherwise it is dropped.

**What this cannot show.** Lakalei and Idaté are neighbors, so one may have borrowed from the other. A word may also be old and lost elsewhere, or present in a language with a short list. The result says nothing about where the pair belongs. C1 stays **unresolved**.

## Result, after the rules

**Dropped.** The pair shares 236 concepts, and step 1 finds only three words that no other language has: *wai ahuk* 'ash', *nain* 'person' and *loosa* 'why'. That is more than chance (mean 0.1, at most 2 in 1,000 shuffles), but too few for the claim, and only *loosa* could survive step 2: 'ash' is 'fire' plus the ordinary word for ash, and *nain* is also Tetun, 'owner'. By this count the pair ranks 21st of 447. Files: `e76_candidates.csv`, `e76_pairs.csv`.

So the pair rests on shared sound changes, not on words of its own.
