# API Reference

## Base URL

```
http://localhost:8000/api/v1
```

All API endpoints are prefixed with `/api/v1`.

## Authentication

Currently, the API does not require authentication for development purposes. In production, implement appropriate authentication middleware.

## Endpoints

### Upload Image

Upload a single image file for processing.

**HTTP Request**

```
POST /upload
```

**Parameters**

| Name | Type | Description |
|------|------|-------------|
| file | file | Image file (JPG, PNG, BMP, TIFF) |

**Response**

```json
{
  "image_path": "/path/to/uploaded/image.jpg"
}
```

**Error Responses**

| Status Code | Description |
|-------------|-------------|
| 400 | Invalid file type or size |
| 500 | Internal server error |

### Extract IMDB Data

Extract Item Master Database attributes from an uploaded image.

**HTTP Request**

```
POST /extract
```

**Parameters**

| Name | Type | Description |
|------|------|-------------|
| file | file | Image file (JPG, PNG, BMP, TIFF) |

**Response**

```json
{
  "id": 1,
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
  },
  "created_at": "2026-06-03T14:36:04Z",
  "updated_at": "2026-06-03T14:36:04Z"
}
```

**Error Responses**

| Status Code | Description |
|-------------|-------------|
| 400 | Invalid file type or size |
| 422 | Validation error |
| 500 | Internal server error |

### Batch Extract IMDB Data

Extract Item Master Database attributes from multiple uploaded images.

**HTTP Request**

```
POST /batch-extract
```

**Parameters**

| Name | Type | Description |
|------|------|-------------|
| files | array[file] | Array of image files (JPG, PNG, BMP, TIFF) |

**Response**

```json
[
  {
    "id": 1,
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
    },
    "created_at": "2026-06-03T14:36:04Z",
    "updated_at": "2026-06-03T14:36:04Z"
  }
]
```

**Error Responses**

| Status Code | Description |
|-------------|-------------|
| 400 | Invalid file type or size |
| 422 | Validation error |
| 500 | Internal server error |

### Get All Products

Retrieve all products stored in the database.

**HTTP Request**

```
GET /products
```

**Response**

```json
[
  {
    "id": 1,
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
    },
    "created_at": "2026-06-03T14:36:04Z",
    "updated_at": "2026-06-03T14:36:04Z"
  }
]
```

**Error Responses**

| Status Code | Description |
|-------------|-------------|
| 500 | Internal server error |

### Export to CSV

Export all products as a CSV file.

**HTTP Request**

```
GET /export/csv
```

**Response**

```json
{
  "csv_path": "./exports/products.csv"
}
```

The CSV file will be generated and saved to the server's file system.

**Error Responses**

| Status Code | Description |
|-------------|-------------|
| 500 | Internal server error |

### Export to Excel

Export all products as an Excel file.

**HTTP Request**

```
GET /export/excel
```

**Response**

```json
{
  "excel_path": "./exports/products.xlsx"
}
```

The Excel file will be generated and saved to the server's file system.

**Error Responses**

| Status Code | Description |
|-------------|-------------|
| 500 | Internal server error |

### Health Check

Check the health status of the API.

**HTTP Request**

```
GET /health
```

**Response**

```json
{
  "status": "healthy"
}
```

### Root Endpoint

Get basic information about the API.

**HTTP Request**

```
GET /
```

**Response**

```json
{
  "message": "Welcome to the AI-Driven Image-to-Item Master Data Tool API"
}
```

## Data Models

### Product

| Field | Type | Description |
|-------|------|-------------|
| id | integer | Unique identifier |
| barcode | string | Product barcode (EAN-13, UPC, EAN-8) |
| category_type | string | Broad product category (Food, Beverages, etc.) |
| segment_type | string | Specific product segment (Soft Drink, Chocolate, etc.) |
| manufacturer | string | Company that manufactures the product |
| brand | string | Brand name of the product |
| product_name | string | Name of the product |
| weight_unit | string | Weight or volume with unit (e.g., "500 ml", "1 kg") |
| packaging_type | string | Type of packaging (Bottle, Can, Box, etc.) |
| country_of_origin | string | Country where product was manufactured |
| promotional_message | string | Marketing text found on packaging |
| confidence_scores | object | Confidence scores for each extracted field |
| created_at | timestamp | Record creation timestamp |
| updated_at | timestamp | Record last update timestamp |

### Confidence Scores

Each confidence score is an integer from 0-100 indicating the reliability of the extraction:

| Field | Description |
|-------|-------------|
| barcode_confidence | Confidence in barcode detection |
| category_confidence | Confidence in category classification |
| segment_confidence | Confidence in segment classification |
| manufacturer_confidence | Confidence in manufacturer extraction |
| brand_confidence | Confidence in brand recognition |
| product_name_confidence | Confidence in product name extraction |
| weight_confidence | Confidence in weight/unit extraction |
| packaging_confidence | Confidence in packaging type classification |
| country_confidence | Confidence in country of origin detection |
| promo_confidence | Confidence in promotional message extraction |

## Error Format

All error responses follow this format:

```json
{
  "detail": "Error description"
}
```

## Rate Limiting

Currently, no rate limiting is implemented. For production deployment, consider adding rate limiting middleware.

## Versioning

The API is versioned in the URL path (`/api/v1`). Future versions will increment the version number.

## Contact

For API-related questions, please refer to the project documentation or contact the development team.