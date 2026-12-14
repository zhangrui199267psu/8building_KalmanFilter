"""Build Main_Document_v2.docx from manuscript.md.
Citations are written as [@key] / [@k1;@k2]; they are numbered in order of first appearance
and the reference list is generated automatically. Requires pandoc."""
import json, re, subprocess, sys
from pathlib import Path
H = Path(__file__).parent
orig = {int(k): v for k, v in json.load(open(H / "refs_orig.json")).items()}
# corrections to the original list
orig[21] = orig[21].replace("Neats F", "Naets F")
orig[37] = orig[37].replace("Akhlaghi,", "Akhlaghi S,")
orig[27] = orig[27].replace("28(5): 2715.", "28(5): e2715.")
DB = {f"r{k}": v for k, v in orig.items()}
DB.update({
    "ljung": "Ljung L. *System Identification: Theory for the User*. 2nd ed. Upper Saddle River, NJ: Prentice Hall; 1999.",
    "clinton": "Clinton JF, Bradford SC, Heaton TH, Favela J. The observed wander of the natural frequencies in a structure. *Bulletin of the Seismological Society of America.* 2006, 96(1): 237-257.",
    "dan": "Dan M, Ishizawa Y, Tanaka S, Nakahara S, Wakayama S, Kohiyama M. Vibration characteristics change of a base-isolated building with semi-active dampers before, during, and after the 2011 Great East Japan earthquake. *Earthquakes and Structures.* 2015, 8(4): 889-913.",
    "qiu": "Qiu Y. Comparative study on the seismic performance of an energy-dissipating steel structure before and after the 2011 Great East Japan Earthquake. Master's thesis, Tongji University, Shanghai, 2013 (in Chinese).",
    "ji2011": "Ji X, Fenves GL, Kajiwara K, Nakashima M. Seismic damage detection of a full-scale shaking table test structure. *Journal of Structural Engineering.* 2011, 137(1): 14-21.",
    "ching2007": "Ching J, Chen YC. Transitional Markov chain Monte Carlo method for Bayesian model updating, model class selection, and model averaging. *Journal of Engineering Mechanics.* 2007, 133(7): 816-832.",
    "muto2008": "Muto M, Beck JL. Bayesian updating and model class selection for hysteretic structural models using stochastic simulation. *Journal of Vibration and Control.* 2008, 14(1-2): 7-34.",
    "behmanesh2015": "Behmanesh I, Moaveni B, Lombaert G, Papadimitriou C. Hierarchical Bayesian model updating for structural identification. *Mechanical Systems and Signal Processing.* 2015, 64-65: 360-376.",
    "song2019": "Song M, Moaveni B, Papadimitriou C, Stavridis A. Accounting for amplitude of excitation in model updating through a hierarchical Bayesian approach: Application to a two-story reinforced concrete building. *Mechanical Systems and Signal Processing.* 2019, 123: 68-83.",
    "simoen2013": "Simoen E, Papadimitriou C, Lombaert G. On prediction error correlation in Bayesian model updating. *Journal of Sound and Vibration.* 2013, 332(18): 4136-4152.",
    "koh1991": "Koh CG, See LM, Balendra T. Estimation of structural parameters in time domain: a substructure approach. *Earthquake Engineering & Structural Dynamics.* 1991, 20(8): 787-801.",
    "akcelyan2018": "Akcelyan S, Lignos DG, Hikino T. Adaptive numerical method algorithms for nonlinear viscous and bilinear oil damper models subjected to dynamic loading. *Soil Dynamics and Earthquake Engineering.* 2018, 113: 488-502.",
    "miyamoto2010": "Miyamoto HK, Gilani ASJ, Wada A, Ariyaratana C. Limit states and failure mechanisms of viscous dampers and the implications for large earthquakes. *Earthquake Engineering & Structural Dynamics.* 2010, 39(11): 1279-1297.",
    "scozzese2021": "Scozzese F, Gioiella L, Dall'Asta A, Ragni L, Tubaldi E. Influence of viscous dampers ultimate capacity on the seismic reliability of building structures. *Structural Safety.* 2021, 91: 102096.",
    "beck": "Beck JL, Katafygiotis LS. Updating models and their uncertainties. I: Bayesian statistical framework. *Journal of Engineering Mechanics.* 1998, 124(4): 455-461.",
})
ELS = json.load(open(H / "refs_elsevier.json", encoding="utf8"))
DB.update(ELS)
SUPP = len(sys.argv) > 1 and sys.argv[1] == "supp"
src = "\n".join(open(H / f, encoding="utf8").read() for f in (["Supplementary_Material.md"] if SUPP else ["part1.md", "part2.md", "part3.md"]))
subprocess.run([sys.executable, str(H / "gen_tables.py")], check=True, capture_output=True)
TOK = json.load(open(H / "build_tables.json", encoding="utf8"))
for k in sorted(TOK, key=len, reverse=True):
    src = src.replace(k, TOK[k])
left = sorted(set(re.findall(r"\b(?:I4|HIER)_[A-Z0-9_]+|TABLE_[A-Z]+", src)))
if left:
    print("WARNING unresolved placeholders:", left)
order = []
def cite(m):
    keys = [k.strip().lstrip("@") for k in m.group(1).split(";")]
    nums = []
    for k in keys:
        if k not in DB:
            sys.exit(f"unknown citation {k}")
        if k not in order:
            order.append(k)
        nums.append(order.index(k) + 1)
    nums = sorted(nums)
    # compress ranges
    parts, i = [], 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        parts.append(f"{nums[i]}–{nums[j]}" if j - i >= 2 else ",".join(str(x) for x in nums[i:j + 1]))
        i = j + 1
    return "[" + ",".join(parts) + "]"
