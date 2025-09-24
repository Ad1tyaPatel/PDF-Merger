
from pypdf import PdfWriter

# List of PDF file paths to merge
merger = PdfWriter()
pdfs = []
n = int(input("Enter number of pdfs you want to merge: "))
for i in range(0,n):
    name = input(f"Enter the name of {i+1} pdf: ")
    pdfs.append(name)
    
output_filename = "combined.pdf"


for pdf in pdfs:
    merger.append(pdf)

merger.write("merged-pdf.pdf")
merger.close()