#!/usr/bin/env python3
"""Add the records listed in HASHES.json but missing from a lean-reader index page.

Existing rows are kept as they are. Missing .md records are grouped by path prefix (GROUPS, first match wins),
each group gets a Turkish table section at the end of the TR pane and a line in the English "What is here" list,
and the record count in both languages is set to the number of records in HASHES.json.

Usage: python tools/lean_index_fill.py lean-reader/kisa   (or lean-reader)
"""
import json
import re
import sys
from pathlib import Path

GROUPS = [
    ('rehber/', 'Okuma rehberleri (Türkçe ve İngilizce)', 'Reading guides (Turkish and English)'),
    ('okuyucu-rehber-', 'Rehber okuyucu turları', 'Guide reader rounds'),
    ('okuyucu-simulasyonu/rehber-', 'Rehber okuyucu turları', 'Guide reader rounds'),
    ('karsilastirma/rehber-v3/', 'Rehber turu v3 (zor görevler, ayrı puanlayıcı)', 'Guide round v3 (harder tasks, separate grader)'),
    ('moduller/', 'Kaynak notları', 'Source notes'),
    ('matematik/tahmin-', 'Tahmin turları', 'Prediction rounds'),
    ('matematik/acik-uclu-', 'Açık uçlu tur ve üç puanlama yöntemi', 'Open-ended round and three scoring methods'),
    ('matematik/metin-karsilastirma-', 'Metin sürümlerinin karşılaştırması', 'Comparison of text versions'),
    ('matematik/ogeler/', 'Öğe kapsamı', 'Element coverage'),
    ('matematik/ispatlar/', 'İspat gövdesi çevirileri', 'Proof-body translations'),
    ('matematik/', 'Matematik metni ve testleri', 'Mathematics text and tests'),
]
ROW = ('<tr><td><a href="{html}">{title}</a><br><code>{path}</code></td><td><code>{h}</code></td></tr>')
HEAD = ('<div class="tablewrap"><table class="prose"><colgroup><col style="width:62%"><col></colgroup><thead><tr>'
        '<th>Kayıt</th><th>Özgün dosyanın SHA-256 (ilk 12)</th></tr></thead><tbody>')


def title_of(page):
    m = re.search(r'^title:\s*"(.*)"\s*$', page.read_text(encoding='utf-8'), re.M)
    return m.group(1) if m else page.stem


def main(base):
    base = Path(base)
    idx = base / 'index.md'
    text = idx.read_text(encoding='utf-8')
    hashes = json.loads((base / 'HASHES.json').read_text(encoding='utf-8'))
    listed = set(re.findall(r'<code>([^<]+\.(?:md|json))</code>', text))
    missing = [p for p in hashes if p.endswith('.md') and p not in listed]
    groups = {}
    for p in missing:
        g = next(((tr, en) for pre, tr, en in GROUPS if p.startswith(pre)), ('Diğer kayıtlar', 'Other records'))
        groups.setdefault(g, []).append(p)
    tr_sections, en_items = [], []
    for (tr, en), paths in groups.items():
        rows = [ROW.format(html=p[:-3] + '.html', title=title_of(base / p), path=p,
                           h=hashes[p]['original_sha256'][:12]) for p in paths]
        tr_sections.append(f'<h2>{tr}</h2>\n{HEAD}\n' + '\n'.join(rows) + '\n</tbody></table></div>')
        en_items.append(f'    <li><strong>{en}</strong>: {len(paths)} record{"s" if len(paths) != 1 else ""}</li>')
    total = len(hashes)
    tr_start = text.index('<div id="pane-tr"')
    en, tr = text[:tr_start], text[tr_start:]
    end = tr.rindex('</div></section>')
    tr = tr[:end] + '\n'.join(tr_sections) + '\n' + tr[end:]
    ul_end = en.index('</ul>', en.index('What is here'))
    en = en[:ul_end] + '\n'.join(en_items) + '\n  ' + en[ul_end:]
    out = en + tr
    out = re.sub(r'<p class="canon">\d+ records', f'<p class="canon">{total} records', out)
    out = re.sub(r'<p class="canon">\d+ kayıt', f'<p class="canon">{total} kayıt', out)
    idx.write_text(out, encoding='utf-8', newline='\n')
    print(f'{base}: {len(missing)} eklendi, {len(groups)} grup, toplam {total}')


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
