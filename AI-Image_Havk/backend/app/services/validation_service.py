import re
from typing import Dict, Any
from app.utils.config import settings

class ValidationService:
    def __init__(self):
        # Initialize validation patterns and normalization tables
        self.country_normalization = {
            # Common variations
            "made in": "",
            "product of": "",
            "manufactured in": "",
            "origin": "",
            "country of origin": "",
        }

        # Brand aliases mapping
        self.brand_aliases = {
            # Examples
            "COKE": "Coca-Cola",
            "COCACOLA": "Coca-Cola",
            "COCA COLA": "Coca-Cola",
            "PEPSI COLA": "Pepsi",
            "PEPSICOLA": "Pepsi",
            # Add more as needed
        }

        # Category mappings
        self.category_keywords = {
            "Food": ["food", "snack", "biscuit", "chip", "chocolate", "candy", "cereal", "pasta", "rice", "flour", "sugar", "salt", "oil", "sauce", "soup"],
            "Beverages": ["drink", "beverage", "juice", "soda", "water", "tea", "coffee", "energy", "soft drink"],
            "Personal Care": ["soap", "shampoo", "toothpaste", "lotion", "cream", "deodorant", "cosmetic", "makeup", "skincare"],
            "Household": ["detergent", "cleaner", "soap", "bleach", "disinfectant", "paper towel", "toilet paper", "trash bag"],
            "Pharmaceuticals": ["medicine", "drug", "pill", "tablet", "capsule", "syrup", "ointment", "vitamin", "supplement"],
            "Electronics": ["electronic", "battery", "charger", "cable", "phone", "accessory"],
        }

        # Segment mappings (more specific)
        self.segment_keywords = {
            "Soft Drink": ["soft drink", "soda", "cola", "pop"],
            "Chocolate": ["chocolate", "cocoa"],
            "Detergent": ["detergent", "washing powder", "laundry"],
            "Soap": ["soap", "bar soap", "liquid soap"],
            "Rice": ["rice", "jasmine rice", "basmati"],
            "Milk": ["milk", "dairy", "evaporated milk", "condensed milk"],
            # Add more segments
        }

        # Packaging type keywords
        self.packaging_keywords = {
            "Bottle": ["bottle", "pet bottle", "glass bottle"],
            "Can": ["can", "tin can", "aluminum can"],
            "Box": ["box", "carton", "packet"],
            "Sachet": ["sachet", "packet", "pouch"],
            "Pouch": ["pouch", "stand up pouch", "flexible pouch"],
            "Jar": ["jar", "glass jar"],
            "Carton": ["carton", "paper carton", "beverage carton"],
            "Tin": ["tin", "metal tin"],
        }

        # Weight unit patterns
        self.weight_patterns = [
            (r'(\d+\.?\d*)\s*(kg|kilograms?)', r'\1 kg'),
            (r'(\d+\.?\d*)\s*(g|grams?)', r'\1 g'),
            (r'(\d+\.?\d*)\s*(ml|milliliters?)', r'\1 ml'),
            (r'(\d+\.?\d*)\s*(l|liters?)', r'\1 l'),
            (r'(\d+\.?\d*)\s*(mg|milligrams?)', r'\1 mg'),
        ]

        # Confidence thresholds
        self.confidence_thresholds = {
            "high": 90,
            "medium": 70,
            "low": 50
        }

    async def validate_imdb_data(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Validate and normalize IMDB data, compute confidence scores.
        """
        validated = data.copy()
        confidence_scores = {}

        # Validate and normalize barcode
        barcode_confidence = self._validate_barcode(validated.get('barcode', ''))
        validated['barcode'] = self._normalize_barcode(validated.get('barcode', ''))
        confidence_scores['barcode_confidence'] = barcode_confidence

        # Validate and normalize category
        category_confidence = self._validate_category(validated.get('category_type', ''))
        validated['category_type'] = self._normalize_category(validated.get('category_type', ''))
        confidence_scores['category_confidence'] = category_confidence

        # Validate and normalize segment
        segment_confidence = self._validate_segment(validated.get('segment_type', ''))
        validated['segment_type'] = self._normalize_segment(validated.get('segment_type', ''))
        confidence_scores['segment_confidence'] = segment_confidence

        # Validate and normalize manufacturer (basic)
        manufacturer_confidence = self._validate_manufacturer(validated.get('manufacturer', ''))
        validated['manufacturer'] = self._normalize_manufacturer(validated.get('manufacturer', ''))
        confidence_scores['manufacturer_confidence'] = manufacturer_confidence

        # Validate and normalize brand
        brand_confidence = self._validate_brand(validated.get('brand', ''))
        validated['brand'] = self._normalize_brand(validated.get('brand', ''))
        confidence_scores['brand_confidence'] = brand_confidence

        # Validate and normalize product name (basic)
        product_name_confidence = self._validate_product_name(validated.get('product_name', ''))
        validated['product_name'] = self._normalize_product_name(validated.get('product_name', ''))
        confidence_scores['product_name_confidence'] = product_name_confidence

        # Validate and normalize weight and unit
        weight_confidence = self._validate_weight_and_unit(validated.get('weight_and_unit', ''))
        validated['weight_and_unit'] = self._normalize_weight_and_unit(validated.get('weight_and_unit', ''))
        confidence_scores['weight_confidence'] = weight_confidence

        # Validate and normalize packaging type
        packaging_confidence = self._validate_packaging_type(validated.get('packaging_type', ''))
        validated['packaging_type'] = self._normalize_packaging_type(validated.get('packaging_type', ''))
        confidence_scores['packaging_confidence'] = packaging_confidence

        # Validate and normalize country of origin
        country_confidence = self._validate_country_of_origin(validated.get('country_of_origin', ''))
        validated['country_of_origin'] = self._normalize_country_of_origin(validated.get('country_of_origin', ''))
        confidence_scores['country_confidence'] = country_confidence

        # Validate promotional messages (basic)
        promo_confidence = self._validate_promotional_messages(validated.get('promotional_messages', ''))
        validated['promotional_messages'] = self._normalize_promotional_messages(validated.get('promotional_messages', ''))
        confidence_scores['promo_confidence'] = promo_confidence

        # Add confidence scores to validated data
        validated['confidence_scores'] = confidence_scores

        return validated

    # Validation methods
    def _validate_barcode(self, barcode: str) -> int:
        """Validate barcode format and return confidence."""
        if not barcode:
            return 0
        # Remove non-digit characters
        digits_only = re.sub(r'\D', '', barcode)
        # Check length for common barcode types
        if len(digits_only) in [8, 12, 13]:  # EAN-8, UPC, EAN-13
            # Additional checksum validation could be added here
            return 95
        else:
            return 30  # Low confidence if length doesn't match

    def _normalize_barcode(self, barcode: str) -> str:
        """Normalize barcode by keeping only digits."""
        return re.sub(r'\D', '', barcode)

    def _validate_category(self, category: str) -> int:
        """Validate category and return confidence."""
        if not category:
            return 0
        category_lower = category.lower()
        for cat, keywords in self.category_keywords.items():
            if any(keyword in category_lower for keyword in keywords):
                return 90
        return 40  # Low confidence if no match

    def _normalize_category(self, category: str) -> str:
        """Normalize category to standard values."""
        if not category:
            return ""
        category_lower = category.lower()
        for cat, keywords in self.category_keywords.items():
            if any(keyword in category_lower for keyword in keywords):
                return cat
        return category  # Return original if no match found

    def _validate_segment(self, segment: str) -> int:
        """Validate segment and return confidence."""
        if not segment:
            return 0
        segment_lower = segment.lower()
        for seg, keywords in self.segment_keywords.items():
            if any(keyword in segment_lower for keyword in keywords):
                return 85
        return 35

    def _normalize_segment(self, segment: str) -> str:
        """Normalize segment to standard values."""
        if not segment:
            return ""
        segment_lower = segment.lower()
        for seg, keywords in self.segment_keywords.items():
            if any(keyword in segment_lower for keyword in keywords):
                return seg
        return segment

    def _validate_manufacturer(self, manufacturer: str) -> int:
        """Basic validation for manufacturer."""
        if not manufacturer or len(manufacturer.strip()) < 2:
            return 20
        return 80  # Assume reasonable if not empty

    def _normalize_manufacturer(self, manufacturer: str) -> str:
        """Normalize manufacturer."""
        if not manufacturer:
            return ""
        # Remove extra whitespace
        return ' '.join(manufacturer.split())

    def _validate_brand(self, brand: str) -> int:
        """Validate brand and return confidence."""
        if not brand:
            return 0
        brand_upper = brand.upper().strip()
        # Check if it's a known alias or looks like a brand
        if brand_upper in self.brand_aliases:
            return 95
        # Heuristic: brand names are usually short, alphabetic, maybe with spaces
        if re.match(r'^[A-Z\s&\.\-]+$', brand_upper) and 2 <= len(brand_upper) <= 30:
            return 85
        return 40

    def _normalize_brand(self, brand: str) -> str:
        """Normalize brand using alias mapping and title case."""
        if not brand:
            return ""
        brand_upper = brand.upper().strip()
        # Apply alias mapping
        if brand_upper in self.brand_aliases:
            return self.brand_aliases[brand_upper]
        # Title case normalization
        return brand.title()

    def _validate_product_name(self, product_name: str) -> int:
        """Basic validation for product name."""
        if not product_name or len(product_name.strip()) < 2:
            return 20
        return 80

    def _normalize_product_name(self, product_name: str) -> str:
        """Normalize product name."""
        if not product_name:
            return ""
        # Remove extra whitespace
        return ' '.join(product_name.split())

    def _validate_weight_and_unit(self, weight_unit: str) -> int:
        """Validate weight and unit format."""
        if not weight_unit:
            return 0
        # Check if it matches any of our patterns
        for pattern, _ in self.weight_patterns:
            if re.search(pattern, weight_unit, re.IGNORECASE):
                return 90
        return 40

    def _normalize_weight_and_unit(self, weight_unit: str) -> str:
        """Normalize weight and unit to standard format."""
        if not weight_unit:
            return ""
        original = weight_unit.lower()
        for pattern, replacement in self.weight_patterns:
            if re.search(pattern, original, re.IGNORECASE):
                normalized = re.sub(pattern, replacement, original, flags=re.IGNORECASE)
                # Capitalize the unit part
                normalized = re.sub(r'(kg|g|ml|l|mg)', lambda m: m.group(1).upper(), normalized)
                return normalized.strip()
        # If no pattern matched, return original cleaned
        return ' '.join(weight_unit.split())

    def _validate_packaging_type(self, packaging: str) -> int:
        """Validate packaging type."""
        if not packaging:
            return 0
        packaging_lower = packaging.lower()
        for pack_type, keywords in self.packaging_keywords.items():
            if any(keyword in packaging_lower for keyword in keywords):
                return 85
        return 35

    def _normalize_packaging_type(self, packaging: str) -> str:
        """Normalize packaging type."""
        if not packaging:
            return ""
        packaging_lower = packaging.lower()
        for pack_type, keywords in self.packaging_keywords.items():
            if any(keyword in packaging_lower for keyword in keywords):
                return pack_type
        return packaging.title()  # Return title case if no match

    def _validate_country_of_origin(self, country: str) -> int:
        """Validate country of origin."""
        if not country:
            return 0
        country_clean = self._normalize_country_of_origin(country)
        # Simple check: if we got a non-empty string that's not just filler
        if country_clean and len(country_clean) >= 2:
            return 80
        return 30

    def _normalize_country_of_origin(self, country: str) -> str:
        """Normalize country of origin."""
        if not country:
            return ""
        country_lower = country.lower().strip()
        # Remove common prefixes
        for prefix in self.country_normalization.keys():
            if country_lower.startswith(prefix):
                country_lower = country_lower[len(prefix):].strip()
        # Title case the result
        return country_lower.title()

    def _validate_promotional_messages(self, promo: str) -> int:
        """Basic validation for promotional messages."""
        if not promo:
            return 0
        # If it has reasonable length, assume it's valid
        if len(promo.strip()) >= 5:
            return 70
        return 30

    def _normalize_promotional_messages(self, promo: str) -> str:
        """Normalize promotional messages."""
        if not promo:
            return ""
        # Remove extra whitespace
        return ' '.join(promo.split())