import re
import os
from pypdf import PdfReader

def extract_pdf_case_data(content, lines):
    data = {}
    m = re.search(r"Case ID:\s*([^\n]+)", content, re.IGNORECASE)
    if m: data["case_id"] = m.group(1).strip()
    
    m = re.search(r"Case Title:\s*([^\n]+)", content, re.IGNORECASE)
    if m: data["case_title"] = m.group(1).strip()
    
    evidence_lines = []
    in_evidence = False
    
    for line in lines:
        ll = line.lower().strip()
        if ll.startswith("evidence:") or ll == "evidence:":
            in_evidence = True
            continue
        elif ll.startswith("case id:") or ll.startswith("case title:"):
            in_evidence = False
            continue
        
        if in_evidence and line.strip():
            evidence_lines.append(line.strip())
    
    data["evidence_lines"] = evidence_lines
    return data

def test_file(filename):
    path = os.path.join(r"c:\Users\sanja\OneDrive\Attachments\Desktop\caseiq1\caseiq\uploads", filename)
    reader = PdfReader(path)
    content = ""
    for page in reader.pages:
        content += page.extract_text() + "\n"
    
    case_blocks = re.split(r"(?=Case ID:)", content, flags=re.IGNORECASE)
    print(f"\n--- {filename} ---")
    print(f"Blocks found: {len(case_blocks)}")
    
    primary_content = case_blocks[0] if len(case_blocks) == 1 else ""
    if not primary_content and len(case_blocks) > 1:
        primary_content = case_blocks[1]
    if not primary_content:
        primary_content = content
        
    lines = [l.strip() for l in primary_content.split('\n') if l.strip()]
    data = extract_pdf_case_data(primary_content, lines)
    print(f"Extracted Case ID: {data.get('case_id')}")
    print(f"Evidence lines count: {len(data.get('evidence_lines', []))}")
    if data.get('evidence_lines'):
        print(f"First evidence line: {data['evidence_lines'][0]}")

test_file("the_bank_fraud.pdf")
test_file("the_hospital_malpractice.pdf")
