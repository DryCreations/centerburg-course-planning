"""Turn a quiz.md (numbered questions, '- A. ...' options, answer-key table) into the CSV the
Centerburg Apps Script imports (first-two-weeks/_shared/pretests/apps-script/Code.gs).

Usage: python3 quiz_md_to_csv.py quiz.md out.csv META
META is a Python file defining STANDARDS = {qnum: (standard, outcome, dok)}.
The correct answer is written as option_a and answer is always A. The Form shuffles choices.
"""
import csv, re, sys, runpy

md, out, meta = sys.argv[1], sys.argv[2], sys.argv[3]
STD = runpy.run_path(meta)['STANDARDS']
s = open(md).read()
body, keypart = s.split('## Answer key')
key = dict(re.findall(r'\| (\d+) \| ([A-D]) ', keypart))
rows, warn = [], []
for block in re.split(r'\n\*\*(?=\d+\.\*\*)', body)[1:]:
    n = int(block.split('.')[0])
    qtext = re.sub(r'\s+', ' ', block.split('**', 1)[1].split('\n- ')[0]).strip()
    qtext = re.sub(r'\*\*Image:\*\*.*', '', qtext).strip()
    opts = dict(re.findall(r'^- ([A-D])\. (.*)$', block, re.M))
    c = key[str(n)]
    others = [opts[k] for k in sorted(opts) if k != c]
    if max(len(o) for o in others) < len(opts[c]):
        warn.append(n)
    std, outcome, dok = STD[n]
    ordered = [opts[c]] + others + [''] * (4 - 1 - len(others))
    rows.append([std, outcome, dok, '', '', qtext] + ordered + ['A'])
with open(out, 'w', newline='') as f:
    w = csv.writer(f, quoting=csv.QUOTE_ALL)
    w.writerow(['standard', 'outcome', 'dok', 'scenario_id', 'scenario', 'question',
                'option_a', 'option_b', 'option_c', 'option_d', 'answer'])
    w.writerows(rows)
print(f'{out}: {len(rows)} questions' + (f'; correct answer is longest on {warn}' if warn else ''))
