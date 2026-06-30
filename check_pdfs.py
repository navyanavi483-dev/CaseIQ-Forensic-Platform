import os
from pypdf import PdfReader

def check_pdf(filename):
    path = os.path.join(r"c:\Users\sanja\OneDrive\Attachments\Desktop\caseiq1\caseiq\uploads", filename)
    if not os.path.exists(path):
        print(f"{filename} not found")
        return
    
    reader = PdfReader(path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    
    print(f"--- {filename} ---")
    print(text[:500]) # First 500 chars
    print(f"Total length: {len(text)}")
    print("------------------")

check_pdf("the_bank_fraud.pdf")
check_pdf("the_hospital_malpractice.pdf")
