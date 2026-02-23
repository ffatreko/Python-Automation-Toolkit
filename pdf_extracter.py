import os
import PyPDF2

# --- CONFIGURATION ---
INPUT_DIR = "./invoices"  # Where your PDFs live
TARGET_KEYWORD = "Total"   # The data point we are looking for

def extract_pdf_data(folder_path, keyword):
    """
    Scans a directory of PDFs and extracts lines containing a specific keyword.
    """
    # 1. Validation
    if not os.path.exists(folder_path):
        print(f"Error: Folder '{folder_path}' not found.")
        return

    print(f"Scanning for '{keyword}' in {folder_path}...\n")

    # 2. Loop through files
    for filename in os.listdir(folder_path):
        if filename.lower().endswith('.pdf'):
            file_path = os.path.join(folder_path, filename)
            
            try:
                # 3. Open the PDF in Read-Binary mode
                with open(file_path, 'rb') as pdf_file:
                    reader = PyPDF2.PdfReader(pdf_file)
                    
                    # 4. Iterate through pages
                    for page_num, page in enumerate(reader.pages):
                        text = page.extract_text()
                        
                        # 5. Search logic
                        if text and keyword.lower() in text.lower():
                            # Find the specific line with the keyword
                            lines = text.split('\n')
                            for line in lines:
                                if keyword.lower() in line.lower():
                                    print(f"MATCH FOUND [{filename} - Page {page_num + 1}]:")
                                    print(f"  > {line.strip()}")
                                    print("-" * 20)
            
            except Exception as e:
                print(f"Could not read {filename}: {e}")

# Run the program
if __name__ == "__main__":
    # Ensure the folder exists before running
    if not os.path.exists(INPUT_DIR):
        os.makedirs(INPUT_DIR)
        print(f"Created '{INPUT_DIR}' folder. Put your PDFs there and run again.")
    else:
        extract_pdf_data(INPUT_DIR, TARGET_KEYWORD)