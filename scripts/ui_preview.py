"""Generate three UI style previews of the homepage (A/B/C) for comparison.

Injects an override <style> block into a copy of dist/index.html, so the real
source is untouched. Screenshots are produced separately by Edge headless.

Usage: python scripts/ui_preview.py
"""
import os

SRC = 'dist/index.html'
OUT_DIR = 'dist'

# ---------------------------------------------------------------- scheme A
# 学术纸感: 象牙白纸面 + 衬线标题 + 棕褐强调
A = """
html,body{background:#faf8f3!important;color:#2c2a26!important}
body{font-family:'Noto Serif SC',Georgia,'Songti SC','Times New Roman',serif!important}
.hero{background:linear-gradient(180deg,#f4efe2 0%,#faf8f3 100%)!important}
.hero h1{color:#2b2317!important;font-family:Georgia,'Noto Serif SC',serif!important;letter-spacing:0}
.hero h1 .logo,.hero h1 span{color:#2b2317!important}
.hero .desc{color:#6b665c!important}
.card,.track,.track-card,.track-entry,.track-nums,.quick-links a,.search-row input,.result-bar,.all-body,.note,.tab{background:#fffdf8!important;border-color:#e5ded0!important;color:#2c2a26!important}
.track{background:#fffdf8!important}
.today-card{background:linear-gradient(135deg,#fffdf8,#f7f2e6)!important;border-color:#e5ded0!important;border-left-color:#b8853f!important}
.card h3,.track h2,.track-card h2,.today-title{color:#8b4513!important}
.card p,.track p,.track-card p,.today-desc,.today-meta,.stat .label,.sub,.note{color:#6b665c!important}
.stat .num{color:#8b4513!important}
a{color:#8b4513!important}
.card:hover,.quick-links a:hover,.tab:hover{border-color:#b8853f!important;background:#fffaf0!important}
.entry-card,.track-card,.entry-card,.track .card{background:#f7f2e6!important;border-color:#e5ded0!important}
"""

# ---------------------------------------------------------------- scheme B
# 柔和暗色: 暖灰黑底 + 紫青强调 + 降对比
B = """
html,body{background:#16161a!important;color:#d8d5cf!important}
.hero{background:linear-gradient(180deg,#1d1d23 0%,#16161a 100%)!important}
.hero h1{color:#c4b5fd!important}
.hero .desc{color:#8f8c84!important}
.card,.track,.track-card,.track-entry,.track-nums,.quick-links a,.search-row input,.result-bar,.all-body,.note,.tab{background:#1f1f25!important;border-color:#2e2e37!important;color:#d8d5cf!important}
.track{background:#1f1f25!important}
.today-card{background:linear-gradient(135deg,#1f1f25,#242430)!important;border-color:#2e2e37!important;border-left-color:#7c6bd6!important}
.card h3,.track h2,.track-card h2,.today-title{color:#c4b5fd!important}
.card p,.track p,.track-card p,.today-desc,.today-meta,.stat .label,.sub,.note{color:#8f8c84!important}
.stat .num{color:#c4b5fd!important}
a{color:#a78bfa!important}
.card:hover,.quick-links a:hover,.tab:hover{border-color:#7c6bd6!important;background:#26262e!important}
.entry-card,.track-card,.entry-card,.track .card{background:#26262e!important;border-color:#2e2e37!important}
"""

# ---------------------------------------------------------------- scheme C
# 极简白: 纯白 + 黑字 + 单一蓝强调
C = """
html,body{background:#ffffff!important;color:#111111!important}
body{font-family:-apple-system,BlinkMacSystemFont,'Inter','Segoe UI',system-ui,sans-serif!important}
.hero{background:linear-gradient(180deg,#f7f7f7 0%,#ffffff 100%)!important}
.hero h1{color:#000000!important;font-weight:800!important;letter-spacing:-1.5px}
.hero .desc{color:#666666!important}
.card,.track,.track-card,.track-entry,.track-nums,.quick-links a,.search-row input,.result-bar,.all-body,.note,.tab{background:#fafafa!important;border-color:#eaeaea!important;color:#111111!important}
.track{background:#fafafa!important}
.today-card{background:linear-gradient(135deg,#fafafa,#f2f2f2)!important;border-color:#eaeaea!important;border-left-color:#2563eb!important}
.card h3,.track h2,.track-card h2,.today-title{color:#111111!important;font-weight:700!important}
.card p,.track p,.track-card p,.today-desc,.today-meta,.stat .label,.sub,.note{color:#666666!important}
.stat .num{color:#111111!important}
a{color:#2563eb!important}
.card:hover,.quick-links a:hover,.tab:hover{border-color:#111111!important;background:#f2f2f2!important}
.entry-card,.track-card,.entry-card,.track .card{background:#f2f2f2!important;border-color:#eaeaea!important}
"""

SCHEMES = {'A': A, 'B': B, 'C': C}


def main():
    html = open(SRC, encoding='utf-8').read()
    for key, css in SCHEMES.items():
        block = f'<style id="ui-preview-{key}">{css}</style>\n</head>'
        out = html.replace('</head>', block, 1)
        path = os.path.join(OUT_DIR, f'ui-{key}.html')
        open(path, 'w', encoding='utf-8').write(out)
        print(f'wrote {path}')


if __name__ == '__main__':
    main()
