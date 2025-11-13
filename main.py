from extractor.pdf_extractor import extract_pdf_structure

if __name__ == "__main__":
    pdf_path = "2308.11432v7.pdf"
    output_json = "document_structure.json"
    extract_pdf_structure(pdf_path, output_json)