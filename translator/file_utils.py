"""
File processing utilities for PDF and text files
"""
import PyPDF2
from io import BytesIO


def extract_text_from_pdf(file):
    """
    Extract text from PDF file
    
    Args:
        file: Django UploadedFile object
    
    Returns:
        str: Extracted text from PDF
    """
    try:
        print(f"   [PDF EXTRACTION] Starting PDF text extraction...")
        # Read PDF file
        pdf_reader = PyPDF2.PdfReader(file)
        text = ""
        
        print(f"   [PDF EXTRACTION] Pages found: {len(pdf_reader.pages)}")
        
        # Extract text from all pages
        for i, page in enumerate(pdf_reader.pages, 1):
            page_text = page.extract_text()
            text += page_text + "\n"
            print(f"   [PDF EXTRACTION] Extracted page {i}/{len(pdf_reader.pages)}")
        
        print(f"   [PDF EXTRACTION] Total text extracted: {len(text)} characters")
        return text.strip()
    
    except Exception as e:
        error_msg = f"Error extracting text from PDF: {str(e)}"
        print(f"❌ [PDF EXTRACTION ERROR] {error_msg}")
        print(f"   - Exception type: {type(e).__name__}")
        return error_msg


def extract_text_from_txt(file):
    """
    Extract text from text file
    
    Args:
        file: Django UploadedFile object
    
    Returns:
        str: Text content from file
    """
    try:
        print(f"   [TXT EXTRACTION] Starting text file extraction...")
        # Try different encodings
        encodings = ['utf-8', 'latin-1', 'cp1252']
        
        for encoding in encodings:
            try:
                print(f"   [TXT EXTRACTION] Trying encoding: {encoding}")
                file.seek(0)  # Reset file pointer
                text = file.read().decode(encoding)
                print(f"   [TXT EXTRACTION] Successfully decoded with {encoding}")
                print(f"   [TXT EXTRACTION] Text length: {len(text)} characters")
                return text.strip()
            except UnicodeDecodeError:
                print(f"   [TXT EXTRACTION] Failed with {encoding}, trying next...")
                continue
        
        error_msg = "Error: Could not decode text file. Please ensure it's a valid text file."
        print(f"❌ [TXT EXTRACTION ERROR] {error_msg}")
        return error_msg
    
    except Exception as e:
        error_msg = f"Error reading text file: {str(e)}"
        print(f"❌ [TXT EXTRACTION ERROR] {error_msg}")
        print(f"   - Exception type: {type(e).__name__}")
        return error_msg


def validate_file(file, max_size_mb=5):
    """
    Validate uploaded file
    
    Args:
        file: Django UploadedFile object
        max_size_mb: Maximum file size in MB (default: 5MB)
    
    Returns:
        tuple: (is_valid, error_message)
    """
    # Check if file exists
    if not file:
        return False, "No file provided"
    
    # Check file size
    max_size_bytes = max_size_mb * 1024 * 1024
    if file.size > max_size_bytes:
        return False, f"File size exceeds {max_size_mb}MB limit"
    
    # Check file type
    filename = file.name.lower()
    if not (filename.endswith('.pdf') or filename.endswith('.txt')):
        return False, "Only PDF and TXT files are allowed"
    
    return True, ""


def get_file_type(filename):
    """
    Determine file type from filename
    
    Args:
        filename: Name of the file
    
    Returns:
        str: 'pdf' or 'txt'
    """
    filename = filename.lower()
    if filename.endswith('.pdf'):
        return 'pdf'
    elif filename.endswith('.txt'):
        return 'txt'
    return 'unknown'
