"""Assemble MSSP submission files: separate artwork files named Figure_N in manuscript order,
plus the manuscript and highlights.  python export_submission.py -> submission/"""
import re, shutil
from pathlib import Path
from PIL import Image
H = Path(__file__).parent
OUT = H / "submission"; OUT.mkdir(exist_ok=True)
for f in OUT.glob("Figure_*"):
    f.unlink()
md = open(H / "build" / "manuscript_numbered.md", encoding="utf8").read()
figs = re.findall(r"!\[Figure (\d+)\..*?\]\(((?:media|figures)/[^)]+)\)", md)
report = []
for num, path in figs:
    src = (H / path) if (H / path).exists() else (H.parent / "analysis" / path)
    if src.suffix == ".png" and src.with_suffix(".pdf").exists() and src.parent.name == "media":   # vector drawing
        shutil.copy(src.with_suffix(".pdf"), OUT / f"Figure_{num}.pdf")
        report.append(f"Figure {num}: vector PDF (from original EMF drawing)  <- {src.with_suffix('.pdf').name}")
        continue
    if src.suffix == ".png" and src.with_suffix(".pdf").exists():           # data figure: vector + raster
        shutil.copy(src.with_suffix(".pdf"), OUT / f"Figure_{num}.pdf")
        shutil.copy(src, OUT / f"Figure_{num}.png")
        w, h = Image.open(src).size
        report.append(f"Figure {num}: vector PDF + PNG ({w}x{h} px)  <- {src.name}")
    else:                                                                   # photograph / drawing
        dst = OUT / f"Figure_{num}{src.suffix.lower()}"
        shutil.copy(src, dst)
        w, h = Image.open(src).size
        flag = "" if w >= 2244 else "  [below 2244 px full-page width for photographs; supply original]"
        report.append(f"Figure {num}: {src.suffix} ({w}x{h} px){flag}  <- {src.name}")
for f in ["Main_Document_v5.docx", "Supplementary_Material.docx", "Highlights.docx", "Cover_Letter.docx"]:
    shutil.copy(H / f, OUT / f)
for ext in ("png", "pdf"):
    shutil.copy(H.parent / "analysis" / "figures" / f"graphical_abstract.{ext}", OUT / f"Graphical_Abstract.{ext}")
open(OUT / "artwork_report.txt", "w").write("\n".join(report) + "\n")
print("\n".join(report))
