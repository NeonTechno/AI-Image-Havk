# Deployment Guide

## Overview

This guide provides instructions for deploying the AI-Driven Image-to-Item Master Data Tool in various environments.

## Prerequisites

- Docker and Docker Compose (for containerized deployment)
- Node.js 18+ and npm (for frontend development)
- Python 3.12+ and pip (for backend development)
- PostgreSQL 15+ (for database)
- NVIDIA API key

## Local Development

### Using Docker Compose (Recommended)

1. Clone the repository
2. Copy `.env.example` to `.env` and fill in the required values:
   ```bash
   cp .env.example .env
   ```
   Edit `.env` to set your NVIDIA API key and database credentials.

3. Start the services:
   ```bash
   docker compose up
   ```

4. The application will be available at:
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs (if enabled)

### Manual Setup

#### Backend

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   ```bash
   cp ../.env.example .env
   # Edit .env with your configuration
   ```

5. Run database migrations (if using Alembic):
   ```bash
   alembic upgrade head
   ```

6. Start the backend server:
   ```bash
   uvicorn app.main:app --reload
   ```

#### Frontend

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Set up environment variables (create `.env.local` in frontend directory):
   ```bash
   echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local
   ```

4. Start the development server:
   ```bash
   npm run dev
   ```

## Production Deployment

### Option 1: Docker Compose (Simple Production)

1. Prepare a production `.env` file with secure values.
2. Use `docker compose -f docker-compose.yml up -d` to start in detached mode.
3. Consider using a reverse proxy (like Nginx) for SSL termination and load balancing.

### Option 2: Vercel (Frontend) + Railway/Render (Backend)

#### Frontend on Vercel

1. Push your frontend code to a Git repository.
2. Import the project in Vercel.
3. Set the environment variable `NEXT_PUBLIC_API_URL` to your backend URL.
4. Deploy.

#### Backend on Railway/Render

1. Push your backend code to a Git repository.
2. Create a new service on Railway/Render and connect your repository.
3. Set the following environment variables:
   - `DATABASE_URL`: Your PostgreSQL connection string
   - `NVIDIA_API_KEY`: Your NVIDIA API key
   - Any other variables from `.env`
4. Ensure the start command is: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
5. Deploy.

#### Database

