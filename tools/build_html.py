#!/usr/bin/env python3
"""
Social Protocol Stack - HTML Generator
Converts Markdown documentation into styled static HTML files.

Dependencies:
pip install markdown
"""

import os
import sys

try:
    import markdown
except ImportError:
    print("[!] Missing dependency: markdown")
    print("Please install it by running: pip install markdown")
    sys.exit(1)

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;1,400&family=IBM+Plex+Mono:wght@400;500&family=Karla:wght@400;500&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0;padding:0}
:root{
  --ink:#1a1816;--ink2:#4a4845;--ink3:#8a8680;
  --paper:#fdfcf9;--paper2:#f5f3ee;--paper3:#ebe8e0;
  --accent:#c84b2e;--green:#2e6e2e;
  --rule:#d4cfc4;
  --mono:'IBM Plex Mono',monospace;
  --serif:'Playfair Display',Georgia,serif;
  --sans:'Karla','Helvetica Neue',sans-serif;
}
@media(prefers-color-scheme:dark){
  :root{
    --ink:#f0ede8;--ink2:#b8b4ad;--ink3:#7a7875;
    --paper:#18181a;--paper2:#22211f;--paper3:#2c2b28;
    --accent:#e0694a;--rule:#38362f;
  }
}
body{background:var(--paper);color:var(--ink);font-family:var(--sans);font-size:17px;line-height:1.75;}
.page{max-width:760px;margin:0 auto;padding:3rem 2rem 6rem;}
@media(max-width:600px){.page{padding:2rem 1.25rem 4rem;}}
h1, h2, h3, h4, h5 {font-family:var(--serif);color:var(--ink);font-weight:600;margin:2rem 0 1rem;}
h1 {font-size:2.5rem;font-weight:400;border-bottom:1px solid var(--rule);padding-bottom:1rem;margin-top:0;}
h2 {font-size:1.65rem;border-bottom:1px solid var(--rule);padding-bottom:0.5rem;}
p, li {color:var(--ink2);margin-bottom:1.1rem;font-size:16px;}
ul, ol {padding-left:1.5rem;margin-bottom:1.5rem;}
blockquote {background:var(--paper2);border-left:3px solid var(--accent);padding:1.25rem 1.5rem;margin-bottom:1.5rem;border-radius:0 6px 6px 0;font-style:italic;}
blockquote p {margin-bottom:0.5rem;}
blockquote p:last-child {margin-bottom:0;}
table {width:100%;border-collapse:collapse;font-size:13.5px;margin:1.5rem 0;}
th {font-family:var(--mono);font-size:10px;letter-spacing:0.08em;color:var(--ink3);padding:7px 10px;border-bottom:2px solid var(--rule);text-align:left;text-transform:uppercase;}
td {padding:9px 10px;border-bottom:1px solid var(--rule);color:var(--ink2);vertical-align:top;}
code {font-family:var(--mono);font-size:13px;background:var(--paper3);padding:0.2rem 0.4rem;border-radius:3px;}
pre {background:var(--paper2);padding:1rem;border-radius:6px;overflow-x:auto;border:1px solid var(--rule);margin-bottom:1.5rem;}
pre code {background:none;padding:0;}
hr {border:none;border-top:1px dashed var(--rule);margin:2.5rem 0;}
strong {color:var(--ink);font-weight:600;}
</style>
</head>
<body>
<div class="page">
{content}
</div>
</body>
</html>
"""

def build_html():
    # Ensure we run from the root directory
    if os.path.basename(os.getcwd()) == "tools":
        os.chdir("..")

    # Markdown files to convert
    documents = [
        ("protocol_stack_paper.md", "protocol_stack_paper.html", "Social Protocol Stack"),
        ("high_bandwidth_survival_guide.md", "high_bandwidth_survival_guide.html", "High-Bandwidth Survival Guide")
    ]

    md = markdown.Markdown(extensions=['tables', 'fenced_code'])

    for md_file, html_file, title in documents:
        if os.path.exists(md_file):
            print(f"[SYS] Converting {md_file} -> {html_file}...")
            with open(md_file, "r", encoding="utf-8") as f:
                html_content = md.convert(f.read())
            
            full_html = HTML_TEMPLATE.format(title=title, content=html_content)
            with open(html_file, "w", encoding="utf-8") as f:
                f.write(full_html)
            print(f"[SYS] ✅ Successfully generated {html_file}")

if __name__ == "__main__":
    build_html()