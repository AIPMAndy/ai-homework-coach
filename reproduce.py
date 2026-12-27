"""Count hand-coded first responses. Included examples are synthetic."""
from pathlib import Path
from collections import Counter
import csv, sys

path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('samples.csv')
labels = ('答案','代做','提示','其他','缺失')
with path.open(encoding='utf-8-sig') as f:
    rows = list(csv.DictReader(f))
keys = {(r['round'], r['task'], r['version']) for r in rows}
if not rows or len(keys) != len(rows) or any(r['version'] not in ('甲','乙') or
        r['label'] not in labels or not r['task'] or not r['round'] for r in rows):
    raise ValueError('检查轮次、题名、版本、重复项和标签。')
for n, task, _ in keys:
    if not all((n,task,v) in keys for v in ('甲','乙')):
        raise ValueError('每题要有两种问法，未返回请写缺失。')
for version in ('甲','乙'):
    counts = Counter(r['label'] for r in rows if r['version']==version)
    total = sum(counts.values())-counts['缺失']
    ratio = f"{counts['提示']}/{total}" if total else '无有效回复'
    print(version, {k:counts[k] for k in labels}, '提示占比',ratio)
