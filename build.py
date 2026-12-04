#!/usr/bin/env python3
"""將《春秋問道戰棋》合併為單一離線 HTML 檔（零外部依賴）。"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
CSS_FILES = ['css/tactics.css']
JS_FILES = [
    'data/config.js', 'data/text.js', 'data/stages.js', 'data/exam.js',
    'js/state.js', 'js/sprites.js', 'js/iso.js', 'js/teacher.js', 'js/game.js'
]

parts = [
    '<!doctype html>',
    '<!-- 《春秋問道戰棋》單一離線版：所有樣式、2.5D立體戰棋引擎與題庫均已內嵌，雙擊即玩。 -->',
    '<html lang="zh-Hant-HK"><head><meta charset="utf-8">',
    '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">',
    '<title>春秋問道戰棋 — 《論仁、論孝、論君子》中文科互動遊戲</title>',
]
for f in CSS_FILES:
    parts.append(f'<style>/* ===== {f} ===== */\n' + (ROOT / f).read_text('utf-8') + '\n</style>')
parts.append('</head><body><div id="app"></div>')
for f in JS_FILES:
    code = (ROOT / f).read_text('utf-8').replace('</script>', '<\\/script>')
    parts.append(f'<script>/* ===== {f} ===== */\n{code}\n</script>')
parts.append('</body></html>\n')

out = ROOT / '春秋問道戰棋.html'
out.write_text('\n'.join(parts), encoding='utf-8')
print(f'Built {out} ({out.stat().st_size:,} bytes)')