- Use a managed PostgreSQL service (e.g., Supabase, ElephantSQL, or cloud provider's managed service).
- Ensure the database is accessible from your backend service.

### Option 3: Kubernetes (Advanced)

For Kubernetes deployment, you would need to create:
- Deployments for frontend and backend
- Services to expose the applications
- ConfigMaps and Secrets for environment variables
- PersistentVolumeClaims for database storage (if self-hosting)

This is beyond the scope of this guide, but the Dockerfiles provided can be used to build images for Kubernetes.

## Environment Variables

### Backend (`backend/.env`)

| Variable | Description | Example |
|----------|-------------|---------|
| DATABASE_URL | PostgreSQL connection string | `postgresql://user:password@localhost:5432/dbname` |
| GOOGLE_GEMINI_API_KEY | Google Gemini API key | `your_api_key_here` |
| UPLOAD_DIR | Directory for uploaded images | `./uploads` |
| MAX_UPLOAD_SIZE | Maximum upload size in bytes | `10485760` (10MB) |

### Frontend (`frontend/.env.local`)

| Variable | Description | Example |
|----------|-------------|---------|
| NEXT_PUBLIC_API_URL | Backend API URL | `http://localhost:8000` |

## Database Setup

### Manual PostgreSQL Setup

1. Install PostgreSQL 15+.
2. Create a database and user:
   ```sql
   CREATE DATABASE imdb;
   CREATE USER imdb_user WITH PASSWORD 'secure_password';
   GRANT ALL PRIVILEGES ON DATABASE imdb TO imdb_user;
   ```
3. Update the `DATABASE_URL` in your backend `.env` file:
   ```
   DATABASE_URL=postgresql://imdb_user:secure_password@localhost:5432/imdb
   ```

### Using Docker (Development Only)

The `docker-compose.yml` includes a PostgreSQL service that will automatically create a database named `imdb` with user `postgres` and password `postgres`.

## Verifying Deployment

1. Check that all services are running:
   ```bash
   docker compose ps
   ```

2. Test the backend health endpoint:
   ```bash
   curl http://localhost:8000/health
   ```
   Expected response: `{"status":"healthy"}`

3. Test the frontend by visiting http://localhost:3000 in your browser.

4. Try uploading an image and verifying the extraction works.

## Troubleshooting

### Common Issues

#### Backend Fails to Start
- Check that the PostgreSQL database is running and accessible.
- Verify the `DATABASE_URL` in `.env` is correct.
- Check backend logs: `docker compose logs backend`

#### Frontend Cannot Connect to Backend
- Verify `NEXT_PUBLIC_API_URL` in frontend `.env.local` is set correctly.
- Check that the backend is running and accessible from the frontend network.
- Check frontend logs: `docker compose logs frontend`

#### Image Upload Fails
- Check that the upload directory (`./uploads`) exists and is writable.
- Verify the file size is under the limit (default 10MB).
- Check backend logs for error messages.

#### AI Extraction Returns Empty Results
- Verify the Google Gemini API key is valid and has sufficient quota.
- Check that the image is clear and contains readable text.
- Backend logs will show any errors from the Gemini API.

## Scaling

### Horizontal Scaling

- **Backend**: Run multiple instances of the backend behind a load balancer. Ensure they share the same database.
- **Frontend**: The frontend is static and can be scaled via CDN (e.g., Vercel already does this).
- **Database**: Use read replicas or a managed database service with automatic scaling.

### Performance Optimization

1. **Backend**:
   - Enable caching for OCR results (if processing identical images frequently).
   - Use connection pooling for database connections.
   - Consider using async file processing to avoid blocking.

2. **Frontend**:
   - Enable Next.js caching and image optimization.
   - Use React.memo for expensive components.
   - Lazy load non-critical components.

3. **Database**:
   - Ensure proper indexing on frequently queried columns (barcode, brand).
   - Consider partitioning for large datasets.

## Monitoring and Logging

### Logging

- Backend logs are available via `docker compose logs backend` or in the console when running manually.
- Frontend logs can be viewed in the browser's developer console.

### Monitoring

- For production, consider setting up:
  - Health check endpoints (already implemented)
  - Request/response logging
  - Error tracking (e.g., Sentry)
  - Performance monitoring (e.g., Datadog, New Relic)

## Backup and Recovery

### Database Backup

```bash
# Using pg_dump
pg_dump -U postgres -h localhost -d imdb > imdb_backup.sql
```

### Database Restore

```bash
psql -U postgres -h localhost -d imdb < imdb_backup.sql
```

### File Backups

- Uploaded images are stored in the `./uploads` directory (relative to backend).
- Export files are stored in the `./exports` directory.
- Back up these directories as needed.

## Security Considerations

1. **Environment Variables**: Never commit `.env` files to version control.
2. **API Keys**: Keep Google Gemini API key secure and consider using a secrets manager in production.
3. **File Uploads**: 
   - Validate file types (only allow images).
   - Limit file size.
   - Scan uploaded files for malware (extensible).
4. **CORS**: Adjust CORS settings in production to restrict origins.
5. **Database**: Use strong passwords and consider enabling SSL connections.
6. **Updates**: Regularly update dependencies to patch security vulnerabilities.

## CI/CD

Consider setting up a CI/CD pipeline that:
1. Runs tests on pull requests.
2. Builds Docker images on merge to main.
3. Deploys to staging environment.
4. Runs integration tests.
5. Deploys to production on approval.

Example steps for a basic pipeline:
- Backend: Run `pytest`, build Docker image, push to registry.
- Frontend: Run `npm test`, build Next.js app, deploy to Vercel.
- Database: Run migrations as part of deployment.

## Support

For deployment issues, please refer to the troubleshooting section above or contact the development team.