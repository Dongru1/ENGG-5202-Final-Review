import fitz
import os
import sys

lecture_dir = "lectures"
output_dir = "extracted"
os.makedirs(output_dir, exist_ok=True)

files = sorted([f for f in os.listdir(lecture_dir) if f.endswith(".pdf")])
for f in files:
    path = os.path.join(lecture_dir, f)
    out_path = os.path.join(output_dir, f.replace(".pdf", ".txt"))
    try:
        doc = fitz.open(path)
        text = ""
        for page in doc:
            text += page.get_text() + "\n---PAGE---\n"
        with open(out_path, "w", encoding="utf-8") as fout:
            fout.write(text)
        print(f"OK: {f} -> {out_path} ({len(text)} chars)")
    except Exception as e:
        print(f"ERROR: {f}: {e}", file=sys.stderr)
