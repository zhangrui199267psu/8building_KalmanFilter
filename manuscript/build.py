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
    "beck": "Beck JL, Katafygiotis LS. Updating models and their uncertainties. I: Bayesian statistical framework. *Journal of Engineering Mechanics.* 1998, 124(4): 455-461.",
})
src = "\n".join(open(H / f, encoding="utf8").read() for f in ["part1.md", "part2.md", "part3.md"])
subprocess.run([sys.executable, str(H / "gen_tables.py")], check=True, capture_output=True)
for k, v in json.load(open(H / "build_tables.json", encoding="utf8")).items():
    src = src.replace(k, v)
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
refs = "\n\n".join(f"[{i + 1}] {DB[k]}" for i, k in enumerate(order))
body = body.replace("<!--REFERENCES-->", refs)
(H / "build").mkdir(exist_ok=True)
open(H / "build" / "manuscript_numbered.md", "w", encoding="utf8").write(body)
out = H / "Main_Document_v2.docx"
subprocess.run(["pandoc", str(H / "build" / "manuscript_numbered.md"), "-o", str(out),
                "--resource-path", str(H) + ":" + str(H.parent / "analysis"),
                "--reference-doc", str(H / "reference.docx")], check=True)
print("wrote", out, "with", len(order), "references")
