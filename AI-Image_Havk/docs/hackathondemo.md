# Hackathon Demo Guide

## Overview

This guide provides instructions for demonstrating the AI-Driven Image-to-Item Master Data Tool during a hackathon presentation.

## Demo Setup

### 1. Environment Preparation
Ensure all services are running:
```bash
docker compose up
```

Verify:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000/health (should return {"status":"healthy"})

### 2. Demo Flow

#### Part 1: Introduction (2 minutes)
- Open the application homepage
- Explain the problem: Manual IMDB data entry is time-consuming and error-prone
- Show the hero section and key features

#### Part 2: Live Demonstration (5 minutes)
1. **Image Upload**
   - Click "Get Started" or navigate to /dashboard
   - Drag and drop a sample image (use images from sample_images/ or your own)
   - Show the upload zone and preview

2. **AI Processing**
   - Explain the 5-stage pipeline as the spinner shows:
     * Stage 1: Barcode Detection
     * Stage 2: OCR Extraction
     * Stage 3: Vision-Language Analysis
     * Stage 4: Validation & Confidence Scoring
     * Stage 5: Duplicate Detection
   - Wait for results to appear (simulated processing time)

3. **Results Review**
   - Show the extracted IMDB attributes in the table
   - Highlight confidence scores with tooltips
   - Demonstrate inline editing (if implemented)
   - Show duplicate detection alerts (if any)

4. **Export Functionality**
   - Click "Export as CSV" or "Export as Excel"
   - Show success message
   - Mention that files are ready for database import

#### Part 3: Features Deep Dive (3 minutes)
- **Evaluation Dashboard**: Navigate to /evaluation to show analytics
- **Batch Processing**: Demonstrate uploading multiple images
- **API Endpoints**: Show Swagger docs at http://localhost:8000/docs

#### Part 4: Technical Highlights (2 minutes)
- Technology stack overview
- AI pipeline innovations
- Scalability and deployment options
- Extensibility points

### 3. Sample Images to Use
Prepare 3-4 diverse product images showing:
- Clear barcodes (EAN-13, UPC)
- Different packaging types (bottle, can, box)
- Various product categories (beverage, food, personal care)
- Images with marketing text

### 4. Talking Points
- **Innovation**: Combining multiple OCR engines with vision-language models
- **Accuracy**: Validation and confidence scoring system
- **Usability**: Intuitive UI with real-time feedback
- **Scalability**: Dockerized microservices architecture
- **Impact**: Time savings for retail, manufacturing, and logistics

### 5. Troubleshooting
- If AI extraction fails: Check console for errors, verify API key
- If frontend can't connect to backend: Check NEXT_PUBLIC_API_URL
- If database connection fails: Verify PostgreSQL is running
- Slow first load: Docker images may need to pull (only first time)

### 6. Customization for Judges
- Prepare a short story about how this solves a real problem
- Have backup images in case of upload issues
- Be ready to explain the AI pipeline in simple terms
- Focus on the value proposition: automation + accuracy + ease of use

## Demo Script Template

> "Good morning/afternoon! Today I'm going to show you how we're solving the tedious problem of manual product data entry with our AI-Driven Image-to-Item Master Data Tool.
>
> As you can see here [point to homepage], we have a clean, modern interface where users can simply drag and drop a product image or use their camera.
>
> Let me demonstrate with this [hold up product or show sample image]. I'll drag it into the upload zone...
>
> While our AI works its magic [point to spinner], let me explain what's happening behind the scenes in just five stages:
>
> First, we detect and validate any barcodes using computer vision...
> Second, we extract all text using not one but two OCR engines for maximum accuracy...
> Third, we send the image and text to Google's most advanced vision-language model to understand the product...
> Fourth, we apply intelligent validation rules and calculate confidence scores for each field...
> Finally, we check against existing records to warn about potential duplicates...
>
> And voilà! Here we have a complete Item Master Database record with all the fields you'd need: barcode, category, brand, product name, weight, packaging, origin, and even marketing messages.
>
> Notice how each field has a confidence score - hover over any badge to see how confident our AI is in that extraction.
>
> If you're happy with the results, you can export to CSV or Excel with one click for easy import into any inventory or retail system.
>
> Want to see how it performs across hundreds of products? Let me switch to our evaluation dashboard...
>
> This system saves hours of manual work while improving data accuracy - a win-win for any business dealing with product information.
>
> Thank you, and I'd be happy to answer any questions!"

## Post-Demo
- Offer to share the GitHub repository
- Collect feedback for improvements
- Discuss potential extensions (mobile app, ERP integrations, etc.)