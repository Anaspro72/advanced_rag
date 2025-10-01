import os
from pathlib import Path
from typing import List, Dict
import io
import base64
from PIL import Image
import pandas as pd


import PyPDF2
import pdfplumber
from docx import Document
import pytesseract
from pdf2image import convert_from_path

class DocumentProcessor:
    """Process various document types and extract content including images, tables, and text"""
    
    def __init__(self):
        self.supported_extensions = ['.pdf', '.doc', '.docx', '.csv']
    
    def process_document(self, file_path: str) -> List[Dict]:
        """Process a document and return chunks of content"""
        file_extension = Path(file_path).suffix.lower()
        
        if file_extension == '.pdf':
            return self.process_pdf(file_path)
        elif file_extension in ['.doc', '.docx']:
            return self.process_docx(file_path)
        elif file_extension == '.csv':
            return self.process_csv(file_path)
        else:
            raise ValueError(f"Unsupported file type: {file_extension}")
    
    def process_pdf(self, file_path: str) -> List[Dict]:
        """Process PDF files - extract text, tables, and images"""
        chunks = []
        
        try:
            
            with pdfplumber.open(file_path) as pdf:
                for page_num, page in enumerate(pdf.pages):
                    
                    text = page.extract_text()
                    if text and text.strip():
                        chunks.append({
                            'type': 'text',
                            'content': text.strip(),
                            'page': page_num + 1,
                            'source': Path(file_path).name
                        })
                    
                    
                    tables = page.extract_tables()
                    for table_idx, table in enumerate(tables):
                        if table:
                            
                            df = pd.DataFrame(table[1:], columns=table[0])
                            table_text = f"Table {table_idx + 1}:\n{df.to_string()}"
                            chunks.append({
                                'type': 'table',
                                'content': table_text,
                                'page': page_num + 1,
                                'source': Path(file_path).name
                            })
            
            
            try:
                images = convert_from_path(file_path)
                for page_num, image in enumerate(images):
                    
                    buffered = io.BytesIO()
                    image.save(buffered, format="PNG")
                    img_str = base64.b64encode(buffered.getvalue()).decode()
                    
                    chunks.append({
                        'type': 'image',
                        'content': f"[Image from page {page_num + 1}]",
                        'image_data': img_str,
                        'page': page_num + 1,
                        'source': Path(file_path).name
                    })
            except Exception as e:
                print(f"Warning: Could not extract images: {str(e)}")
        
        except Exception as e:
            print(f"Error processing PDF: {str(e)}")
            # Fallback to basic PDF reading
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page_num, page in enumerate(pdf_reader.pages):
                    text = page.extract_text()
                    if text and text.strip():
                        chunks.append({
                            'type': 'text',
                            'content': text.strip(),
                            'page': page_num + 1,
                            'source': Path(file_path).name
                        })
        
        return chunks
    
    def process_docx(self, file_path: str) -> List[Dict]:
        """Process DOCX files - extract text and tables"""
        chunks = []
        
        try:
            doc = Document(file_path)
            
            
            full_text = []
            for para in doc.paragraphs:
                if para.text.strip():
                    full_text.append(para.text.strip())
            
            if full_text:
                
                for i in range(0, len(full_text), 5):
                    chunk_text = '\n'.join(full_text[i:i+5])
                    chunks.append({
                        'type': 'text',
                        'content': chunk_text,
                        'source': Path(file_path).name
                    })
            
            
            for table_idx, table in enumerate(doc.tables):
                table_data = []
                for row in table.rows:
                    row_data = [cell.text.strip() for cell in row.cells]
                    table_data.append(row_data)
                
                if table_data:
                    df = pd.DataFrame(table_data[1:], columns=table_data[0])
                    table_text = f"Table {table_idx + 1}:\n{df.to_string()}"
                    chunks.append({
                        'type': 'table',
                        'content': table_text,
                        'source': Path(file_path).name
                    })
        
        except Exception as e:
            print(f"Error processing DOCX: {str(e)}")
        
        return chunks
    
    def process_csv(self, file_path: str) -> List[Dict]:
        """Process CSV files"""
        chunks = []
        
        try:
            df = pd.read_csv(file_path)
            
            
            chunks.append({
                'type': 'table',
                'content': f"CSV File Overview:\n{df.head(100).to_string()}",
                'source': Path(file_path).name
            })
            
            
            if df.select_dtypes(include=['number']).shape[1] > 0:
                chunks.append({
                    'type': 'analysis',
                    'content': f"Statistical Summary:\n{df.describe().to_string()}",
                    'source': Path(file_path).name
                })
            
            
            col_info = f"Columns: {', '.join(df.columns.tolist())}\n"
            col_info += f"Total Rows: {len(df)}\n"
            col_info += f"Total Columns: {len(df.columns)}"
            
            chunks.append({
                'type': 'metadata',
                'content': col_info,
                'source': Path(file_path).name
            })
        
        except Exception as e:
            print(f"Error processing CSV: {str(e)}")
        
        return chunks
    
    def chunk_text(self, text: str, chunk_size: int = 1000, overlap: int = 200) -> List[str]:
        """Split text into overlapping chunks"""
        chunks = []
        start = 0
        
        while start < len(text):
            end = start + chunk_size
            chunk = text[start:end]
            chunks.append(chunk)
            start = end - overlap
        
        return chunks
