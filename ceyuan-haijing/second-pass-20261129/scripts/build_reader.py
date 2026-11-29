"""Regenerate all bilingual unit blocks from JSONL, preserving book furniture.
Run from any directory. The existing TeX supplies its preamble, title, and credits;
all unit blocks and section headings are rebuilt from the machine-readable edition.
"""
import re
import audit

def rebuild():
 p=audit.ROOT/'edition/ceyuan-haijing.tex';old=p.read_text()
 prefix=old[:old.index('\\section*{測圓海鏡}')]
 suffix=old[old.index('\\clearpage\\section*{Sources}'):]
 body=[];seen=set()
 for u in audit.load():
  if u['section'] not in seen:
   sec=audit.tex_escape(u['section']);body.append('\\section*{'+sec+'}\\addcontentsline{toc}{section}{'+sec+'}');seen.add(u['section'])
  body.append(audit.unit_tex(u))
 new=prefix+'\n\n'.join(body)+'\n'+suffix
 p.write_text(new);print('Rebuilt',len(audit.load()),'units;',len(seen),'sections. Text changed:',old!=new)
if __name__=='__main__':rebuild()
