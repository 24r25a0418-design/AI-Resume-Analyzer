from PyPDF2 import PdfReader

def extract_text(uploaded_file):
    """
    Extracts text from the uploaded PDF file.
    """

    pdf = PdfReader(uploaded_file)

    text = ""

    for page in pdf.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text