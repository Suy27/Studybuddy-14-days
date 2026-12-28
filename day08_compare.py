import time
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader, TextLoader, WebBaseLoader
from studybuddy.chains import summarise_map_reduce, summarise_stuff

data_dir = Path("data")

pdf_files = sorted(data_dir.glob("*.pdf"))       # Update to your PDF filename
txt_files = sorted(list(data_dir.glob("*.txt")) + list(data_dir.glob("*.md")))

if not pdf_files:
    raise FileNotFoundError("No .pdf file found in data/.")
if not txt_files:
    raise FileNotFoundError("No .txt or .md file found in data/.")

PDF_PATH = str(pdf_files[0])  # Use the first PDF file found
TXT_PATH = str(txt_files[0])  # Use the first text/Markdown file found
WEB_URL = "https://en.wikipedia.org/wiki/Large_language_model"

# 1. Load all three sources
pdf_docs = PyPDFLoader(PDF_PATH).load()
txt_docs = TextLoader(TXT_PATH, encoding="utf-8").load()
web_docs = WebBaseLoader(WEB_URL).load()

print("=== DOCUMENT COUNTS & METADATA ===")
print(f"PDF ({PDF_PATH}): {len(pdf_docs)} doc(s) | metadata[0]: {pdf_docs[0].metadata}")
print(f"TXT ({TXT_PATH}): {len(txt_docs)} doc(s) | metadata[0]: {txt_docs[0].metadata}")
print(f"WEB ({WEB_URL}): {len(web_docs)} doc(s) | metadata[0]: {web_docs[0].metadata}")

# 2. Stuff summary on the web page
print("\n=== STUFF SUMMARY (Web Page) ===")
start = time.time()
stuff_result = summarise_stuff(web_docs[0].page_content, max_chars=8000)
stuff_time = time.time() - start
print(f"Time: {stuff_time:.2f}s\n{stuff_result}")

# 3. Map-reduce summary on the PDF
print("\n=== MAP-REDUCE SUMMARY (PDF) ===")
start = time.time()
mr_result = summarise_map_reduce(pdf_docs)
mr_time = time.time() - start
print(f"Time: {mr_time:.2f}s\n{mr_result}")
