"""Rebuild the corrected reader without the original batch-result files.

Run from any directory: python scripts/build_reader.py
Then, from edition: xelatex -interaction=nonstopmode -halt-on-error jiuzhang-suanshu.tex
Repeat XeLaTeX until the table of contents and references settle.
The unit renderer reproduces the supplied build_editions.py conventions.
The title credits, rights paragraph, unit macros and source list are retained.
"""
from pathlib import Path
import json,re
ROOT=Path(__file__).resolve().parents[1]
PREFIX='\\documentclass[11pt]{article}\n\\usepackage[a4paper,margin=24mm]{geometry}\n\\usepackage{fontspec}\n\\usepackage[AutoFallBack=true]{xeCJK}\n\\setmainfont{Noto Serif}\n\\setCJKmainfont{Noto Serif CJK SC}\n\\setCJKfallbackfamilyfont{\\CJKrmdefault}[Path=fonts/]{BabelStoneHan.ttf}\n\\xeCJKDeclareCharClass{CJK}{"25A1, "25CB}\n\\usepackage{xcolor}\n\\usepackage[hidelinks]{hyperref}\n\\setlength{\\parindent}{0pt}\n\\setlength{\\parskip}{0.4em}\n\\setlength{\\marginparwidth}{50pt}\n\\setlength{\\marginparsep}{8pt}\n\\newcommand{\\zhsmall}{\\footnotesize\\color{black!70}}\n\\newcommand{\\unitlabel}[1]{\\marginpar{\\raggedleft\\tiny\\color{gray}#1}}\n\\newenvironment{unitzh}{\\par\\CJKfontspec{Noto Serif CJK SC}[AutoFallBack=true]\\large\\linespread{1.25}\\selectfont}{\\par}\n\\newenvironment{uniten}{\\par\\small\\color{black!85}}{\\par\\medskip}\n\\AddToHook{cmd/unitlabel/before}{\\leavevmode}\n\\sloppy\n\\begin{document}\n\\begin{titlepage}\\centering\n{\\fontsize{34}{40}\\selectfont 九章算術}\\par\\vspace{1em}\n{\\LARGE The Nine Chapters on the Mathematical Art}\\par\\vspace{0.6em}\n{\\large with the commentary of Liu Hui (魏 劉徽注) and the annotations of Li Chunfeng and others (唐 李淳風等注釋)}\\par\\vspace{2em}\n{\\normalsize Chinese text with modern punctuation, and a complete English translation}\\par\\vfill\n\\begin{minipage}{0.86\\textwidth}\\small\nChinese text: Sibu congkan photo-reprint of the Weiboxie edition (四部叢刊, 景上海涵芬樓藏微波榭刊本), as transcribed on Chinese Wikisource (the pages and revisions used are listed at the end).\nPunctuation, division into units and English translation: AI-produced by Claude Opus 5.5 (Anthropic) at effort max, 24--25 October 2026.\nThe punctuated Chinese was checked by program against the Wikisource text: every character is reproduced, in order,\nand small print (commentary) stays small print. In the translation, commentary is given in square brackets with its\nauthor. The labels in the margin identify the units of the machine-readable file units.jsonl.\n\\end{minipage}\n\\end{titlepage}\n\\tableofcontents\\clearpage\n'
SUFFIX='\\clearpage\\section*{Sources}\\addcontentsline{toc}{section}{Sources}\nThe Chinese text is Sibu congkan photo-reprint of the Weiboxie edition (四部叢刊, 景上海涵芬樓藏微波榭刊本), as transcribed on Chinese Wikisource. The text of the work is in the public domain; the Wikisource transcription is credited here with the pages and revisions used. The punctuation, the division into units and the English translation are AI-produced and dedicated to the public domain (CC0 1.0).\n\n\\begin{itemize}\n\\item \\href{https://zh.wikisource.org/wiki/\\%E4\\%B9\\%9D\\%E7\\%AB\\%A0\\%E7\\%AE\\%97\\%E8\\%A1\\%93_\\%28\\%E5\\%9B\\%9B\\%E9\\%83\\%A8\\%E5\\%8F\\%A2\\%E5\\%88\\%8A\\%E6\\%9C\\%AC\\%29/\\%E5\\%BA\\%8F}{序}, revision 2658132\n\\item \\href{https://zh.wikisource.org/wiki/\\%E4\\%B9\\%9D\\%E7\\%AB\\%A0\\%E7\\%AE\\%97\\%E8\\%A1\\%93_\\%28\\%E5\\%9B\\%9B\\%E9\\%83\\%A8\\%E5\\%8F\\%A2\\%E5\\%88\\%8A\\%E6\\%9C\\%AC\\%29/\\%E7\\%9B\\%AE\\%E9\\%8C\\%B2}{目録}, revision 2658133\n\\item \\href{https://zh.wikisource.org/wiki/\\%E4\\%B9\\%9D\\%E7\\%AB\\%A0\\%E7\\%AE\\%97\\%E8\\%A1\\%93_\\%28\\%E5\\%9B\\%9B\\%E9\\%83\\%A8\\%E5\\%8F\\%A2\\%E5\\%88\\%8A\\%E6\\%9C\\%AC\\%29/\\%E5\\%8D\\%B7\\%E7\\%AC\\%AC\\%E4\\%B8\\%80}{卷第一}, revision 2658134\n\\item \\href{https://zh.wikisource.org/wiki/\\%E4\\%B9\\%9D\\%E7\\%AB\\%A0\\%E7\\%AE\\%97\\%E8\\%A1\\%93_\\%28\\%E5\\%9B\\%9B\\%E9\\%83\\%A8\\%E5\\%8F\\%A2\\%E5\\%88\\%8A\\%E6\\%9C\\%AC\\%29/\\%E5\\%8D\\%B7\\%E7\\%AC\\%AC\\%E4\\%BA\\%8C}{卷第二}, revision 2658135\n\\item \\href{https://zh.wikisource.org/wiki/\\%E4\\%B9\\%9D\\%E7\\%AB\\%A0\\%E7\\%AE\\%97\\%E8\\%A1\\%93_\\%28\\%E5\\%9B\\%9B\\%E9\\%83\\%A8\\%E5\\%8F\\%A2\\%E5\\%88\\%8A\\%E6\\%9C\\%AC\\%29/\\%E5\\%8D\\%B7\\%E7\\%AC\\%AC\\%E4\\%B8\\%89}{卷第三}, revision 2658136\n\\item \\href{https://zh.wikisource.org/wiki/\\%E4\\%B9\\%9D\\%E7\\%AB\\%A0\\%E7\\%AE\\%97\\%E8\\%A1\\%93_\\%28\\%E5\\%9B\\%9B\\%E9\\%83\\%A8\\%E5\\%8F\\%A2\\%E5\\%88\\%8A\\%E6\\%9C\\%AC\\%29/\\%E5\\%8D\\%B7\\%E7\\%AC\\%AC\\%E5\\%9B\\%9B}{卷第四}, revision 2658137\n\\item \\href{https://zh.wikisource.org/wiki/\\%E4\\%B9\\%9D\\%E7\\%AB\\%A0\\%E7\\%AE\\%97\\%E8\\%A1\\%93_\\%28\\%E5\\%9B\\%9B\\%E9\\%83\\%A8\\%E5\\%8F\\%A2\\%E5\\%88\\%8A\\%E6\\%9C\\%AC\\%29/\\%E5\\%8D\\%B7\\%E7\\%AC\\%AC\\%E4\\%BA\\%94}{卷第五}, revision 2658138\n\\item \\href{https://zh.wikisource.org/wiki/\\%E4\\%B9\\%9D\\%E7\\%AB\\%A0\\%E7\\%AE\\%97\\%E8\\%A1\\%93_\\%28\\%E5\\%9B\\%9B\\%E9\\%83\\%A8\\%E5\\%8F\\%A2\\%E5\\%88\\%8A\\%E6\\%9C\\%AC\\%29/\\%E5\\%8D\\%B7\\%E7\\%AC\\%AC\\%E5\\%85\\%AD}{卷第六}, revision 2658139\n\\item \\href{https://zh.wikisource.org/wiki/\\%E4\\%B9\\%9D\\%E7\\%AB\\%A0\\%E7\\%AE\\%97\\%E8\\%A1\\%93_\\%28\\%E5\\%9B\\%9B\\%E9\\%83\\%A8\\%E5\\%8F\\%A2\\%E5\\%88\\%8A\\%E6\\%9C\\%AC\\%29/\\%E5\\%8D\\%B7\\%E7\\%AC\\%AC\\%E4\\%B8\\%83}{卷第七}, revision 2658140\n\\item \\href{https://zh.wikisource.org/wiki/\\%E4\\%B9\\%9D\\%E7\\%AB\\%A0\\%E7\\%AE\\%97\\%E8\\%A1\\%93_\\%28\\%E5\\%9B\\%9B\\%E9\\%83\\%A8\\%E5\\%8F\\%A2\\%E5\\%88\\%8A\\%E6\\%9C\\%AC\\%29/\\%E5\\%8D\\%B7\\%E7\\%AC\\%AC\\%E5\\%85\\%AB}{卷第八}, revision 2658141\n\\item \\href{https://zh.wikisource.org/wiki/\\%E4\\%B9\\%9D\\%E7\\%AB\\%A0\\%E7\\%AE\\%97\\%E8\\%A1\\%93_\\%28\\%E5\\%9B\\%9B\\%E9\\%83\\%A8\\%E5\\%8F\\%A2\\%E5\\%88\\%8A\\%E6\\%9C\\%AC\\%29/\\%E5\\%8D\\%B7\\%E7\\%AC\\%AC\\%E4\\%B9\\%9D}{卷第九}, revision 2658142\n\\end{itemize}\n\\end{document}\n'

