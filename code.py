import hashlib
import pymupdf

#helps to compare two pdf file 

#converts pdf into hash code
def file_hash(filename):
    sha256=hashlib.sha256()
    with open(filename,"rb") as file :
        for chunk in iter(lambda:file.read(8192),b""):
            sha256.update(chunk)
    return sha256.hexdigest()

#open pdf folder and join two page without space 
def exact_same(filename):
    with pymupdf.open(filename) as document:
        return "\n".join(page.get_text() for page in document)

#compare two pdf file and give its result 
def com_pdf(pdf1,pdf2):
  if file_hash(pdf1)==file_hash(pdf2):
      return "pdf is exactly same"
  
  if exact_same(pdf1)==exact_same(pdf2):
     return "both pdf are different but both contain same text "
  return "both pdf are completely differnt"

print(com_pdf("file1.pdf","file2.pdf"))
  


