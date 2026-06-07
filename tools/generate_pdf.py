#!/usr/bin/env python3
"""
Social Protocol Stack - PDF Generator
Converts the HTML documentation into clean, printable PDFs.

Dependencies:
pip install playwright
playwright install chromium
"""

import asyncio
import os
import sys

try:
    from playwright.async_api import async_playwright
except ImportError:
    print("[!] Missing dependency: playwright")
    print("Please install it by running: pip install playwright && playwright install chromium")
    sys.exit(1)

async def generate_pdf(html_file, pdf_file):
    print(f"[SYS] Processing {html_file}...")
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        
        # Use absolute path for local files to resolve properly
        file_path = f"file:///{os.path.abspath(html_file).replace(os.sep, '/')}"
        await page.goto(file_path)
        
        # Inject CSS to hide web-only elements (nav bar, progress bar) for a clean print
        await page.add_style_tag(content="""
            @media print {
                .nav, .progress-bar { display: none !important; }
                .page { padding: 0 !important; margin: 0 !important; max-width: 100% !important; }
                body { background: white !important; }
                .section { page-break-inside: avoid; }
            }
        """)
        
        # Generate the PDF
        await page.pdf(
            path=pdf_file,
            format="A4",
            print_background=True,
            margin={"top": "0.8in", "bottom": "0.8in", "left": "0.8in", "right": "0.8in"}
        )
        
        await browser.close()
        print(f"[SYS] ✅ Successfully generated {pdf_file}")

async def main():
    # Ensure we run from the root directory
    if os.path.basename(os.getcwd()) == "tools":
        os.chdir("..")
        
    docs = [
        ("protocol_stack_paper.html", "Protocol_Stack_Paper.pdf"),
        ("high_bandwidth_survival_guide.html", "High_Bandwidth_Survival_Guide.pdf")
    ]
    
    for html_file, pdf_file in docs:
        if os.path.exists(html_file):
            await generate_pdf(html_file, pdf_file)
        else:
            print(f"[!] Warning: Could not find {html_file}")

if __name__ == "__main__":
    print("==================================================")
    print(" SOCIAL PROTOCOL STACK - PDF GENERATOR")
    print("==================================================\n")
    asyncio.run(main())