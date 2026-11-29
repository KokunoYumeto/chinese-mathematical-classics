# Rare-character fallback

The reader keeps Noto Serif CJK SC as its Chinese font. The published reader used SimSun-ExtB, a Windows font, for the characters Noto Serif CJK SC lacks; the second pass (GPT-6 Astra, ChatGPT Pro mode, 28-29 November 2026) replaced it with BabelStone Han, which may be redistributed. Nine characters of the reader need it: 𡨋 U+21A0B, 𤓰 U+244F0, 𥳑 U+25CD1, 𥿄 U+25FC4, 𦣱 U+268F1, 𩔖 U+29516, 𫎇 U+2B387, 𬖂 U+2C582, 𮮐 U+2EB90.

JiuzhangRareFallback.ttf is a renamed subset of BabelStone Han 16.0.3 holding those nine characters and the space glyph that font initialization needs, made with `make_fallback.py` (fontTools) by Claude Opus 5.5 (Anthropic, effort max) on 29 November 2026 in place of the whole 52 MB font. Glyph outlines and character mappings are not altered; the family, full, unique and PostScript names are changed to Jiuzhang Rare Fallback / JiuzhangRareFallback to mark the derivative. Copyright and licence metadata are kept. ARPHIC_LICENSE.txt is the unmodified licence (Arphic Public License).

West, A. (2025). *BabelStone Han* (Version 16.0.3) [Font]. BabelStone. https://www.babelstone.co.uk/Fonts/Han.html

- Download: https://www.babelstone.co.uk/Fonts/Download/BabelStoneHan.zip
- Original TTF SHA-256: d8bb747b3fdccd84a60bd0aa56bb90937270d0bd15f1101cd8f2a5a3709dd0a3
- Licence: https://ftp.gnu.org/non-gnu/chinese-fonts-truetype/LICENSE
- Licence file SHA-256: ba74a961aaa5fa7e73dc67276df2781ba405da2cb30c52c9d9eee9c200d4d11e
- Subset: 23,484 bytes; SHA-256 bc3b64f753458ed95fc2c356bfc85624d99c70ded00e9104b3f3197c3d7b88ec

This is a typography repair only: every Chinese character of the reader is kept.
