#!/usr/bin/env python3
"""
Script to initialize the database with sample data for demonstration purposes.
Run this script after setting up the database to populate it with sample products.
"""

import sys
import os
from sqlalchemy.orm import sessionmaker
from app.utils.database import engine, Base
from app.models import Product

# Create tables if they don't exist
Base.metadata.create_all(bind=engine)

# Create a session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
db = SessionLocal()

def create_sample_products():
    sample_products = [
        {
            "barcode": "8901234567890",
            "category_type": "Beverages",
            "segment_type": "Soft Drink",
            "manufacturer": "Coca-Cola Industries",
            "brand": "Coca-Cola",
            "product_name": "Coca-Cola Original Taste",
            "weight_unit": "500 ml",
            "packaging_type": "Bottle",
            "country_of_origin": "India",
            "promotional_message": "Taste the Feeling",
            "confidence_scores": {
                "barcode_confidence": 98,
                "category_confidence": 95,
                "segment_confidence": 90,
                "manufacturer_confidence": 88,
                "brand_confidence": 99,
                "product_name_confidence": 96,
                "weight_confidence": 93,
                "packaging_confidence": 90,
                "country_confidence": 85,
                "promo_confidence": 80
            }
        },
        {
            "barcode": "8901234567891",
            "category_type": "Food",
            "segment_type": "Chocolate",
            "manufacturer": "Mondelēz International",
            "brand": "Cadbury",
            "product_name": "Cadbury Dairy Milk Chocolate Bar",
            "weight_unit": "100 g",
            "packaging_type": "Box",
            "country_of_origin": "United Kingdom",
            "promotional_message": "Free Range Milk",
            "confidence_scores": {
                "barcode_confidence": 97,
                "category_confidence": 96,
                "segment_confidence": 94,
                "manufacturer_confidence": 90,
                "brand_confidence": 98,
                "product_name_confidence": 95,
                "weight_confidence": 92,
                "packaging_confidence": 88,
                "country_confidence": 90,
                "promo_confidence": 85
            }
        },
        {
            "barcode": "8901234567892",
            "category_type": "Personal Care",
            "segment_type": "Soap",
            "manufacturer": "Procter & Gamble",
            "brand": "Ariel",
            "product_name": "Ariel Washing Powder",
            "weight_unit": "1 kg",
            "packaging_type": "Box",
            "country_of_origin": "United States",
            "promotional_message": "Tough on Stains",
            "confidence_scores": {
                "barcode_confidence": 99,
                "category_confidence": 94,
                "segment_confidence": 92,
                "manufacturer_confidence": 95,
                "brand_confidence": 93,
                "product_name_confidence": 96,
                "weight_confidence": 90,
                "packaging_confidence": 91,
                "country_confidence": 88,
                "promo_confidence": 82
            }
        }
    ]

    for product_data in sample_products:
        # Check if product with this barcode already exists
        existing = db.query(Product).filter(Product.barcode == product_data["barcode"]).first()
        if not existing:
            product = Product(**product_data)
            db.add(product)
            print(f"Added product: {product_data['product_name']}")
        else:
            print(f"Product with barcode {product_data['barcode']} already exists. Skipping.")

    db.commit()
    print("Sample data initialization complete.")

if __name__ == "__main__":
    try:
        create_sample_products()
    except Exception as e:
        print(f"Error initializing database: {e}")
        db.rollback()
        sys.exit(1)
    finally:
        db.close()