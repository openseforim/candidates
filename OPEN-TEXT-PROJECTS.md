# Open text and OCR projects that Open Seforim could use

Survey of 26-Dec-2026. Question of the owner: are there other open projects like Igor Mendel Itkin's
([mitkin89](https://github.com/mitkin89)) that are relevant for Open Seforim?

**Short answer.** No second project was found that publishes whole works of German Jewish scholarship as open text, as Itkin does.
What was found is of three other kinds: a modern scholarly dictionary that cites Krauss by page, OCR models and test sets for
Hebrew and Rashi script, and lexicons and corpora for checking references.

**How it was made.** About 80 searches on GitHub, some code searches, the interfaces of Hugging Face, Zenodo and GitLab, and web
search. The README or record page of each project in the tables was opened, unless the row says "not verified". Some pages were read
through a tool that summarises them, so check a figure at the link before you quote it. No data was downloaded and no model was
run: all error rates are the publishers' own. A search that finds nothing does not prove that nothing exists.

**Licence, in one line each**

- CC0, public domain, CC BY: we can republish, with a credit for CC BY.
- CC BY-SA: we can republish, but the adapted text must have the same licence.
- NC (non-commercial): do not put it in a reader. Our readers let others reuse the text freely, and NC does not.
- No licence stated: all rights reserved. Read it and cite it; do not copy it.
- A licence on an OCR *model* is a separate matter from the text that the model reads. For an NC model, the safe use is comparison and
  checking; ask the makers before a published reader is based on its output.

## 1. Itkin: bacher-works (wanted)

[mitkin89/bacher-works](https://github.com/mitkin89/bacher-works), version 1.0.1 of 21-Dec-2026. German text, transcribed with Claude
from archive.org scans.

| Work (edition) | Sections | Passages | Footnotes | Plain text file |
|---|---:|---:|---:|---:|
| *Die Agada der Tannaiten* I (2nd ed. 1903), II (1890) | 139 | 1,837 | 4,976 | 2.6 MB |
| *Die Agada der palästinensischen Amoräer* I–III (1892–1899) | 63 | 4,267 | 11,115 | 4.8 MB |
| *Die Agada der babylonischen Amoräer* (1878, with the additions of 1913) | 13 | 342 | 846 | 0.4 MB |
| *Rabbanan. Die Gelehrten der Tradition* (1914) | 6 | 528 | 602 | 0.2 MB |
| *Bibelstellenregister* to the *Agada* volumes (1902) | 41 | 7,011 | 0 | 0.2 MB |
| *Die exegetische Terminologie der jüdischen Traditionsliteratur* I–II (1899, 1905) | 48 | 1,683 | 1,747 | 1.5 MB |
| *Tradition und Tradenten* (1914), with Guttmann's index of names | 51 | 7,671 | 6,820 | 1.5 MB |
| Index to the *Agada* works (made for Safran, not by Bacher) | 17 | 1,774 | 0 | 0.2 MB |

- **Also there:** tables of the references to Bible, Mishnah, Talmud and Midrash in Sefaria's notation (about 59,000 rows in six
  files); 444 sages with Hebrew names and links to Bacher's chapters; the *Terminologie* as a dictionary of 753 entries. The
  repository gives no word count.
- **Page numbers:** yes, inside the text (`[S. n]`, `[II, S. n]`). The project's own check report lists 28 places where the count
  jumps, most of them near the end of a volume. Compare these places with the scans.
- **State of checking:** not proofread (the README says so). Uncertain readings are marked `[?]`. Bacher's own corrections are not worked
  into the text. The automatic check found 15 references to verses that do not exist: some are only another verse count (Exodus 20),
  others look like reading errors. In 1,478 cases a link from the Bible index leads to a passage that does not name the verse.
- **Licence:** CC BY 4.0 for the text and the data, MIT for the scripts. The portrait is not covered.
- **Use:** (a) readers: five of these works have a candidate file here; *Rabbanan* has none; (b) references: the citation tables;
  (c) dictionary: the *Terminologie*, and the table of sages.
- **On disk:** not yet on 26-Dec-2026; the coordinating session downloads it.

Already on disk from Itkin: Löw's *Flora*, Krauss (*Archäologie*, *Lehnwörter* II) and Levy's two dictionaries (all CC BY 4.0).

### Not wanted now (owner, 26-Dec-2026)

- [hamburger-realencyclopaedie](https://github.com/mitkin89/hamburger-realencyclopaedie): *Real-Encyclopädie*, 3,026 entries; CC BY 4.0; not fully proofread.
- [ginzberg-legenden-der-juden](https://github.com/mitkin89/ginzberg-legenden-der-juden): German *Legends*, vols. 1–4, 3,843 paragraphs; CC BY 4.0 only for the new editorial work.
- [wunesche-midraschim](https://github.com/mitkin89/wunesche-midraschim): 15 German Midrash translations, 6,839 segments; rights differ by source.
- [german-talmud-translations](https://github.com/mitkin89/german-talmud-translations): Goldschmidt's whole Bavli and eight tractates by others; CC BY 4.0 stated for the 19th-century part only.
- [german-jewish-bible-commentary](https://github.com/mitkin89/german-jewish-bible-commentary): Bible translations and commentaries; 204 source files have no licence field.
- [mandelstamm-mischne-tora](https://github.com/mitkin89/mandelstamm-mischne-tora): 39 parts of the *Mishneh Torah* in German; mostly public domain.
- [mendelssohn-pentateuch](https://github.com/mitkin89/mendelssohn-pentateuch): Biur (Vienna 1795) and the German translation; CC BY 4.0; not fully proofread.
- [field-hexapla](https://github.com/mitkin89/field-hexapla): Field's *Hexapla*, 1,838 pages; CC BY 4.0, the morphology CC BY-SA.
- [lxx-peshitta-apparatus](https://github.com/mitkin89/lxx-peshitta-apparatus): differences from the Masoretic text; its sources are NC.
- [masora](https://github.com/mitkin89/masora): 26,969 Masorah notes from Corpus Masoreticum; CC BY-SA 4.0.
- [inscriptions-rabbinic-sources](https://github.com/mitkin89/inscriptions-rabbinic-sources): 2,623 citations in editions of inscriptions; CC BY 4.0.
- [cos-anet-tuat-index](https://github.com/mitkin89/cos-anet-tuat-index): Bible verses to ancient Near Eastern texts; CC BY 4.0.
- [Safran](https://github.com/mitkin89/Safran): his offline library program; code MIT, the bundled texts have their own licences, some NC.
- [sefaria-mirror](https://github.com/mitkin89/sefaria-mirror): copy of Sefaria's export of 30-Nov-2026; we take the texts from Sefaria's bucket.

## 2. Texts, dictionaries and corpora by other people, ranked by use for us

| # | Project | What it holds | Size | Licence | State of checking | What we could do with it | On disk? |
|---|---|---|---|---|---|---|---|
| 1 | [acdh-oeaw/dlirl-data](https://github.com/acdh-oeaw/dlirl-data), *Dictionary of Loanwords in Rabbinic Literature* (Plietzsch, Katsikadeli, Slepoy, Klampfl; [list of words](https://acdh-oeaw.github.io/dlirl-data/html/lemmata.html)) | Greek and Latin loanwords in Genesis Rabbah and Yalkut Shimoni, in TEI: forms, variants by manuscript, Greek word, quoted passage with English, notes | 241 + 103 entry files, 16.5 MB | **None stated** ("© Copyright OEAW"): do not copy | Work of scholars; many references are marked `draft` in the files | **For Krauss's *Lehnwörter*.** A code search finds "Krauss" in 280 of the files, and the entry that was opened cites him by page ("Krauss, LW II 211a"). So it can give the page of a word (Itkin's text has none) and show where modern scholars differ from Krauss. A link from our entry to theirs needs no licence | No |
| 2 | [matt1260/rbt-hebrew-lexicons](https://github.com/matt1260/rbt-hebrew-lexicons) | Gesenius–Buhl, 17th ed. 1915 (German, with an English translation by AI); Gesenius–Tregelles 1857; Fürst 1867; BDB 1906 | 17,937; 7,506; 15,556; 8,037 entries. The CSV zip is 17 MB | CC BY 4.0 | Read by AI. Fürst had a second AI check, Tregelles none. "Expect OCR and translation errors" | Look up the biblical words that Löw, Krauss and Bacher discuss; model for a German dictionary with English beside it | No |
| 3 | [BraydenKO/Jastrow-Klein-Dicts](https://github.com/BraydenKO/Jastrow-Klein-Dicts) | Hebrew and Aramaic words from Greek, taken from Jastrow and Klein, with Greek from LSJ; Jastrow as CSV and XML | 32 MB | No licence for the repository; Klein is **CC BY-NC** | By script, with some manual work | A list of Jastrow's Greek words to compare with Krauss's entries. For checking only | No |
| 4 | [srophe/syriac-corpus](https://github.com/srophe/syriac-corpus) (Digital Syriac Corpus) | Classical Syriac texts in TEI | 639 XML files, 13 MB | CC BY 4.0 | Edited by scholars; no figure given | Check Löw's Syriac words and quotations, which Itkin left unchecked | No |
| 5 | [jimmissa/syriac-ocr-corpora](https://github.com/jimmissa/syriac-ocr-corpora) | OCR of Bedjan's editions of Isaac of Antioch, Isaac of Nineveh and Jacob of Serugh | 837 + 638 + 4,335 pages, 605 MB | CC BY 4.0 for the OCR; read the notices for the images | Raw machine text, partly cleaned | Search for Syriac words; the same Qoruyo models as our Barhebraeus | No |
| 6 | [Princeton Geniza Project: pgp-text](https://github.com/princetongenizalab/pgp-text), [pgp-metadata](https://github.com/princetongenizalab/pgp-metadata) | Transcriptions of Geniza documents, many in Judeo-Arabic | 97 MB of text | **CC BY-NC 4.0** (stated in the metadata repository) | Transcriptions by scholars | Parallels for the Geonic glossaries and for realia. For checking; cite and link | No |
| 7 | [MiDRASH, transcriptions of the Cairo Geniza](https://zenodo.org/records/17734473) | Machine transcription of all the Geniza images at the National Library of Israel | 445 MB zip | CC BY 4.0 | "Very preliminary and imperfect" | Search for lost passages of works that we translate. A lead only. Searchable without a download at [genizahsearch.com](https://genizahsearch.com) | No |
| 8 | [Sedra](https://sedra.bethmardutho.org/about/resources) (Beth Mardutho) | Syriac lexical data, published weekly as files | not given | **Not clear**: no licence on the two pages that were opened; Sedra III was released as "non-commercial" | "Verified" data only | Check Syriac words in Löw and Brockelmann | No |
| 9 | [Compact Memory](https://sammlungen.ub.uni-frankfurt.de/cm) (Frankfurt) | German Jewish periodicals 1768–1938 | about 500 titles, over 1,050,000 pages | **Not stated on the page** | OCR of almost all titles, not corrected | Find the articles that Bacher, Krauss and Löw cite (*MGWJ* and others). No bulk download or interface is named | No |
| 10 | [Project Ben-Yehuda dump](https://github.com/projectbenyehuda/public_domain_dump) | Hebrew literature, plain text and HTML | over 20,000 works, 897 MB | Public domain | Typed by volunteers | A source for Hebrew candidates; ground truth for OCR of old print | Catalogue files only |
| 11 | [Deutsches Textarchiv](https://www.deutschestextarchiv.de/download) | German print of 1600–1900, TEI | 1,478 texts, 361 MB (main corpus) | CC BY-SA 4.0 | A curated reference corpus | Look up old German words; a word list to find OCR errors in our German texts | No |
| 12 | [NuBerea/brockelmann-syriac-lexicon](https://huggingface.co/datasets/NuBerea/brockelmann-syriac-lexicon) | Brockelmann, *Lexicon Syriacum*, 2nd ed. 1928 | 9,398 headwords, about 31–47% of the book | "Other"; login needed | Incomplete, by its own account | Only a finding aid. We have scans of the 1st ed. (1895) | No |
| 13 | [esafern/sefaria-citation-normalizer](https://github.com/esafern/sefaria-citation-normalizer) | Program and data: English citations to Sefaria addresses | 4.6 MB | Code MIT; data partly CC BY-SA | Leaves a doubtful citation without a link | Compare its table of titles with the kit's `cite` | No |
| 14 | [bsesic/trace](https://github.com/bsesic/trace) | Python library that aligns witnesses of a Hebrew text (abbreviations, full and defective spelling) | small | MIT | Has tests | Compare two editions or two OCR readings of one Hebrew text | No |

## 3. OCR models and test sets, ranked by use for us

| # | Project | What it is | Licence | Published result | What we could do with it |
|---|---|---|---|---|---|
| 1 | [Historical Hebrew Print OCR Benchmark](https://huggingface.co/datasets/moshe-kraft/historical-hebrew-print-ocr) (moshe-kraft) | 31 proofread pages from 16 rabbinic books, 1794–1935 (16 pages in Rashi script), with the output of 29 systems | Text CC BY-SA 4.0; most scans "public domain for non-commercial use"; the authors ask that it not be used for training | Character errors, all pages: Claude Opus 5.6 0.14%, Sonnet 5.6 0.21%, Fable 5.2 0.78%, Opus 5.5 2.83%, Gemini 4 Hydrogen 3.59%, DictaRashi 4.36% (1.70% on the Rashi pages) | **Choose the model for the next Hebrew book.** Caution: one run by one author, 31 pages, and the books are public, so a model may have seen the text. Test on our own scans first |
| 2 | [DictaRashi](https://github.com/Dicta-Israel-Center-for-Text-Analysis/dicta_ocr) (Dicta, Nov-2026; [report](https://arxiv.org/abs/2611.29760)) | Tesseract model for Rashi script, trained on 1.3 million corrected lines; 3 MB; with a test set of 1,120 lines; [website](https://rashiocr.dicta.org.il/) | **CC BY-NC 4.0** | On its own test: 0.86% of characters wrong in the report, 0.62% in the README | A free second reading of Rashi script on this laptop, to find errors in a first reading. For Rashi script only (10% errors on square script) |
| 3 | [tesseract-heb-rivok](https://github.com/RivoksLab/tesseract-heb-rivok) 2.2 | Tesseract model for square Hebrew print and pointed text, 5.7 MB | CC BY-SA 4.0 (versions 2.0 and 2.1: NC) | Version 2.0: 2.6% on four books of 1872–1922, against 7.8% for Google's model | A second reading of square print. Take 2.2, not the older ones |
| 4 | [hebrew-ocr-offline](https://github.com/boro11204/hebrew-ocr-offline) | Models for Rashi and square script, and a program that compares a typed text with the scan | Apache 2.0 | `heb_rashi7`: 2.98% on Dicta's test | The free choice for Rashi script where an NC licence is a problem; look at the comparison tool |
| 5 | [german_print](https://zenodo.org/records/10519596) (Kraken) | Model for German and Latin print, 15th–20th century, Fraktur and roman type; 16 MB | CC0 | None on the page | A second reading for German books (Fraktur: Zunz, Lewysohn); it runs in Kraken, which we know |
| 6 | [jochre3-ocr](https://github.com/joliciel-informatique/jochre3-ocr) | OCR program for Yiddish print | AGPL 3.0 | See its [article](https://arxiv.org/abs/2501.08442) (not opened) | For a Yiddish book in square type |
| 7 | [YidTakNL](https://zenodo.org/records/11179901) | Yiddish regulations from Amsterdam, 1708–1846, and a Transkribus model for Vaybertaytsh type | CC BY 4.0 | 0.10% claimed | For an old Yiddish print. Whether the model is public is not verified |
| 8 | [Qoruyo guide](https://github.com/jimmissa/qoruyo-models-guide), [Sophro Mhiro](https://zenodo.org/records/17406773) | Kraken models for printed Syriac and for Syriac manuscripts | CC BY 4.0 | Sophro Mhiro: 97.4% right on its test | We used Qoruyo for Barhebraeus; the guide has the settings |
| 9 | [HeOCR](https://huggingface.co/HeOCR) | 27 models and 37 data sets for Hebrew | Models Apache 2.0; data mostly CC0 or CC BY-SA | The old-print model has no independent test yet | Look again later; the data sets are useful only to train a model |
| 10 | [BiblIA](https://zenodo.org/records/5167263) | 202 pages of medieval Hebrew manuscripts with transcription | **CC BY-NC-SA 4.0** | – | Only for a manuscript project |
| 11 | [MiDRASH Geniza 01](https://zenodo.org/records/18732245) | Handwriting model for the Geniza | **CC BY-NC-SA 4.0** | None given | The record holds only a description; the model must be requested |

## 4. Looked at and not useful

- [UniquePixels/jastrow](https://github.com/UniquePixels/jastrow): a good Jastrow website, but the text comes from Sefaria, and its README gives that as CC BY-NC.
- [NuBerea/jastrow-lexicon](https://huggingface.co/datasets/NuBerea/jastrow-lexicon) and [rabbinica](https://huggingface.co/datasets/NuBerea/rabbinica): repackaged from Sefaria and others; login needed.
- [NHLOCAL/The-Digital-Genizah](https://github.com/NHLOCAL/The-Digital-Genizah): collects texts from other sites; each keeps its own licence.
- [Otzaria library](https://github.com/Otzaria/otzaria-library): already on disk, for checking only.
- [HebrewBooks-2026/Hebrewbooks-TextLayers](https://github.com/HebrewBooks-2026/Hebrewbooks-TextLayers): corrected OCR for HebrewBooks scans, CC0; a good idea, but only 13 files so far.
- [HebrewBooks-2026/win-ocr](https://github.com/HebrewBooks-2026/win-ocr): an installer only; the source is private.
- [paddleocr-hebrew](https://github.com/RivoksLab/paddleocr-hebrew): made for receipts and forms; 9.6% errors on old print.
- [machshev/gesenius-lexicon](https://github.com/machshev/gesenius-lexicon): a program; the books are not yet processed.
- [hebrew-htr-bakeoff](https://github.com/bujnir/hebrew-htr-bakeoff): modern handwriting.
- [judeo-arabic-haggadot](https://github.com/Kashi-Noam/judeo-arabic-haggadot): page layout of printed Haggadot, not a text edition.
- [geniza-phrase-search](https://github.com/Kashi-Noam/geniza-phrase-search): a search page on the Princeton and Friedberg transcriptions; NC data.
- [hlapin/eRabbinica_app_data](https://github.com/hlapin/eRabbinica_app_data): CC0, transcriptions of witnesses (by the file names, of the Mishnah and a Mekhilta); it has no README, so the content is not verified.
- [ETCBC/peshitta](https://github.com/ETCBC/peshitta) and [ETCBC/syriac](https://github.com/ETCBC/syriac): biblical and other Syriac; the second is CC BY-NC, and Itkin reports the first as CC BY-NC too. [ETCBC/targum](https://github.com/ETCBC/targum) is already on disk.
- [dstoekl/kraken_models](https://github.com/dstoekl/kraken_models): Syriac and Coptic print models, NC; no Hebrew.
- [CitaBEREL](https://github.com/nicolasbontemps/CitaBEREL): finds Bible quotations in rabbinic Hebrew; no licence stated.
- [tanakh-talmud-dataset](https://github.com/torahbits42/tanakh-talmud-dataset): Sefaria's links as a table.
- [OpenITI](https://github.com/OpenITI/RELEASE): a very large Arabic corpus (11 GB); of use only for an Arabic source text.
- [HTR-United](https://github.com/HTR-United/htr-united): a catalogue of ground truth; for our languages it has only BiblIA and two Syriac manuscripts.
- [UB-Mannheim/dach-gt](https://github.com/UB-Mannheim/dach-gt): ground truth for German print, CC0; only to train a model.
- [Dicta on Hugging Face](https://huggingface.co/dicta-il): language models (BEREL for rabbinic Hebrew, Apache 2.0); no text corpus of books there.
- [uschor/training_kraken_hebrew_print](https://github.com/uschor/training_kraken_hebrew_print): an experiment of 2018.

## 5. Not found

- A second person or group that publishes whole works of the *Wissenschaft des Judentums* as open text. Searches for the term, and
  for Zunz, Geiger, Steinschneider and Graetz, led to no such repository except Itkin's.
- *Lehnwörter*, part I (the grammar), as text. Itkin has only part II.
- An open text of Payne Smith's *Thesaurus Syriacus* or of Dalman's dictionary. The Digital Syriac Corpus says that it made an electronic
  edition of the *Compendious Syriac Dictionary*; no download was found.
- An open download or licence of the Comprehensive Aramaic Lexicon: its home page names none.
- A Kraken model for Rashi script on Zenodo.
- A bulk download of Compact Memory's full text.

Not verified, because the page did not open: the imprint of the Austrian Academy (terms for the loanword dictionary) and the
dictionary's own site, `lrl.acdh.oeaw.ac.at`.
