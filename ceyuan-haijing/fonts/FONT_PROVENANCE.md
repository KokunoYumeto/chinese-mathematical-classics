# Rare-character fallback

The reader retains Noto Serif CJK SC as its main Chinese font. The supplied SimSun-ExtB fallback was unavailable in the restored build environment. The four otherwise missing characters are 𧁑 U+27051, 𫝊 U+2B74A, 𢃄 U+220C4, and 𤣥 U+248E5.

CeyuanRareFallback.ttf is a renamed subset of BabelStone Han 16.0.3 containing those four rare characters and the space glyph required by font initialization. Glyph outlines and character mappings were not altered. The subset was generated with the included make_fallback.py script using fontTools; family, full, unique and PostScript names were changed to Ceyuan Rare Fallback / CeyuanRareFallback to distinguish the derivative. Copyright and license metadata are retained. ARPHIC_LICENSE.txt is the unmodified original license.

West, A. (2025). *BabelStone Han* (Version 16.0.3) [Font]. BabelStone. https://www.babelstone.co.uk/Fonts/Han.html

- Download: https://www.babelstone.co.uk/Fonts/Download/BabelStoneHan.zip
- Downloaded archive SHA-256: 6a928e436ee52d1857c32b5e4d5e71f4f0a9d13ccf660fc4f1ff08df930e12dc
- Original TTF SHA-256: d8bb747b3fdccd84a60bd0aa56bb90937270d0bd15f1101cd8f2a5a3709dd0a3
- License: https://ftp.gnu.org/non-gnu/chinese-fonts-truetype/LICENSE
- License file SHA-256: ba74a961aaa5fa7e73dc67276df2781ba405da2cb30c52c9d9eee9c200d4d11e
- Delivered subset: 19,744 bytes; SHA-256 c6b98e21e836ffbfda632d96ed9d054480c6e8f021c8032578f96fcd5a297d34

The source font is not bundled. The necessary modified subset and its license are included so the reader builds without installing a proprietary fallback font. This is a typography repair only: every Chinese character and every unit’s Chinese TeX block is preserved.
