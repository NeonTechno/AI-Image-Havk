from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from typing import List
from app.services import image_service, extraction_service
from app.models import Product, ProductCreate
from app.utils.database import get_db
from sqlalchemy.orm import Session

router = APIRouter()

@router.post("/upload")
async def upload_image(file: UploadFile = File(...)):
    """
    Upload a single image file.
    """
    try:
        image_path = await image_service.save_upload_file(file)
        return {"image_path": image_path}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/extract")
async def extract_imdb(file: UploadFile = File(...), db: Session = Depends(get_db)):
    """
    Extract IMDB attributes from a single uploaded image.
    """
    try:
        # Save the uploaded file temporarily
        image_path = await image_service.save_upload_file(file)

        # Extract IMDB data
        imdb_data = await extraction_service.extract_imdb_from_image(image_path)

        # Save to database
        product = ProductCreate(**imdb_data)
        db_product = Product(**product.dict())
        db.add(db_product)
        db.commit()
        db.refresh(db_product)

        return db_product
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/batch-extract")
async def batch_extract_imdb(files: List[UploadFile] = File(...), db: Session = Depends(get_db)):
    """
    Extract IMDB attributes from multiple uploaded images.
    """
    try:
        results = []
        for file in files:
            image_path = await image_service.save_upload_file(file)
            imdb_data = await extraction_service.extract_imdb_from_image(image_path)
            product = ProductCreate(**imdb_data)
            db_product = Product(**product.dict())
            db.add(db_product)
            results.append(db_product)

        db.commit()
        for product in results:
            db.refresh(product)

        return results
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/products")
async def get_products(db: Session = Depends(get_db)):
    """
    Retrieve all products from the database.
    """
    try:
        products = db.query(Product).all()
        return products
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/export/csv")
async def export_csv(db: Session = Depends(get_db)):
    """
    Export products as CSV.
    """
    try:
        products = db.query(Product).all()
        csv_path = await extraction_service.export_to_csv(products)
        return {"csv_path": csv_path}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/export/excel")
async def export_excel(db: Session = Depends(get_db)):
    """
    Export products as Excel.
    """
    try:
        products = db.query(Product).all()
        excel_path = await extraction_service.export_to_excel(products)
        return {"excel_path": excel_path}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))