def tex_escape(s):
    s=s.replace("\\", "\\textbackslash{}")
    for a,b in (("&","\\&"),("%","\\%"),("$","\\$"),("#","\\#"),("_","\\_"),("{","\\{"),("}","\\}"),("~","\\textasciitilde{}"),("^","\\textasciicircum{}")):
        s=s.replace(a,b)
    return s

def zh_tex(z):
    z=tex_escape(" ".join(z.split()))
    z=re.sub(r"〈(.*?)〉",lambda m:"{\\zhsmall "+m.group(1)+"}",z)
    return z.replace("〈","").replace("〉","")

def en_tex(e):
    e=tex_escape(e.strip())
    e=re.sub(r"\n\s*\n","\n\n",e)
    return e.replace("⟨","$\\langle$").replace("⟩","$\\rangle$")

def unit_block(u):
    return "\\begin{unitzh}\\unitlabel{%s}%s\\end{unitzh}\n\\begin{uniten}%s\\end{uniten}"%(u['id'],zh_tex(u['zh']),en_tex(u['en']))

def build():
    us=[json.loads(s)for s in (ROOT/'edition/units.jsonl').read_text(encoding='utf-8').splitlines()]
    sections=[];body=[]
    for u in us:
        sec=u['section']
        if sec not in sections:
            sections.append(sec)
            body.append("\\section*{%s}\\addcontentsline{toc}{section}{%s}"%(tex_escape(sec),tex_escape(sec)))
        body.append(unit_block(u))
    output=PREFIX+"\n\n".join(body)+"\n"+SUFFIX
    (ROOT/'edition/jiuzhang-suanshu.tex').write_text(output,encoding='utf-8',newline='\n')
    print(f"Rebuilt {len(us)} units in {len(sections)} sections.")
    return output

if __name__=='__main__':build()
