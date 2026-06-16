import pytest
from unittest.mock import patch, MagicMock
from app.services.extraction_service import ExtractionService

@pytest.fixture
def extraction_service():
    return ExtractionService()

@patch('app.services.extraction_service.easyocr.Reader')
@patch('app.services.extraction_service.PaddleOCR')
@patch('app.services.extraction_service.genai.GenerativeModel')
@patch('app.services.extraction_service.cv2')
@patch('app.services.extraction_service.pyzbar')
def test_extract_imdb_from_image(mock_pyzbar, mock_cv2, mock_genai_model, mock_paddleocr, mock_easyocr, extraction_service):
    # Mock the OCR readers
    mock_easyocr_instance = MagicMock()
    mock_easyocr_instance.readtext.return_value = [
        ([[10, 10], [20, 10], [20, 20], [10, 20]], 'Coca', 0.9),
        ([[30, 10], [40, 10], [40, 20], [30, 20]], 'Cola', 0.9)
    ]
    mock_easyocr.return_value = mock_easyocr_instance

    mock_paddleocr_instance = MagicMock()
    mock_paddleocr_instance.ocr.return_value = [[[[10, 10], [20, 10], [20, 20], [10, 20]], 'Coca Cola', 0.9]]
    mock_paddleocr.return_value = mock_paddleocr_instance

    # Mock barcode detection
    mock_pyzbar.decode.return_value = []

    # Mock Gemini Vision response
    mock_model_instance = MagicMock()
    mock_model_instance.generate_content.return_value.text = '''{
        "barcode": "8901234567890",
        "category_type": "Beverages",
        "segment_type": "Soft Drink",
        "manufacturer": "Coca-Cola Industries",
        "brand": "Coca-Cola",
        "product_name": "Coca-Cola Original Taste",
        "weight_and_unit": "500 ml",
        "packaging_type": "Bottle",
        "country_of_origin": "India",
        "promotional_messages": "Taste the Feeling"
    }'''
    mock_genai_model.return_value = mock_model_instance

    # Mock OpenCV image reading
    mock_cv2.imread.return_value = MagicMock()  # Return a dummy image
    mock_cv2.cvtColor.return_value = MagicMock()

    # Call the method
    result = extraction_service.extract_imdb_from_image("dummy_path.jpg")

    # Assertions
    assert result['barcode'] == "8901234567890"
    assert result['category_type'] == "Beverages"
    assert result['segment_type'] == "Soft Drink"
    assert result['manufacturer'] == "Coca-Cola Industries"
    assert result['brand'] == "Coca-Cola"
    assert result['product_name'] == "Coca-Cola Original Taste"
    assert result['weight_and_unit'] == "500 ml"
    assert result['packaging_type'] == "Bottle"
    assert result['country_of_origin'] == "India"
    assert result['promotional_messages'] == "Taste the Feeling"

@patch('app.services.extraction_service.easyocr.Reader')
@patch('app.services.extraction_service.PaddleOCR')
@patch('app.services.extraction_service.genai.GenerativeModel')
@patch('app.services.extraction_service.cv2')
@patch('app.services.extraction_service.pyzbar')
def test_extract_imdb_from_image_with_barcode(mock_pyzbar, mock_cv2, mock_genai_model, mock_paddleocr, mock_easyocr, extraction_service):
    # Mock the OCR readers
    mock_easyocr_instance = MagicMock()
    mock_easyocr_instance.readtext.return_value = []
    mock_easyocr.return_value = mock_easyocr_instance

    mock_paddleocr_instance = MagicMock()
    mock_paddleocr_instance.ocr.return_value = []
    mock_paddleocr.return_value = mock_paddleocr_instance

    # Mock barcode detection to return a barcode
    mock_barcode = MagicMock()
    mock_barcode.data.decode.return_value = "8901234567890"
    mock_barcode.type = "EAN13"
    mock_barcode.rect = (0, 0, 100, 50)
    mock_pyzbar.decode.return_value = [mock_barcode]

    # Mock Gemini Vision response (without barcode, since we already have one)
    mock_model_instance = MagicMock()
    mock_model_instance.generate_content.return_value.text = '''{
        "barcode": "",
        "category_type": "Beverages",
        "segment_type": "Soft Drink",
        "manufacturer": "Coca-Cola Industries",
        "brand": "Coca-Cola",
        "product_name": "Coca-Cola Original Taste",
        "weight_and_unit": "500 ml",
        "packaging_type": "Bottle",
        "country_of_origin": "India",
        "promotional_messages": "Taste the Feeling"
    }'''
    mock_genai_model.return_value = mock_model_instance

    # Mock OpenCV image reading
    mock_cv2.imread.return_value = MagicMock()
    mock_cv2.cvtColor.return_value = MagicMock()

    # Call the method
    result = extraction_service.extract_imdb_from_image("dummy_path.jpg")

    # Assertions - the barcode from detection should be used
    assert result['barcode'] == "8901234567890"
    assert result['category_type'] == "Beverages"
    # ... other assertions can be added similarly