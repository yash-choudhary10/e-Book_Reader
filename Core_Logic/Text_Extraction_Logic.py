import pymupdf

doc = pymupdf.open(
    "D:\Coding\e - book reader\Code\e-Book_Reader\Core Logic\s1.pdf"
)  # Open the pdf

for page in doc:  # Iterate through pages
    pix = page.get_pixmap()  # Convert pages to images
    pix.save(f"p{page.number + 1}.png")  #Save the images
