"""
Medical Report Preprocessing Module
Handles text extraction, image processing, and data cleaning
"""

import numpy as np
from PIL import Image, ImageOps, ImageFilter
import pytesseract
from pathlib import Path
import re
from typing import Dict, List, Tuple, Optional


class ReportPreprocessor:
    """Process and extract data from medical reports"""
    
    def __init__(self):
        """Initialize preprocessor"""
        self.supported_formats = ['.pdf', '.jpg', '.jpeg', '.png', '.dcm']
    
    def extract_text_from_image(self, image_path: str) -> str:
        """
        Extract text from image or text file
        
        Args:
            image_path: Path to medical report image or text file
            
        Returns:
            Extracted text from the image or file
        """
        try:
            # Check file extension
            file_ext = Path(image_path).suffix.lower()
            
            # For text files, just read directly
            if file_ext in ['.txt', '.pdf']:
                try:
                    with open(image_path, 'r', encoding='utf-8') as f:
                        return f.read()
                except Exception as e:
                    print(f"Error reading text file: {str(e)}")
                    return ""
            
            # For image files, use OCR
            if file_ext in ['.jpg', '.jpeg', '.png']:
                image = Image.open(image_path)
                
                # Convert to grayscale
                image = image.convert('L')
                
                # Enhance contrast using PIL
                image = ImageOps.autocontrast(image)
                
                # Apply slight blur and sharpen for better OCR (alternative to denoising)
                image = image.filter(ImageFilter.MedianFilter(size=3))
                
                # Extract text using Tesseract
                text = pytesseract.image_to_string(image)
                
                return text
            
            # Default: try to open as text
            with open(image_path, 'r', encoding='utf-8') as f:
                return f.read()
                
        except Exception as e:
            print(f"Error extracting text: {str(e)}")
            return ""
    
    def extract_medical_values(self, text: str) -> Dict[str, any]:
        """
        Extract medical values from text
        
        Args:
            text: Extracted text from report
            
        Returns:
            Dictionary of extracted medical values
        """
        values = {}
        
        # Regex patterns for common medical values
        patterns = {
            'blood_pressure': r'(?:BP|Blood Pressure)\s*[:=\s]*(\d{2,3})[/\s](\d{2,3})',
            'glucose': r'(?:Glucose|GLU|FBS)\s*[:=\s]*(\d+(?:\.\d+)?)\s*(?:mg|mmol)',
            'hemoglobin': r'(?:Hemoglobin|HB|Hgb)\s*[:=\s]*(\d+(?:\.\d+)?)\s*(?:g|dL)',
            'cholesterol': r'(?:Cholesterol|CHOL)\s*[:=\s]*(\d+(?:\.\d+)?)\s*(?:mg|mmol)',
            'heart_rate': r'(?:Heart Rate|HR|Pulse)\s*[:=\s]*(\d+)\s*(?:bpm|beats)',
            'temperature': r'(?:Temperature|TEMP)\s*[:=\s]*(\d+(?:\.\d+)?)\s*(?:°C|°F)',
            'white_blood_cells': r'(?:WBC|White Blood Cells)\s*[:=\s]*(\d+(?:\.\d+)?)',
            'platelets': r'(?:Platelets|PLT)\s*[:=\s]*(\d+(?:\.\d+)?)',
            'sodium': r'(?:Sodium|Na)\s*[:=\s]*(\d+(?:\.\d+)?)',
            'potassium': r'(?:Potassium|K)\s*[:=\s]*(\d+(?:\.\d+)?)',
        }
        
        for key, pattern in patterns.items():
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                values[key] = match.groups()
        
        return values
    
    def clean_text(self, text: str) -> str:
        """
        Clean extracted text
        
        Args:
            text: Raw text
            
        Returns:
            Cleaned text
        """
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        # Remove special characters but keep medical abbreviations
        text = re.sub(r'[^\w\s\-/()°]', '', text)
        return text.strip()
