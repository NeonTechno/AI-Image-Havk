from rapidfuzz import fuzz, process
from typing import Dict, Any, List, Tuple
import logging

logger = logging.getLogger(__name__)

class DuplicateDetectionService:
    def __init__(self):
        # Weights for different fields in duplicate detection
        self.field_weights = {
            "barcode": 0.4,      # Exact match is very strong
            "brand": 0.25,       # Brand is important
            "product_name": 0.2, # Product name similarity
            "weight_unit": 0.15  # Weight/unit match
        }

        # Similarity thresholds
        self.thresholds = {
            "high": 85,    # High probability duplicate
            "medium": 70,  # Medium probability duplicate
            "low": 50      # Low probability duplicate
        }

    async def check_for_duplicates(self, new_product: Dict[str, Any], existing_products: List[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Check if the new product is a duplicate of existing products.
        If existing_products is not provided, this would typically query the database.
        For now, we'll return a placeholder structure.
        """
        try:
            # In a real implementation, we would fetch existing products from the database
            # For this example, we'll simulate with an empty list
            if existing_products is None:
                existing_products = []  # This would come from database query

            if not existing_products:
                return {
                    "is_duplicate": False,
                    "duplicate_probability": 0,
                    "potential_duplicates": [],
                    "message": "No existing products to compare against"
                }

            # Compare new product against each existing product
            potential_duplicates = []
            max_probability = 0

            for existing_product in existing_products:
                probability = self._calculate_similarity(new_product, existing_product)
                if probability > self.thresholds["low"]:  # Only consider if above low threshold
                    potential_duplicates.append({
                        "existing_product_id": existing_product.get("id"),
                        "similarity_score": probability,
                        "matching_fields": self._get_matching_fields(new_product, existing_product)
                    })
                    if probability > max_probability:
                        max_probability = probability

            # Determine if it's a duplicate based on threshold
            is_duplicate = max_probability >= self.thresholds["medium"]

            # Sort potential duplicates by similarity score (descending)
            potential_duplicates.sort(key=lambda x: x["similarity_score"], reverse=True)

            return {
                "is_duplicate": is_duplicate,
                "duplicate_probability": max_probability,
                "potential_duplicates": potential_duplicates[:5],  # Top 5 matches
                "message": self._get_duplicate_message(max_probability)
            }
        except Exception as e:
            logger.error(f"Error in duplicate detection: {str(e)}")
            return {
                "is_duplicate": False,
                "duplicate_probability": 0,
                "potential_duplicates": [],
                "message": f"Error in duplicate detection: {str(e)}"
            }

    def _calculate_similarity(self, product1: Dict[str, Any], product2: Dict[str, Any]) -> float:
        """
        Calculate similarity score between two products based on weighted fields.
        Returns a score between 0 and 100.
        """
        total_score = 0
        total_weight = 0

        for field, weight in self.field_weights.items():
            val1 = str(product1.get(field, ""))
            val2 = str(product2.get(field, ""))

            if not val1 and not val2:
                # Both empty, consider as match
                field_score = 100
            elif not val1 or not val2:
                # One empty, one not - low similarity
                field_score = 0
            else:
                # Use appropriate similarity metric based on field type
                if field == "barcode":
                    # Exact match for barcode
                    field_score = 100 if val1 == val2 else 0
                else:
                    # Use token sort ratio for text fields (good for word order differences)
                    field_score = fuzz.token_sort_ratio(val1, val2)

            total_score += field_score * weight
            total_weight += weight

        # Normalize to 0-100 scale
        if total_weight > 0:
            return total_score / total_weight
        else:
            return 0

    def _get_matching_fields(self, product1: Dict[str, Any], product2: Dict[str, Any]) -> List[str]:
        """
        Get list of fields that match exactly or with high similarity.
        """
        matching_fields = []

        for field in self.field_weights.keys():
            val1 = str(product1.get(field, "")).strip().lower()
            val2 = str(product2.get(field, "")).strip().lower()

            if field == "barcode":
                # Exact match for barcode
                if val1 == val2 and val1:
                    matching_fields.append(field)
            else:
                # High similarity threshold for other fields
                if fuzz.token_sort_ratio(val1, val2) >= 80 and val1 and val2:
                    matching_fields.append(field)

        return matching_fields

    def _get_duplicate_message(self, probability: float) -> str:
        """
        Get appropriate message based on duplicate probability.
        """
        if probability >= self.thresholds["high"]:
            return "High probability duplicate found"
        elif probability >= self.thresholds["medium"]:
            return "Medium probability duplicate found"
        elif probability >= self.thresholds["low"]:
            return "Low probability duplicate found"
        else:
            return "No significant duplicate detected"