#!/usr/bin/env python3
# md2pdf.py
import sys
import os
from markdown import markdown
from xhtml2pdf import pisa

BASE_CSS = """
body { font-family: DejaVu Sans, Arial, sans-serif; font-size: 12pt; margin: 2cm; line-height: 1.4; color: #111; }
h1 { font-size: 20pt; margin-top: 0.6em; }
h2 { font-size: 16pt; margin-top: 0.5em; }
pre, code { background: #f6f8fa; padding: 6px; border-radius: 4px; font-family: monospace; }
img { max-width: 100%; height: auto; }
table { border-collapse: collapse; }
table, th, td { border: 1px solid #bbb; padding: 6px; }
"""

HTML_TEMPLATE = """<!doctype html>
<html>
<head>
<meta charset="utf-8"/>
<style>{css}</style>
</head>
<body>
{body}
</body>
</html>
"""

def md_to_html(md_text):
    # active quelques extensions utiles
    html = markdown(md_text, extensions=['extra', 'codehilite', 'tables', 'toc'])
    return html

def html_to_pdf(source_html, output_filename):
    with open(output_filename, "wb") as result_file:
        pisa_status = pisa.CreatePDF(source_html, dest=result_file)
    return pisa_status.err

def main():
    if len(sys.argv) < 3:
        print("Usage: python md2pdf.py input.md output.pdf")
        sys.exit(1)

    md_path = sys.argv[1]
    out_pdf = sys.argv[2]

    if not os.path.isfile(md_path):
        print(f"Fichier introuvable: {md_path}")
        sys.exit(1)

    with open(md_path, "r", encoding="utf-8") as f:
        md_text = f.read()

    html_body = md_to_html(md_text)
    full_html = HTML_TEMPLATE.format(css=BASE_CSS, body=html_body)

    err = html_to_pdf(full_html, out_pdf)
    if err:
        print("Erreur lors de la génération du PDF.")
        sys.exit(2)
    else:
        print(f"PDF généré avec succès: {out_pdf}")

if __name__ == "__main__":
    main()
