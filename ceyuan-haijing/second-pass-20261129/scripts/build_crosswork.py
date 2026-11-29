"""Build the required six-column comparison from personally reviewed decisions."""
import csv
import audit

names = {
    'jiuzhang': 'The Nine Chapters on the Mathematical Art',
    'shushu': 'Mathematical Treatise in Nine Sections',
    'sunzi': 'Master Sun’s Mathematical Manual',
}
rows = list(csv.DictReader((audit.ROOT/'review/crosswork_decisions.tsv').open(), delimiter='\t'))
fields = ['zh', 'this_work', 'other_work', 'rendering_there', 'ours', 'reason']
with (audit.ROOT/'TERMS_CROSSWORK.tsv').open('w', newline='') as f:
    writer = csv.DictWriter(f, fields, delimiter='\t', lineterminator='\n')
    writer.writeheader()
    for row in rows:
        writer.writerow(dict(
            zh=row['zh'],
            this_work='Sea Mirror; ceyuan-'+row['ceyuan_unit'],
            other_work=names[row['other_unit'].split('-')[0]]+'; '+row['other_unit'],
            rendering_there=row['rendering_there'], ours=row['ours'], reason=row['reason']))
print('Wrote', len(rows), 'reviewed cross-work differences.')
