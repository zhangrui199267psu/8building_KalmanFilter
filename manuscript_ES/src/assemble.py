"""Assemble the Engineering Structures version (part1.md, part2.md) from the condensed
templates in src/ and the equations, figures and table blocks of the full version."""
import re
from pathlib import Path
H = Path(__file__).resolve().parent.parent
FULL = H.parent / "manuscript"
src = (FULL / "part1.md").read_text() + "\n" + (FULL / "part2.md").read_text()
lines = src.split("\n")
eq = {int(m.group(1)): l for l in lines if l.startswith("$$") for m in [re.search(r"\((\d+)\)\$\$\s*$", l)] if m}
fig = {int(m.group(1)): l for l in lines for m in [re.match(r"^!\[Figure (\d+)\. ", l)] if m}
def tab(old, new):
    i = next(k for k, l in enumerate(lines) if l.startswith(f"Table {old}. "))
    j = i + 2; blk = []
    while j < len(lines) and lines[j].strip(): blk.append(lines[j]); j += 1
    return re.sub(r"^Table \d+\.", f"Table {new}.", lines[i]) + "\n\n" + "\n".join(blk)
head = src[:src.index("# Abstract")]
def fill(t):
    t = re.sub(r"\{\{EQ (\d+)\}\}", lambda m: eq[int(m.group(1))], t)
    t = re.sub(r"\{\{FIG (\d+) (\d+)\}\}", lambda m: re.sub(r"^!\[Figure \d+\.", f"![Figure {m.group(2)}.", fig[int(m.group(1))]), t)
    t = re.sub(r"\{\{TAB (\d+) (\d+)\}\}", lambda m: tab(m.group(1), m.group(2)), t)
    t = re.sub(r"\{\{TABCAP (\d+) (\d+)\}\}", lambda m: tab(m.group(1), m.group(2)).split("\n")[0], t)
    assert "{{" not in t, t[t.index("{{"):t.index("{{") + 40]
    return t
(H / "part1.md").write_text(head + fill((H / "src/es_part1.md").read_text()))
(H / "part2.md").write_text(fill((H / "src/es_part2.md").read_text()))
print("assembled")
