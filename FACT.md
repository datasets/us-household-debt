# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
d={r['quarter']:r for r in csv.DictReader(open('data/debt-by-type.csv'))}
q={r['quarter']:r for r in csv.DictReader(open('data/delinquency-90-plus-by-type.csv'))}
print({k:q['2026-Q3'][k] for k in ('auto_loan','credit_card','mortgage','student_loan')}, q['2019-Q4']['auto_loan'], q['2019-Q4']['credit_card'])
print('auto max', max(q.values(), key=lambda r: float(r['auto_loan']))['quarter'], 'cc max', max(q.values(), key=lambda r: float(r['credit_card']))['quarter'], 'mortgage 2010-Q1', q['2010-Q1']['mortgage'])
print({k:(d['2003-Q1'][k], d['2026-Q3'][k]) for k in ('student_loan','credit_card','auto_loan','total')}, 'peak to 2009', max(float(r['total']) for k,r in d.items() if k<'2010'))
print('student > card since', min(k for k,r in d.items() if float(r['student_loan'])>float(r['credit_card'])))
PY
```

Expected: 2026-Q3 auto 5.66 (series max), credit card 12.9 (max 13.74 in 2010-Q2), mortgage 1.13 (8.89 in 2010-Q1), student 10.92; 2019-Q4 auto 4.94, card 8.36. Student 0.2407 -> 1.6557 trillion (6.9x, "nearly sevenfold"), credit card 1.285, auto 1.734, total 7.2313 -> 19.1047 (2.6x, "two and a half times"), pre-2010 peak 12.6754 (2008-Q3). Student debt above credit card debt in every quarter from 2010-Q2.
