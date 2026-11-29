"""Record an actually completed visual inspection; performs no image assessment."""
import argparse
import csv
import audit

p=argparse.ArgumentParser();p.add_argument('pages',nargs='+');p.add_argument('--finding',required=True);args=p.parse_args()
path=audit.ROOT/'review/PDF_VISUAL_REVIEW.tsv'
with path.open() as f:rows=list(csv.DictReader(f,delimiter='\t'))
wanted={'rare-character contact sheet' if x=='rare' else x for x in args.pages}
assert wanted.issubset({r['pdf_page'] for r in rows})
for r in rows:
 if r['pdf_page'] in wanted:
  assert r['status']=='pending',r['pdf_page']
  r.update(status='visually inspected; pass',findings=args.finding,date_utc=audit.now())
with path.open('w',newline='') as f:
 w=csv.DictWriter(f,rows[0].keys(),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
with (audit.ROOT/'progress.log').open('a') as f:f.write('PDF visual review pages '+','.join(args.pages)+' done '+audit.now()+'\n')
print('Recorded pages',','.join(args.pages),'— remaining',sum(r['status']=='pending' for r in rows))
