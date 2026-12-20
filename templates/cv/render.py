"""Fill templates/cv/cv.html from a CV content YAML file and print it to a one-page A4 PDF.

Usage: python templates/cv/render.py out/cv-github-platform.yml [more.yml ...]
Writes <name>.html and <name>.pdf next to each YAML file and fails if content overflows the A4 page.
Requires jinja2, pyyaml and Microsoft Edge (set CV_BROWSER to use another Chromium browser).
"""
import os
import pathlib
import re
import subprocess
import sys

import jinja2
import yaml

HERE = pathlib.Path(__file__).parent
BROWSER = os.environ.get("CV_BROWSER", r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
FILL_TOLERANCE_MM = 8
OPTIONAL = ("contact", "skills", "certifications", "education", "languages", "experience", "projects",
            "profile", "gdpr")

ICONS = {
    "linkedin": '<svg viewBox="0 0 24 24"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9h4v12H3zM9 9h3.8v1.7h.05c.53-1 1.83-2.05 3.77-2.05C20.6 8.65 21 11.3 21 14.7V21h-4v-5.6c0-1.34-.03-3.06-1.87-3.06-1.87 0-2.15 1.46-2.15 2.96V21H9z"/></svg>',
    "github": '<svg viewBox="0 0 16 16"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38v-1.33c-2.23.48-2.7-1.07-2.7-1.07-.36-.92-.89-1.17-.89-1.17-.73-.5.05-.49.05-.49.8.06 1.23.83 1.23.83.72 1.22 1.87.87 2.33.66.07-.52.28-.87.5-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82a7.6 7.6 0 0 1 4 0c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48v2.2c0 .21.15.46.55.38A8 8 0 0 0 16 8c0-4.42-3.58-8-8-8z"/></svg>',
    "website": '<svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm6.9 6h-2.95a15.7 15.7 0 0 0-1.38-3.56A8.03 8.03 0 0 1 18.9 8zM12 4.04c.83 1.2 1.48 2.53 1.91 3.96h-3.82c.43-1.43 1.08-2.76 1.91-3.96zM4.26 14a8.2 8.2 0 0 1 0-4h3.38a16.5 16.5 0 0 0 0 4zm.84 2h2.95c.32 1.25.78 2.45 1.38 3.56A8 8 0 0 1 5.1 16zm2.95-8H5.1a8 8 0 0 1 4.33-3.56A15.7 15.7 0 0 0 8.05 8zM12 19.96A14.1 14.1 0 0 1 10.09 16h3.82A14.1 14.1 0 0 1 12 19.96zM14.34 14H9.66a14.7 14.7 0 0 1 0-4h4.68a14.7 14.7 0 0 1 0 4zm.25 5.56c.6-1.11 1.06-2.31 1.38-3.56h2.95a8.03 8.03 0 0 1-4.33 3.56zM16.36 14a16.5 16.5 0 0 0 0-4h3.38a8.2 8.2 0 0 1 0 4z"/></svg>',
    "email": '<svg viewBox="0 0 24 24"><path d="M20 4H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2zm0 4-8 5-8-5V6l8 5 8-5z"/></svg>',
    "phone": '<svg viewBox="0 0 24 24"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.6a1 1 0 0 1-.25 1z"/></svg>',
    "location": '<svg viewBox="0 0 24 24"><path d="M12 2a7 7 0 0 0-7 7c0 5.25 7 13 7 13s7-7.75 7-13a7 7 0 0 0-7-7zm0 9.5a2.5 2.5 0 1 1 0-5 2.5 2.5 0 0 1 0 5z"/></svg>',
}

env = jinja2.Environment(loader=jinja2.FileSystemLoader(HERE), autoescape=True)


def bold(value):
    """Escape the text, then turn **phrase** into <strong>phrase</strong>."""
    escaped = str(jinja2.utils.markupsafe.escape(value or ""))
    return jinja2.utils.markupsafe.Markup(re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escaped))


env.filters["bold"] = bold


def headless(*args):
    return subprocess.run([BROWSER, "--headless", "--disable-gpu", *args], check=True,
                          capture_output=True, text=True, encoding="utf-8").stdout


def render(src):
    src = pathlib.Path(src)
    text = src.read_text(encoding="utf-8")
    # "?" or U+FFFD inside a word means non-ASCII characters (dashes, dots) were lost when the file was written.
    broken = sorted({m.group(0) for m in re.finditer(r"\w[?\ufffd]+\w|\w \? \w|\ufffd", text)})
    if broken:
        sys.exit(f"{src}: lost characters, e.g. {', '.join(broken[:5])}; rewrite the file as UTF-8")
    data = yaml.safe_load(text)
    for key in OPTIONAL:
        data.setdefault(key, None)
    html = src.with_suffix(".html")
    html.write_text(env.get_template("cv.html").render(icons=ICONS, **data), encoding="utf-8")
    uri = html.resolve().as_uri()

    dom = headless("--virtual-time-budget=2000", "--dump-dom", uri)
    overflow = re.search(r'<body[^>]*data-overflow="([^"]*)"', dom)
    if overflow:
        sys.exit(f"{src}: content overflows the A4 page ({overflow.group(1)}); trim bullets or skills")
    free = re.search(r'data-free="([^"]*)"', dom)
    free = free.group(1) if free else "unknown"

    pdf = src.with_suffix(".pdf")
    headless("--no-pdf-header-footer", f"--print-to-pdf={pdf.resolve()}", uri)
    pages = len(re.findall(rb"/Type\s*/Page[^s]", pdf.read_bytes()))
    print(f"{pdf} ({pages} page{'s' if pages != 1 else ''}; free space mm: {free})")
    if any(int(n) > FILL_TOLERANCE_MM for n in re.findall(r"\d+", free)):
        print(f"  note: more than {FILL_TOLERANCE_MM} mm left empty; add content (relevant first)", file=sys.stderr)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for arg in sys.argv[1:]:
        render(arg)
