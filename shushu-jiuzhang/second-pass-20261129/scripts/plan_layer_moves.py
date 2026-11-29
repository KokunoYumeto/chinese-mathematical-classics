"""Plan exact layer moves for explicitly selected, already-read passages.

This script makes no semantic decisions and writes no edition or ledger files.
It returns exact edits for second_reading.py to apply and record atomically.
"""
from pathlib import Path
import csv
import json
import sys

root = Path(__file__).resolve().parents[1]
request = json.load(sys.stdin)
units = {u['id']: u for u in map(json.loads, (root/'edition/units.jsonl').open())}
edits = []
for uid in request.get('units', []):
    text = units[uid]['en']
    assert text.startswith('[Siku editors:'), uid
    depth = 0
    end = None
    for i, char in enumerate(text):
        depth += (char == '[') - (char == ']')
        if depth == 0:
            end = i + 1
            break
    assert end is not None, uid
    main = text[:end]
    notes = []
    position = 0
    while True:
        start = main.find("[Translator's note:", position)
        if start < 0:
            break
        depth = 0
        for j in range(start, len(main)):
            depth += (main[j] == '[') - (main[j] == ']')
            if depth == 0:
                break
        assert depth == 0, uid
        notes.append(main[start:j+1])
        position = j + 1
    for note in notes:
        old = ' ' + note
        assert main.count(old) == 1, (uid, note)
        edits.append(dict(unit=uid, old=old, new='', layer="translator's note",
                          kind='layer', reason='Move this translator explanation outside the enclosing Siku commentary bracket.',
                          evidence='Our note has no source-layer counterpart; this selected passage belongs to the Siku commentary.'))
        main = main.replace(old, '', 1)
    if notes:
        anchor = main[-160:]
        assert main.count(anchor) == 1, uid
        edits.append(dict(unit=uid, old=anchor, new=anchor+' '+' '.join(notes),
                          layer="translator's note", kind='layer',
                          reason='Restore the extracted translator explanations after the closed Siku passage, preserving their order and wording.',
                          evidence='The Chinese editorial passage and our explanations are separate layers.'))

rows = list(csv.DictReader((root/'CORRECTIONS.tsv').open(), delimiter='\t'))
extras = []
main_changes = []
def separate_notes(text):
    notes = []
    clean = text
    while "[Translator's note:" in clean:
        start = clean.index("[Translator's note:")
        depth = 0
        for end in range(start, len(clean)):
            depth += (clean[end] == '[') - (clean[end] == ']')
            if depth == 0:
                break
        assert depth == 0
        note = clean[start:end+1]
        notes.append(note)
        left = start-1 if start > 0 and clean[start-1] == ' ' else start
        clean = clean[:left] + clean[end+1:]
    return clean, notes

for selection in request.get('splits', []):
    number = selection['row']
    row = rows[number-1]
    old_main, old_notes = separate_notes(row['old'])
    new_main, new_notes = separate_notes(row['new'])
    assert new_notes or old_notes, number
    main_changes.append(dict(row=number, old=old_main, new=new_main))
    for index in range(max(len(old_notes), len(new_notes))):
        old_note = old_notes[index] if index < len(old_notes) else ''
        new_note = new_notes[index] if index < len(new_notes) else ''
        if old_note == new_note:
            continue
        extras.append(dict(unit=row['unit'], old=old_note, new=new_note,
                       layer="translator's note", kind=selection['kind'],
                       reason=f'Separate the explanatory note from the source-layer wording in correction row {number}.',
                       evidence=row['evidence']))
print(json.dumps(dict(edits=edits, extra_rows=extras, main_changes=main_changes), ensure_ascii=False))
