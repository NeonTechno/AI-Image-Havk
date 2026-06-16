# AI-Driven Image-to-Item Master Data Tool

An AI system that accepts product images and automatically extracts Item Master Database (IMDB) attributes.

## Features

- Barcode detection (EAN-13, UPC, EAN-8)
- Multi-stage OCR extraction (EasyOCR, PaddleOCR)
- Vision-Language Analysis using NVIDIA Nemotron 3 Nano
- Intelligent field extraction with validation and confidence scoring
- Duplicate detection using RapidFuzz
- Export to CSV and Excel
- Modern Next.js frontend with TailwindCSS and shadcn/ui
- FastAPI backend with PostgreSQL
- Docker support for easy deployment
- Batch processing capabilities
- Analytics dashboard

## Technology Stack

### Frontend
- Next.js 15
- React
- TypeScript
- TailwindCSS
- shadcn/ui

### Backend
- FastAPI
- Python 3.12

### Database
- PostgreSQL (can use free tiers like Supabase, Railway, Render, or ElephantSQL)

### AI
- NVIDIA Nemotron 3 Nano (vision-language model)
- EasyOCR
- PaddleOCR
- OpenCV
- pyzbar

### Export
- Pandas
- OpenPyXL

### Deployment
- Docker
- Docker Compose
- Vercel (Frontend)
- Railway/Render/Supabase (Backend with free PostgreSQL)

## Getting Started

### Prerequisites
- Node.js 18+
- Python 3.12
- Docker and Docker Compose
- PostgreSQL
- NVIDIA API key

### Installation

1. Clone the repository
```bash
git clone https://github.com/yourusername/ai-image-to-imdb-tool.git
cd ai-image-to-imdb-tool
```

2. Install frontend dependencies
```bash
cd frontend
npm install
```

3. Install backend dependencies
```bash
cd ../backend
pip install -r requirements.txt
```

4. Set up environment variables
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. Start the services
```bash
docker compose up
```

6. Access the application
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000

## Usage

1. Upload product images via the drag-and-drop interface or camera
2. The AI pipeline processes the image to extract IMDB attributes
3. Review and edit the extracted data in the preview table
4. Export the data as CSV or Excel for database import

## API Endpoints

- `POST /upload` - Upload a single image
- `POST /extract` - Extract IMDB data from an uploaded image
- `POST /batch-extract` - Process multiple images
- `GET /products` - Retrieve all products
- `GET /export/csv` - Export products as CSV
- `GET /export/excel` - Export products as Excel

## Documentation

- [Architecture](docs/architecture.md)
- [API Reference](docs/api.md)
- [Deployment Guide](docs/deployment.md)
- [Hackathon Demo Guide](docs/hackathondemo.md)

## Testing

Run the test suite:
```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd ../frontend
npm test
```

## License

MIT

## Acknowledgments

- Google Gemini Vision
- EasyOCR and PaddleOCR teams
- OpenCV contributors
- shadcn/ui for beautiful components