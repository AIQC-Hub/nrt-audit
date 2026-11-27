"""Post-render step: Quarto titles each page "<page>", an en dash (U+2013), "<site>".
Write a vertical bar instead, in every page of the rendered site."""
import os
import pathlib
import re

site = pathlib.Path(os.environ.get("QUARTO_PROJECT_OUTPUT_DIR", "_site"))
for page in site.rglob("*.html"):
    html = page.read_text(encoding="utf-8")
    new = re.sub(r"(<title>[^<]*?) \u2013 ", r"\1 | ", html, count=1)
    if new != html:
        page.write_text(new, encoding="utf-8")
