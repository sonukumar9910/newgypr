import pdfminer
from pdfminer.high_level import extract_text as pdf_extract
from pdfminer.pdfparser import PDFParser
from pdfminer.pdfdocument import PDFDocument
from pdfminer.pdfpage import PDFPage
from pdfminer.pdfinterp import PDFResourceManager, PDFPageInterpreter
from pdfminer.layout import LAParams
from pdfminer.converter import TextConverter
from docx import Document
import io
import os
import re

class DocumentExtractor:
    def extract_from_pdf(self, pdf_path):
        """Extract text from PDF using a robust method"""
        try:
            # Create resource manager
            resource_manager = PDFResourceManager()
            
            # Create a string buffer
            output_string = io.StringIO()
            
            # Create converter
            converter = TextConverter(
                resource_manager, 
                output_string,
                laparams=LAParams()
            )
            
            # Create interpreter
            interpreter = PDFPageInterpreter(resource_manager, converter)
            
            # Open and process the PDF
            with open(pdf_path, 'rb') as file:
                # Create parser
                parser = PDFParser(file)
                
                # Create PDF document
                doc = PDFDocument(parser)
                
                # Verify text extraction is allowed
                if not doc.is_extractable:
                    raise Exception("Text extraction is not allowed in this PDF")
                
                # Process each page
                for page in PDFPage.create_pages(doc):
                    interpreter.process_page(page)
                
                # Get text
                text = output_string.getvalue()
            
            # Cleanup
            converter.close()
            output_string.close()
            
            return text
            
        except Exception as e:
            print(f"Error extracting text from PDF: {str(e)}")
            return None

    def extract_from_word(self, doc_path):
        """Extract text from Word document (DOC/DOCX)"""
        try:
            doc = Document(doc_path)
            
            # Extract text from paragraphs
            full_text = []
            
            # Get text from paragraphs
            for paragraph in doc.paragraphs:
                if paragraph.text.strip():  # Only add non-empty paragraphs
                    full_text.append(paragraph.text)
            
            # Get text from tables
            for table in doc.tables:
                for row in table.rows:
                    row_text = []
                    for cell in row.cells:
                        if cell.text.strip():  # Only add non-empty cells
                            row_text.append(cell.text.strip())
                    if row_text:  # Only add non-empty rows
                        full_text.append(' | '.join(row_text))
            
            return '\n'.join(full_text)
            
        except Exception as e:
            print(f"Error extracting text from Word document: {str(e)}")
            return None

    def extract_content(self, file_path):
        """Extract content from PDF or Word files"""
        try:
            # Verify file exists
            if not os.path.exists(file_path):
                raise FileNotFoundError(f"File not found: {file_path}")
            
            # Get file extension
            file_extension = os.path.splitext(file_path)[1].lower()
            
            # Extract based on file type
            if file_extension == '.pdf':
                return self.extract_from_pdf(file_path)
            elif file_extension in ['.doc', '.docx']:
                return self.extract_from_word(file_path)
            else:
                raise ValueError(f"Unsupported file format: {file_extension}")
            
        except Exception as e:
            print(f"Error processing file: {str(e)}")
            return None

    def extract_contact_info(self, text):
        """
        Extract phone numbers and email addresses from the given text.
        Returns:
            dict: {
                'phone_numbers': list of phone numbers found,
                'email_addresses': list of email addresses found
            }
        """
        phone_numbers = []
        email_addresses = []
        
        # Improved phone number regex
        phone_regex = re.compile(r"""
            (\+?\d{1,3}[-.\s]?)?                # Country code, optional, e.g., +1 or 91
            \(?\d{3}\)?[-.\s]?                  # Area code, e.g., (123), 123
            \d{3}[-.\s]?\d{4}                   # Local number, e.g., 456-7890 or 456 7890
        """, re.VERBOSE)
        
        # Extract phone numbers
        for match in phone_regex.finditer(text):
            phone_numbers.append(match.group().strip())
        
        # Improved email address regex
        email_regex = re.compile(r"""
            [a-zA-Z0-9._%+-]+                  # Username
            @                                  # @ symbol
            [a-zA-Z0-9.-]+                     # Domain name
            \.[a-zA-Z]{2,}                     # Top-level domain (e.g., .com, .org)
        """, re.VERBOSE)
        
        # Extract email addresses
        for match in email_regex.finditer(text):
            email_addresses.append(match.group().strip())

        return {
            'phone_numbers': phone_numbers,
            'email_addresses': email_addresses
        }        
def main():
    # Create extractor instance
    extractor = DocumentExtractor()
    
    while True:
        # Get file path from user
        file_path = input("\nEnter the path to your document (PDF/DOC/DOCX) or 'q' to quit: ")
        
        if file_path.lower() == 'q':
            break
        
        # Remove quotes if present
        file_path = file_path.strip('"\'')
        
        # Extract content
        content = extractor.extract_content(file_path)
        
        if content:
            print("\n=== Document Content ===\n")
            print(content)
            
            # Option to save content to text file
            save_option = input("\nWould you like to save the content to a text file? (y/n): ")
            if save_option.lower() == 'y':
                # Create output filename
                base_name = os.path.splitext(os.path.basename(file_path))[0]
                output_file = f"{base_name}_extracted.txt"
                
                # Save content
                try:
                    with open(output_file, 'w', encoding='utf-8') as f:
                        f.write(content)
                    print(f"\nContent saved to: {output_file}")
                except Exception as e:
                    print(f"Error saving file: {str(e)}")
        
        print("\n" + "="*50)

if __name__ == "__main__":
    main() 