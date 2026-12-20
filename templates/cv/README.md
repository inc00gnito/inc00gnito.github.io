# CV template

A one-page A4 CV layout (two columns, dark navy) that is filled from a small YAML file and printed to PDF.

- `cv.html` - the Jinja2 template; colors and sizes are CSS variables at the top.
- `example.yml` - every supported field, with placeholder text.
- `render.py` - fills the template and prints a PDF with headless Microsoft Edge (set `CV_BROWSER` for another Chromium browser).

```powershell
Copy-Item templates/cv/example.yml out/cv-my-role.yml   # fill it in
python templates/cv/render.py out/cv-my-role.yml        # writes out/cv-my-role.html and .pdf
```

The page is fixed at 210 × 297 mm. If content doesn't fit, `render.py` stops with an error instead of cutting text, and the HTML preview shows a red outline. Trim bullets or skills until it fits.

Requires `pip install jinja2 pyyaml`. Content comes only from `cv-data/`; tailored CVs live in the git-ignored `out/` folder.
