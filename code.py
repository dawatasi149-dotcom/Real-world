import hashlib
import pymupdf


# Compare two PDF files

# Get the SHA-256 hash of a file
def file_hash(filename):
    sha256 = hashlib.sha256()
    with open(filename, "rb") as file:
        for chunk in iter(lambda: file.read(8192), b""):
            sha256.update(chunk)
    return sha256.hexdigest()


# Extract the text from all pages of a PDF
def extract_text(filename):
    with pymupdf.open(filename) as document:
        return "\n".join(page.get_text() for page in document)


# Compare two PDF files and return the result
def compare_pdfs(pdf1, pdf2):
    if file_hash(pdf1) == file_hash(pdf2):
        return "PDFs are exactly the same"

    text1 = extract_text(pdf1)
    text2 = extract_text(pdf2)

    if not text1.strip() and not text2.strip():
        return "Files differ, but no text was found to compare (scanned PDFs?)"

    if text1 == text2:
        return "Files differ, but the extracted text is the same"

    return "Files differ, and so does the extracted text"


try:
    print(compare_pdfs("file1.pdf", "file2.pdf"))
except FileNotFoundError as error:
    print(f"File not found: {error}")