body = re.sub(r"\[(@[^\]]+)\]", cite, src)


def eq_row(m):
    """Display equation -> borderless 3-column row: equation centred, number flush right."""
    x = " ".join(m.group(1).split()).replace("\\|", "\\Vert ").replace("|", "\\vert ")
    return ("\n\n| | | |\n|:---|:----------------------------------:|---:|\n| | $$" + x + "$$ | (" + m.group(2) + ") |\n\n")


body = re.sub(r"\$\$(.+?)\\qquad \(([A-IS]?\.?\d+)\)\s*\$\$", eq_row, body, flags=re.S)
refs = "\n\n".join(f"[{i + 1}] {DB[k]}" for i, k in enumerate(order))
body = body.replace("<!--REFERENCES-->", refs)
(H / "build").mkdir(exist_ok=True)
if not SUPP:
    body = re.sub(r"\{width=([\d.]+)in\}", lambda mm: "{width=%.2fin}" % (min(float(mm.group(1)), 6.3) * 0.8), body)
open(H / "build" / ("supp_numbered.md" if SUPP else "manuscript_numbered.md"), "w", encoding="utf8").write(body)
out = H / ("Supplementary_Material.docx" if SUPP else "Main_Document_v6.docx")
subprocess.run(["pandoc", str(H / "build" / ("supp_numbered.md" if SUPP else "manuscript_numbered.md")), "-o", str(out), "--columns=10",
                "--resource-path", str(H) + ":" + str(H.parent / "analysis"),
                "--reference-doc", str(H / "reference.docx")], check=True)
# equation rows: remove all table borders (direct formatting overrides the table style)
import zipfile as _zf, shutil as _sh
zin = _zf.ZipFile(out); tmpf = str(out) + ".tmp"; zout = _zf.ZipFile(tmpf, "w", _zf.ZIP_DEFLATED)
NOB = ('<w:tblBorders><w:top w:val="nil"/><w:left w:val="nil"/><w:bottom w:val="nil"/><w:right w:val="nil"/>'
       '<w:insideH w:val="nil"/><w:insideV w:val="nil"/></w:tblBorders>')
for it in zin.infolist():
    data = zin.read(it.filename)
    if it.filename == "word/document.xml":
        d = data.decode("utf8")
        def fix(mt):
            t = mt.group(0)
            if "<m:oMath" in t and len(re.findall(r"<w:gridCol ", t)) == 3 and re.search(r"<w:t[^>]*>\([A-IS]?\.?\d+\)</w:t>", t):
                t = re.sub(r"<w:tblStyle [^>]*/>", "", t, count=1)
                t = t.replace("<w:tblPr>", "<w:tblPr>" + NOB, 1)
                t = re.sub(r"<w:tcBorders>.*?</w:tcBorders>", "", t, flags=re.S)
            return t
        d = re.sub(r"<w:tbl>.*?</w:tbl>", fix, d, flags=re.S)
        if not SUPP:
            d = d.replace("<w:sectPr />", '<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1418" w:right="1418" w:bottom="1418" w:left="1418" w:header="709" w:footer="709" w:gutter="0"/></w:sectPr>')
        data = d.encode("utf8")
    if it.filename == "word/styles.xml" and not SUPP:
        # journal format: double line spacing throughout the manuscript
        d = data.decode("utf8")
        d = re.sub(r'<w:spacing ([^>]*?)w:line="\d+" w:lineRule="auto"', r'<w:spacing \1', d)
        d = re.sub(r"<w:spacing ([^>]*?)/>", r'<w:spacing \1 w:line="480" w:lineRule="auto"/>', d)
        d = re.sub(r'(<w:rPrDefault>.*?<w:sz w:val=")\d+(")', r"\g<1>24\2", d, count=1, flags=re.S)   # 12 pt
        d = re.sub(r'(<w:rPrDefault>\s*<w:rPr>\s*)<w:rFonts [^>]*/>', r'\1<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:eastAsia="Times New Roman" w:cs="Times New Roman"/>', d, count=1)
        d = re.sub(r'<w:rFonts w:asciiTheme="[^"]*"[^>]*/>', '<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/>', d)
        def setsp(d, sid, sp):
            def f(mt):
                t = re.sub(r"<w:spacing [^>]*/>", "", mt.group(0))
                if "<w:pPr>" in t:
                    return t.replace("<w:pPr>", "<w:pPr>" + sp, 1)
                return re.sub(r"(<w:name [^>]*/>)", r"\1<w:pPr>" + sp + "</w:pPr>", t, count=1)
            return re.sub(r'<w:style [^>]*w:styleId="' + sid + r'".*?</w:style>', f, d, count=1, flags=re.S)
        for sid in ("Compact", "TableCaption", "ImageCaption", "Caption", "CaptionedFigure", "Figure"):
            d = setsp(d, sid, '<w:spacing w:before="60" w:after="120" w:line="240" w:lineRule="auto"/>')
        for sid in ("BodyText", "FirstParagraph"):
            d = setsp(d, sid, '<w:spacing w:before="0" w:after="0" w:line="480" w:lineRule="exact"/>')   # 24 pt = double of 12 pt
        d = d.replace('<w:spacing w:after="200"  w:line="480"', '<w:spacing w:after="0"  w:line="480"')
        d = re.sub(r'(w:styleId="(?:Abstract|AbstractTitle)".*?<w:sz w:val=")\d+(")', r"\g<1>24\2", d, flags=re.S)
        data = d.encode("utf8")
    zout.writestr(it, data)
zout.close(); zin.close(); _sh.move(tmpf, out)
print("wrote", out, "with", len(order), "references")
