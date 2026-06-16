from sqlalchemy import Column, Integer, String, DateTime, Float, JSON
from sqlalchemy.sql import func
from app.utils.database import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    barcode = Column(String, unique=True, index=True)
    category_type = Column(String)
    segment_type = Column(String)
    manufacturer = Column(String)
    brand = Column(String)
    product_name = Column(String)
    weight_unit = Column(String)
    packaging_type = Column(String)
    country_of_origin = Column(String)
    promotional_message = Column(String)
    confidence_scores = Column(JSON)  # Store confidence scores for each field
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())