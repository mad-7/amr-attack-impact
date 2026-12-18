import re, pathlib
root = pathlib.Path("../..")
src = ""
for f in ["docs/h1/results_summary.md", "docs/h1/results_tables.md", "docs/h1/sensitivity_scoring.txt", "docs/h1/sensitivity_factors.txt",
          "docs/h1/method_section_draft.md", "docs/literature/gong2025_comparison.md", "docs/literature/systematic_search.md"]:
    src += (root / f).read_text(encoding="utf-8", errors="ignore") + "\n"
src += "".join(p.read_text(encoding="utf-8") for p in pathlib.Path("../long_version/sections").glob("*.md"))
tex = pathlib.Path("main.tex").read_text(encoding="utf-8")
body = tex.split("\\begin{document}")[1]
body = re.sub(r"\\(cite|label|ref|includegraphics)(\[[^\]]*\])?\{[^}]*\}", "", body)
nums = set(re.findall(r"\d[\d,]*\.\d+|\d{3,}[\d,]*", body))
missing = sorted(n for n in nums if n.replace(",", "") not in src.replace(",", ""))
print(len(nums), "numbers checked; not found in sources:", missing)
