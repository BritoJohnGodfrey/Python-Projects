from pypdf import PdfReader, PdfWriter

def merge_pdf():
    pdf1 = input("Enter first PDF: ")
    pdf2 = input("Enter second PDF: ")

    writer = PdfWriter()

    for pdf in [pdf1, pdf2]:
        reader = PdfReader(pdf)

        for page in reader.pages:
            writer.add_page(page)

    output = "merged.pdf"

    with open(output, "wb") as file:
        writer.write(file)

    print("Merged PDF saved as", output)


def split_pdf():
    pdf = input("Enter PDF file: ")

    reader = PdfReader(pdf)

    for i, page in enumerate(reader.pages):
        writer = PdfWriter()
        writer.add_page(page)

        filename = f"page_{i+1}.pdf"

        with open(filename, "wb") as file:
            writer.write(file)

    print("PDF Split Successfully")


while True:

    print("\n===== PDF TOOL =====")
    print("1. Merge PDF")
    print("2. Split PDF")
    print("3. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        merge_pdf()

    elif choice == "2":
        split_pdf()

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid Choice")