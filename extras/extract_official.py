import os
from pypdf import PdfReader

pdf_path = "EU-AI-Act.pdf"
reader = PdfReader(pdf_path)

# Article 10 is on page 57 (index 56)
# Article 13 is on page 59 (index 58)

print(f"--- Extracting from {pdf_path} ---")

# Extraction for Article 10
art_10_text = reader.pages[56].extract_text() + "\n" + reader.pages[57].extract_text()
with open("policies/raw/article_10_official.md", "w", encoding="utf-8") as f:
    f.write(art_10_text)

# Extraction for Article 13
art_13_text = reader.pages[58].extract_text() + "\n" + reader.pages[59].extract_text()
with open("policies/raw/article_13_official.md", "w", encoding="utf-8") as f:
    f.write(art_13_text)

print("[SUCCESS] Official articles saved to policies/raw/")
