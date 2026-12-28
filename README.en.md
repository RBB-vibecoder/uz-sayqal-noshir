# Sayqal

An open-source final-pass editor for Uzbek literary translations. *Sayqal* means "polish".

[Oʻzbekcha README](README.md) (complete documentation) · [Online checker](https://rbb-vibecoder.github.io/uz-sayqal-noshir/) · [Sample report](https://rbb-vibecoder.github.io/uz-sayqal-noshir/namuna-hisobot.html) · Apache-2.0

## The problem

Machine and human translations into Uzbek often read as correct but translated. They carry phrases that
translators use far more often than Uzbek authors do, and word pairs that Uzbek prose hardly ever contains.
A language model asked to "make it natural" tends to fix some of these and add new ones.

Sayqal has Claude propose edits, and checks the proposals with code. An editor makes every final decision.

## Try it in a minute

**In your browser, nothing to install:** [open the checker](https://rbb-vibecoder.github.io/uz-sayqal-noshir/) and paste Uzbek text or drop in a Word file.

On your computer: Python 3.10 or newer. No API key, corpus or other packages needed.

```sh
git clone https://github.com/RBB-vibecoder/uz-sayqal-noshir.git
cd uz-sayqal-noshir
python sayqal.py tekshir namuna/sariq-gulqogoz/tarjima.txt   # check a text
python sayqal.py oyna --och                                  # the same check in your browser
```

- `tekshir` ("check") reports phrases typical of translations, officialese, wrong apostrophe characters,
  very long sentences and chains of genitives. It reads `.txt`, and `.docx` with `pip install "sayqal[word]"`.
- `oyna` ("window") writes a single HTML file for editors who don't use a terminal. It opens Word files,
  works offline, and the text never leaves the browser.

To see what the full pipeline produces, open the [sample report](https://rbb-vibecoder.github.io/uz-sayqal-noshir/namuna-hisobot.html):
26 proposed edits to a complete Uzbek translation of Charlotte Perkins Gilman's *The Yellow Wallpaper*.

## How the full pipeline works

1. **Prepare** (`tayyorla`): split the translation into paragraphs, freeze glossary terms, attach house rules.
2. **Map the book** (optional): one agent reads the whole text and notes motifs, verbal tics and the narrator's voice.
3. **Blind reader** (optional): another agent reads only the Uzbek text and marks where a reader would stumble.
4. **Edit**: Claude proposes changes, each with a type and a reason. Runs through the Claude API or Claude Code agents.
5. **Corpus gate** (`darvoza`): code compares n-grams in each proposal with original Uzbek prose. Proposals that move
   the text away from it are flagged and can be reverted.
6. **Review** (`hisobot`): the editor accepts, edits or rejects each change in an HTML or Word report.
   Decisions feed an example bank that guides later books.

Steps 2, 3 and 5 can be skipped. Step 5 needs a corpus that you build locally: the texts are copyrighted or too
large to ship. The [Uzbek README](README.md) explains how.

## Results so far

On one 267-paragraph story, phrases typical of translations fell from 3.8 to 0.22 per 1,000 words. Unusual word pairs
fell only from 4.65 to 3.9, because heavier rewriting also introduces new ones.

In blind comparisons, one editor preferred the full pipeline to the corpus-only version 33 to 27. That is **not**
statistically significant (p = 0.52). Larger tests with more texts and editors are needed; the protocol is in
[SINOV.md](SINOV.md) (Uzbek).

## `uz_imlo`: a small spelling library

It has no dependencies and can be used on its own:

```python
from uz_imlo import apostrof, kirill_lotin

apostrof("O'zbekiston ma'nosi")   # 'Oʻzbekiston maʼnosi'  (U+02BB and U+02BC)
kirill_lotin("Ўзбекистон")        # 'Oʻzbekiston'
```

```sh
pip install "sayqal @ git+https://github.com/RBB-vibecoder/uz-sayqal-noshir.git"
```

Transliteration works by rule, without a dictionary, so some loanwords come out wrong («объект» → `obʼyekt`).

## Limits

- The checker's findings are hints, not verdicts. Many flagged phrases are fine in context.
- Command names, reports and most documentation are in Uzbek.
- The house rules in `qoidalar/` belong to one publisher. Edit them to match yours.

## Contributing

Issues and pull requests are welcome in Uzbek or English: see [CONTRIBUTING.md](CONTRIBUTING.md) and the
[good first issues](https://github.com/RBB-vibecoder/uz-sayqal-noshir/labels/good%20first%20issue).

The sample translation in `namuna/` is not covered by Apache-2.0; see its [README](namuna/sariq-gulqogoz/README.md).
