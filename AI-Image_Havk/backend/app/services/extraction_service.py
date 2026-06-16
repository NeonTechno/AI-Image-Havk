import cv2
import numpy as np
from pyzbar import pyzbar
import easyocr
from paddleocr import PaddleOCR
from openai import OpenAI
from typing import Dict, Any, List, Tuple
import re
import json
from rapidfuzz import fuzz, process
from app.utils.config import settings
from app.services import validation_service, duplicate_detection_service
import logging
import base64

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize OCR readers
easyocr_reader = easyocr.Reader(['en'])
paddleocr_reader = PaddleOCR(use_angle_cls=True, lang='en')

# Configure NVIDIA API client
client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=settings.NVIDIA_API_KEY
)

class ExtractionService:
    def __init__(self):
        self.validation_service = validation_service.ValidationService()
        self.duplicate_detection_service = duplicate_detection_service.DuplicateDetectionService()

    async def extract_imdb_from_image(self, image_path: str) -> Dict[str, Any]:
        """
        Main extraction pipeline that processes an image and returns IMDB attributes.
        """
        try:
            # Stage 1: Barcode Detection
            barcode_info = await self.detect_barcode(image_path)

            # Stage 2: OCR Extraction
            ocr_text = await self.extract_ocr_text(image_path)

            # Stage 3: Vision-Language Analysis
            imdb_data = await self.vision_language_analysis(image_path, ocr_text, barcode_info)

            # Stage 4: Validation and Confidence Scoring
            validated_data = await self.validation_service.validate_imdb_data(imdb_data)

            # Stage 5: Duplicate Detection
            duplicate_info = await self.duplicate_detection_service.check_for_duplicates(validated_data)
            validated_data['duplicate_info'] = duplicate_info

            return validated_data
        except Exception as e:
            logger.error(f"Error in extraction pipeline: {str(e)}")
            raise

    async def detect_barcode(self, image_path: str) -> Dict[str, Any]:
        """
        Detect barcodes in the image using OpenCV and pyzbar.
        Returns barcode data and confidence score.
        """
        try:
            image = cv2.imread(image_path)
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

            # Detect barcodes
            barcodes = pyzbar.decode(gray)

            barcode_data = []
            for barcode in barcodes:
                # Extract barcode data
                barcode_value = barcode.data.decode('utf-8')
                barcode_type = barcode.type

                # Calculate confidence based on barcode quality (simplified)
                confidence = 95  # Placeholder - could be based on barcode size, clarity, etc.

                barcode_data.append({
                    'value': barcode_value,
                    'type': barcode_type,
                    'confidence': confidence,
                    'rect': barcode.rect
                })

            # Return the first barcode found or empty if none
            if barcode_data:
                return {
                    'barcode': barcode_data[0]['value'],
                    'barcode_type': barcode_data[0]['type'],
                    'barcode_confidence': barcode_data[0]['confidence']
                }
            else:
                return {
                    'barcode': '',
                    'barcode_type': '',
                    'barcode_confidence': 0
                }
        except Exception as e:
            logger.error(f"Error in barcode detection: {str(e)}")
            return {
                'barcode': '',
                'barcode_type': '',
                'barcode_confidence': 0
            }

    async def extract_ocr_text(self, image_path: str) -> str:
        """
        Extract text from image using EasyOCR and PaddleOCR, then combine and clean.
        """
        try:
            # EasyOCR
            easyocr_result = easyocr_reader.readtext(image_path)
            easyocr_text = ' '.join([text[1] for text in easyocr_result])

            # PaddleOCR
            paddleocr_result = paddleocr_reader.ocr(image_path, cls=True)
            paddleocr_text = ''
            if paddleocr_result[0]:
                paddleocr_text = ' '.join([line[1][0] for line in paddleocr_result[0]])

            # Combine texts
            combined_text = f"{easyocr_text} {paddleocr_text}"

            # Clean text
            cleaned_text = self._clean_ocr_text(combined_text)

            return cleaned_text
        except Exception as e:
            logger.error(f"Error in OCR extraction: {str(e)}")
            return ""

    def _clean_ocr_text(self, text: str) -> str """
        """
        Clean OCR text by removing extra whitespace, special characters, and deduplicating lines.
        """
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)

        # Remove special characters that are not alphanumeric or basic punctuation
        text = re.sub(r'[^\w\s\.,\-:/]', '', text)

        # Split into lines and deduplicate
        lines = text.split('.')
        unique_lines = []
        for line in lines:
            line = line.strip()
            if line and line not in unique_lines:
                unique_lines.append(line)

        # Rejoin lines
        cleaned_text = '. '.join(unique_lines)

        return cleaned_text.strip()

    async def vision_language_analysis(self, image_path: str, ocr_text: str, barcode_info: Dict[str, Any]) -> Dict[str, Any]:
        """
        Send image and OCR text to NVIDIA's vision model for IMDB extraction.
        """
        try:
            # Read and encode image to base64
            with open(image_path, "rb") as image_file:
                base64_image = base64.b64encode(image_file.read()).decode('utf-8')

            # Prepare the prompt for NVIDIA's vision model
            prompt = f"""
            You are an AI assistant specialized in extracting product information from images.
            Analyze the product image and the OCR text provided to extract the following attributes:
            1. Barcode (if not already detected, otherwise use the provided barcode)
            2. Category Type
            3. Segment Type
            4. Manufacturer
            5. Brand
            6. Product Name
            7. Weight and Unit
            8. Packaging Type
            9. Country of Origin
            10. Promotional / Marketing Messages

            OCR Text: {ocr_text}
            Detected Barcode: {barcode_info.get('barcode', '')}

            Return the information in STRICT JSON format with the following keys:
            {{
                "barcode": "",
                "category_type": "",
                "segment_type": "",
                "manufacturer": "",
                "brand": "",
                "product_name": "",
                "weight_and_unit": "",
                "packaging_type": "",
                "country_of_origin": "",
                "promotional_messages": ""
            }}

            If a field cannot be determined, return an empty string for that field.
            Ensure the JSON is valid and nothing else.
            """

            # Generate content using NVIDIA's vision model
            response = client.chat.completions.create(
                model="nvidia/nemotron-3-nano-omni-30b-a3b-reasoning",
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": prompt},
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{base64_image}"
                                }
                            }
                        ]
                    }
                ],
                temperature=0.6,
                top_p=0.95,
                max_tokens=65536,
                extra_body={"chat_template_kwargs":{"enable_thinking":True},"reasoning_budget":16384},
            )

            # Parse the JSON response
            try:
                response_text = response.choices[0].message.content

                # Extract JSON from response text
                json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
                if json_match:
                    json_str = json_match.group()
                    imdb_data = json.loads(json_str)
                else:
                    # Fallback: try to parse the entire response as JSON
                    imdb_data = json.loads(response_text)

                # Ensure all required fields are present
                required_fields = [
                    "barcode", "category_type", "segment_type", "manufacturer", "brand",
                    "product_name", "weight_and_unit", "packaging_type", "country_of_origin", "promotional_messages"
                ]
                for field in required_fields:
                    if field not in imdb_data:
                        imdb_data[field] = ""

                # If barcode was detected in stage 1, use it (overriding empty from NVIDIA)
                if barcode_info['barcode']:
                    imdb_data['barcode'] = barcode_info['barcode']

                return imdb_data
            except json.JSONDecodeError as e:
                logger.error(f"Failed to parse NVIDIA response as JSON: {str(e)}")
                logger.error(f"NVIDIA response: {response_text}")
                # Return empty data on failure
                return {
                    "barcode": barcode_info.get('barcode', ""),
                    "category_type": "",
                    "segment_type": "",
                    "manufacturer": "",
                    "brand": "",
                    "product_name": "",
                    "weight_and_unit": "",
                    "packaging_type": "",
                    "country_of_origin": "",
                    "promotional_messages": ""
                }
        except Exception as e:
            logger.error(f"Error in vision-language analysis: {str(e)}")
            # Return empty data on failure
            return {
                "barcode": barcode_info.get('barcode', ""),
                "category_type": "",
                "segment_type": "",
                "manufacturer": "",
                "brand": "",
                "product_name": "",
                "weight_and_unit": "",
                "packaging_type": "",
                "country_of_origin": "",
                "promotional_messages": ""
            }

    async def export_to_csv(self, products: List[Any]) -> str:
        """
        Export list of products to CSV file.
        """
        import pandas as pd
        from pathlib import Path

        try:
            # Convert products to list of dictionaries
            data = []
            for product in products:
                # Assuming product is a SQLAlchemy model instance
                product_dict = {
                    "Barcode": product.barcode,
                    "Category Type": product.category_type,
                    "Segment Type": product.segment_type,
                    "Manufacturer": product.manufacturer,
                    "Brand": product.brand,
                    "Product Name": product.product_name,
                    "Weight and Unit": product.weight_unit,
                    "Packaging Type": product.packaging_type,
                    "Country of Origin": product.country_of_origin,
                    "Promotional Message": product.promotional_message,
                }
                data.append(product_dict)

            df = pd.DataFrame(data)
            export_dir = Path("./exports")
            export_dir.mkdir(exist_ok=True)
            csv_path = export_dir / "products.csv"
            df.to_csv(csv_path, index=False)

            return str(csv_path)
        except Exception as e:
            logger.error(f"Error exporting to CSV: {str(e)}")
            raise

    async def export_to_excel(self, products: List[Any]) -> str:
        """
        Export list of products to Excel file.
        """
        import pandas as pd
        from pathlib import Path

        try:
            # Convert products to list of dictionaries
            data = []
            for product in products:
                product_dict = {
                    "Barcode": product.barcode,
                    "Category Type": product.category_type,
                    "Segment Type": product.segment_type,
                    "Manufacturer": product.manufacturer,
                    "Brand": product.brand,
                    "Product Name": product.product_name,
                    "Weight and Unit": product.weight_unit,
                    "Packaging Type": product.packaging_type,
                    "Country of Origin": product.country_of_origin,
                    "Promotional Message": product.promotional_message,
                }
                data.append(product_dict)

            df = pd.DataFrame(data)
            export_dir = Path("./exports")
            export_dir.mkdir(exist_ok=True)
            excel_path = export_dir / "products.xlsx"
            df.to_excel(excel_path, index=False)

            return str(excel_path)
        except Exception as e:
            logger.error(f"Error exporting to Excel: {str(e)}")
            raise