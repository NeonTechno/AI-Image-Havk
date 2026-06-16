# System Architecture

## Overview

The AI-Driven Image-to-Item Master Data Tool is a full-stack application designed to extract Item Master Database (IMDB) attributes from product images using artificial intelligence. The system follows a microservices-inspired architecture with clearly separated concerns.

## High-Level Components

1. **Frontend (Next.js 15)** - User interface for image upload, results visualization, and data export
2. **Backend (FastAPI)** - API server handling image processing, AI inference, and database operations
3. **Database (PostgreSQL)** - Persistent storage for product records and extraction history
4. **AI Pipeline** - Multi-stage processing pipeline for barcode detection, OCR, and vision-language analysis
5. **Docker Infrastructure** - Containerized deployment for easy setup and scaling

## Detailed Architecture

### Frontend Layer

- **Framework**: Next.js 15 with React 18 and TypeScript
- **Styling**: TailwindCSS with shadcn/ui components for premium UI
- **State Management**: React hooks and context API
- **Key Features**:
  - Drag-and-drop image upload with camera support
  - Real-time processing status indicators
  - Editable results table with confidence scores
  - Duplicate detection alerts
  - CSV/Excel export functionality
  - Responsive design for mobile and desktop

### Backend Layer

- **Framework**: FastAPI (ASGI) for high-performance async operations
- **Language**: Python 3.12
- **Core Modules**:
  - **API Layer**: RESTful endpoints for upload, extraction, and export
  - **Service Layer**: Business logic for image processing and AI inference
  - **Model Layer**: SQLAlchemy ORM models for database interaction
  - **Utility Layer**: Configuration, database connection, and helper functions
- **Key Features**:
  - Async request handling for concurrent processing
  - Comprehensive error handling and logging
  - Input validation and sanitization
  - CORS middleware for frontend integration
  - Health check endpoints

### AI Pipeline

The extraction process follows a five-stage pipeline:

1. **Barcode Detection**
   - Input: Product image
   - Tools: OpenCV + pyzbar
   - Output: Barcode value (EAN-13, UPC, EAN-8) with confidence score
   - Process: Grayscale conversion → barcode decoding → validation

2. **OCR Extraction**
   - Input: Product image
   - Tools: EasyOCR + PaddleOCR (ensemble approach)
   - Output: Cleaned and deduplicated text string
   - Process: Parallel OCR execution → text merging → noise removal → line reconstruction

3. **Vision-Language Analysis**
   - Input: Product image + OCR text + barcode info
   - Tool: NVIDIA Nemotron 3 Nano (vision-language model)
   - Output: Structured JSON with all IMDB fields
   - Process: Prompt engineering → multimodal inference → JSON parsing → validation

4. **Validation & Confidence Scoring**
   - Input: Raw extraction results
   - Tools: Rule-based validation + normalization
   - Output: Validated data with per-field confidence scores (0-100)
   - Process: Format checking → normalization → alias resolution → confidence calculation

5. **Duplicate Detection**
   - Input: New product record
   - Tool: RapidFuzz (fuzzy string matching)
   - Output: Duplicate probability score and potential matches
   - Process: Field-weighted similarity scoring → threshold comparison → match reporting

### Database Layer

- **Technology**: PostgreSQL 15
- **Schema**: Single `products` table with the following columns:
  - `id` (Primary Key)
  - `barcode` (Unique, Indexed)
  - `category_type`
  - `segment_type`
  - `manufacturer`
  - `brand`
  - `product_name`
  - `weight_unit`
  - `packaging_type`
  - `country_of_origin`
  - `promotional_message`
  - `confidence_scores` (JSON field)
  - `created_at` (Timestamp)
  - `updated_at` (Timestamp)
- **Features**:
  - ACID transactions for data integrity
  - Indexes on frequently queried fields (barcode, brand)
  - Timestamp tracking for audit trails
  - Flexible JSON field for confidence scores

### Deployment Infrastructure

- **Containerization**: Docker multi-stage builds
- **Orchestration**: Docker Compose for local development
- **Production Deployment Options**:
  - Frontend: Vercel (Next.js optimized)
  - Backend: Railway/Render (Python/FastAPI optimized)
  - Database: Managed PostgreSQL service
- **Environment Configuration**:
  - `.env` files for environment-specific variables
  - Separate configurations for development, staging, and production

## Data Flow

1. User uploads image via frontend
2. Frontend sends image to backend `/upload` endpoint
3. Backend saves image temporarily and returns file path
4. Frontend calls `/extract` endpoint with file reference
5. Backend processes image through AI pipeline:
   - Stage 1: Barcode detection
   - Stage 2: OCR text extraction
   - Stage 3: Vision-language analysis with Gemini
   - Stage 4: Validation and confidence scoring
   - Stage 5: Duplicate detection against existing records
6. Backend stores results in PostgreSQL and returns product data
7. Frontend displays results in editable table with confidence indicators
8. User can edit fields, re-process, or export data
9. Export endpoints generate CSV/Excel files from database records

## Scalability Considerations

- **Horizontal Scaling**: Backend API can be scaled behind a load balancer
- **Async Processing**: Long-running AI tasks use async endpoints to prevent blocking
- **Caching**: OCR results can be cached for identical images (implementation detail)
- **Database Optimization**: Proper indexing and connection pooling
- **CDN**: Frontend assets served via Vercel's global CDN

## Security Considerations

- **Input Validation**: All API inputs validated and sanitized
- **File Upload Security**: 
  - File type validation (images only)
  - Size limits (10MB default)
  - Malware scanning hook available (extensible)
- **API Security**: 
  - Rate limiting (planned)
  - API key authentication for production (extensible)
  - CORS restrictions
- **Data Protection**:
  - Environment variables for secrets
  - HTTPS enforcement in production
  - Regular dependency updates

## Extensibility Points

1. **AI Models**: Swap Gemini for other vision-language models
2. **OCR Engines**: Add/modify OCR processors in the ensemble
3. **Validation Rules**: Extend validation service with domain-specific rules
4. **Database Schema**: Add new columns for additional IMDB fields
5. **Export Formats**: Add PDF, JSON, or other export formats
6. **UI Components**: Extend shadcn/ui component library
7. **Workflow**: Add approval workflows or batch processing queues

## Diagram

```
+----------------+     +----------------+     +------------------+
|   Frontend     |     |    Backend     |     |   AI Pipeline    |
| (Next.js UI)   |     | (FastAPI)      |     |                  |
|                |     |                |     |  +-------------+ |
|  - Upload UI   |<----->|  - API Routes  |     |  | Barcode     | |
|  - Results View|     |  - Services    |---->|  | Detection   | |
|  - Export Func |     |  - Models      |     |  +-------------+ |
|                |     |  - Utils       |     |  +-------------+ |
+----------------+     +----------------+     |  | OCR           | |
                                               |  | (EasyOCR+     | |
                                               |  |  PaddleOCR)   | |
                                               |  +-------------+ |
                                               |  | Vision-       | |
                                               |  | Language      | |
                                               |  | (Gemini)      | |
                                               |  +-------------+ |
                                               |  | Validation    | |
                                               |  +-------------+ |
                                               |  | Duplicate     | |
                                               |  | Detection     | |
                                               |  +-------------+ |
                                               +--------+---------+
                                                        |
                                                +-------v-------+
                                                |   Database    |
                                                | (PostgreSQL)  |
                                                +---------------+
```