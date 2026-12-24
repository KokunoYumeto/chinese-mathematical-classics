# 孫子算經 — sources

Chinese text: text as transcribed on Chinese Wikisource, with the Siku quanshu abstract, as transcribed on Chinese Wikisource. Pages and the revisions used:

- [孫子算經](https://zh.wikisource.org/wiki/%E5%AD%AB%E5%AD%90%E7%AE%97%E7%B6%93), revision 2436749


## Comparison with the print (22 December 2026)

The whole text was compared with the printed pages by Claude Opus 5.6 (Anthropic, effort max), and corrected; every correction is in [CORRECTIONS_20261222.tsv](CORRECTIONS_20261222.tsv), and its rows on the English belong to the older translation. The English was translated anew on 24 December 2026; how, and with which words for the terms, is in [translation-20261224](translation-20261224/).

- *Siku quanshu*, Wenyuange copy, reprint, volume 797, pages 139 to 159 ([scan on Wikimedia Commons](https://commons.wikimedia.org/wiki/File:%E6%96%87%E6%B7%B5%E9%96%A3%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8_0797%E5%86%8A.djvu), pages 144 to 164 of the file). The text of this edition is that of this print, with its abstract, dated 1778, in place of the later version in the General Catalogue.
- The Song print, made after the Imperial Library's edition of 1084 ([scan at the Internet Archive](https://archive.org/details/02094034.cn)), for doubtful places.
- Conway, *Sun Tzŭ's Computational Classic*, 2019 to 2023 ([web edition](https://yawnoc.github.io/sun-tzu/)), which compares four texts, was used as a check of the comparison.

Six places where the print has a slip are kept in the Chinese and marked in the English with "this edition": 1.9, 2.9, 6.6, 6.20, 6.29 and 6.32.

The sections below are the records of the second reading of November 2026. They describe the text as it was then.

## Audit provenance

The second pass uses only the supplied transcription and revision as the Chinese witness. The complete Chinese strings, unit identifiers, section values, source links and revision identifiers are preserved. Other supplied works are consulted for terminology only. No external edition or translation was used to complete missing characters.

Reference (APA style): Chinese Wikisource contributors. (n.d.). *孫子算經* [Revision 2436749; supplied snapshot fetched October 24, 2026]. Chinese Wikisource. https://zh.wikisource.org/w/index.php?title=孫子算經&oldid=2436749

Second-pass translation and mathematical audit: GPT-6 Astra, ChatGPT Pro mode, this run, November 28, 2026 (UTC). The original reader’s credit and rights wording is preserved verbatim.

## Supplied source fingerprints

| Supplied item | SHA-256 |
|---|---|
| MANIFEST.tsv | c3d3d3fd0a1b148b58e1b1d9d442f1e210bd47bbfbfc80eed7ffe0df1eaaf1d7 |
| edition/SOURCES.md | 077c8b588292ed0557fd3124e1c675d6d354c3bde058d28473bb5bbcab857ec5 |
| edition/sunzi-suanjing.tex | 1c66ad226a9adc2e4e42724c2e0bdb606e98ad2c5ab6ffc3693180224406e581 |
| edition/units.jsonl | 7bae87a2b23b3abae0b2ac882f98ee281ee1a9aef2200ba378a4a642d5665cfb |
| other_works/ceyuan-haijing_units.jsonl | 8d29049747da6d54ca9267f89caa79baf4304b1ffbdd490dfb4a2cf626e24387 |
| other_works/jiuzhang-suanshu_units.jsonl | 81fa77c17b6400531592ee8caa1c3a2a48aa09da9c45d1b682fcf3edf5af1755 |
| other_works/shushu-jiuzhang_units.jsonl | e1da324887ee9440ceb5de1ed27197e4cc1a9c28d1b8c2e333bd67294498a38d |
| tools/SHORT_ENGLISH_FLAGS.md | 46895128a1c0255375abc6c5bc99298f37b949705149a8b28ac78b0b4e49db0d |
| tools/TRANSLATION_SPEC.md | 89132ade72e969b8b39135b22b3cc317d49171ca9de44c322217391178601300 |
| tools/build_editions.py | 2b87b14c30532b95bd40a1646fa6d3dcf6f23df53ec73fa2058c2d569adb4d4b |
| tools/rare_chars.py | 6ae7394dc716f4f26d80113ddb5e191ad59fc4fb081f4faccecf7083f1b12e3a |
| wikisource_text/00.json | 207b4018505faa8f55bb10353f61c804db26aede40054f8d1c0acfa0ca7bbcb5 |
| wikisource_text/00.txt | 647b05846ffa40ae1d8350282c2c8c19fb93dc935473bf60e0b4b72f8ad5d5df |


## Build-only software sources

The execution environment lacked a LaTeX format cache and the Chinese packages. A local format was generated from the installed LaTeX sources. The following TeX Live 2024 runtime packages supplied compatible xeCJK and ctex files. They were used only to build the reader; they are not textual witnesses and their files are not included in this archive. Page references are not applicable to runtime software.

| Software | Retrieval address | SHA-256 of downloaded package |
|---|---|---|
| xeCJK 3.9.1, TeX Live 2024 runtime package | https://ftp.math.utah.edu/pub/tex/historic/systems/texlive/2024/tlnet-final/archive/xecjk.tar.xz | 3975a09d07169e9c2c3e66b85990a76de6879e635bf428ddfee17118233a2bd4 |
| ctex runtime package, TeX Live 2024 | https://ftp.math.utah.edu/pub/tex/historic/systems/texlive/2024/tlnet-final/archive/ctex.tar.xz | 2d8e9bf9ffa0fe0588caf425f2cb8cef3d642b99d7ca54e8fd56feae7ab48f98 |

A current CTAN xeCJK package was first tried but required a newer LaTeX kernel than the installed one; it was not used for the final build. Its retrieval address was https://mirrors.ctan.org/install/macros/xetex/latex/xecjk.tds.zip and SHA-256 was c45632dbf03d468c8fdcd9287b9765e6b462bfdce19db4c9a06188c6f186387f. Additional source files were inspected during dependency repair and were not used as textual sources or distributed:

| Runtime diagnostic source | Retrieval address | SHA-256 |
|---|---|---|
| xeCJK source ZIP | https://ctan.math.illinois.edu/macros/xetex/latex/xecjk.zip | c380e13ca09519443a71d14df428c09a39405f3569518880516d62b0d28a1724 |
| xeCJK current source | https://raw.githubusercontent.com/CTeX-org/ctex-kit/master/xeCJK/xeCJK.dtx | 8b3a5279c2501fa16ae9d01f0e6e2067644261fccdca410ec663ccafcbf16d14 |
| xeCJK 3.9.1 source | https://raw.githubusercontent.com/CTeX-org/ctex-kit/xeCJK-v3.9.1/xeCJK/xeCJK.dtx | a0ed97780e5cfda07747331986077fece843c6cc0bc9177997c1250326b55992 |
