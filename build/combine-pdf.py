# Merge all module PDFs in dist/ into one course book with a bookmark per module.
# Usage: python build/combine-pdf.py   (writes dist/AI-from-Scratch-Complete-Course.pdf)
import glob, os, re
from pypdf import PdfReader, PdfWriter

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
titles = {}
for line in open(os.path.join(root, "README.md"), encoding="utf-8"):
    m = re.match(r"\| (\d+) \| (.+?) \| \[dist/(.+?\.pdf)\]", line)
    if m:
        titles[m.group(3)] = f"Module {m.group(1)} · {m.group(2)}"

w = PdfWriter()
for path in sorted(glob.glob(os.path.join(root, "dist", "Module-*.pdf"))):
    name = os.path.basename(path)
    start = len(w.pages)
    w.append(PdfReader(path))
    w.add_outline_item(titles.get(name, name), start)
w.add_metadata({"/Title": "AI from Scratch: From Zero to Hero (complete course)"})
out = os.path.join(root, "dist", "AI-from-Scratch-Complete-Course.pdf")
with open(out, "wb") as f:
    w.write(f)
print(out, len(w.pages), "pages")
