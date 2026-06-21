# Sherlock AI Backend

AI-Powered Digital Evidence & Investigation Automation Platform

## Overview

Sherlock AI is a production-grade backend API built with **FastAPI** and **Supabase** for managing digital investigations. The platform automates evidence collection, OCR processing, entity extraction, timeline generation, and AI-powered investigation assistance.

## Tech Stack

- **FastAPI** - Modern, fast web framework for building APIs
- **Supabase** - Open-source Firebase alternative with PostgreSQL
- **Python 3.14** - Latest Python version
- **Uvicorn** - ASGI server for production deployment
- **Pydantic** - Data validation using Python type annotations

## Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── config/
│   │   ├── __init__.py
│   │   ├── database.py          # Supabase connection
│   │   └── settings.py          # Configuration & environment variables
│   ├── models/
│   │   ├── __init__.py
│   │   └── case.py              # Case data model
│   ├── routes/
│   │   ├── __init__.py
│   │   └── cases.py             # Case REST API endpoints
│   ├── services/
│   │   ├── __init__.py
│   │   └── case_service.py      # Business logic layer
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── case_schema.py       # Pydantic request/response schemas
│   ├── middleware/
│   │   ├── __init__.py
│   │   └── cors.py              # CORS configuration
│   └── main.py                  # FastAPI application entry point
├── .env                         # Environment variables
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## Architecture

### Layered Architecture

```
┌─────────────────────────────────────┐
│         FastAPI Routes              │  (API Endpoints)
├─────────────────────────────────────┤
│         Services Layer              │  (Business Logic)
├─────────────────────────────────────┤
│        Schemas/Models               │  (Data Validation)
├─────────────────────────────────────┤
│         Config/Database             │  (Data Access)
├─────────────────────────────────────┤
│          Supabase                   │  (PostgreSQL)
└─────────────────────────────────────┘
```

### Component Details

#### Config Module (`app/config/`)
- **database.py**: Singleton Supabase client with connection pooling
- **settings.py**: Centralized configuration from environment variables

#### Models Module (`app/models/`)
- **case.py**: ORM-like model for case entities with serialization methods

#### Schemas Module (`app/schemas/`)
- **case_schema.py**: Pydantic models for request validation and response documentation

#### Services Module (`app/services/`)
- **case_service.py**: Business logic with CRUD operations and error handling

#### Routes Module (`app/routes/`)
- **cases.py**: RESTful endpoints with proper HTTP methods and status codes

#### Middleware Module (`app/middleware/`)
- **cors.py**: CORS configuration for cross-origin requests

## Installation & Setup

### Prerequisites

- Python 3.14+
- pip package manager
- Windows/macOS/Linux
- Supabase account with project credentials

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Create a `.env` file in the `backend/` directory:

```env
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-anon-key
ENVIRONMENT=development
```

**Get your credentials:**
1. Go to [Supabase Dashboard](https://app.supabase.com)
2. Select your project
3. Go to Settings → API
4. Copy the Project URL and anon key

### 3. Verify Supabase Setup

Ensure your Supabase project has a `cases` table with these columns:

```sql
CREATE TABLE cases (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    title TEXT NOT NULL,
    description TEXT NOT NULL,
    status TEXT DEFAULT 'open',
    created_at TIMESTAMP DEFAULT NOW()
);

-- Create index for faster queries
CREATE INDEX idx_cases_status ON cases(status);
CREATE INDEX idx_cases_created_at ON cases(created_at DESC);
```

## Running the Application

### Development Server

```bash
cd backend
uvicorn app.main:app --reload
```

The server will start at `http://localhost:8000`

### Production Server

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

## API Documentation

### Interactive Documentation

Once the server is running:

- **Swagger UI**: http://localhost:8000/api/docs
- **ReDoc**: http://localhost:8000/api/redoc
- **OpenAPI Schema**: http://localhost:8000/api/openapi.json

### Base URL

All endpoints are prefixed with `/api/v1`

## Endpoints

### Health Check

#### Health Status
```
GET /health
```
**Response (200):**
```json
{
  "status": "healthy",
  "message": "Sherlock AI API is running",
  "version": "1.0.0"
}
```

### Cases Management

#### Get All Cases
```
GET /api/v1/cases?limit=100&offset=0
```
**Query Parameters:**
- `limit`: Number of cases (1-1000, default: 100)
- `offset`: Pagination offset (default: 0)

**Response (200):**
```json
{
  "data": [
    {
      "id": "123e4567-e89b-12d3-a456-426614174000",
      "title": "Evidence Analysis - Case #001",
      "description": "Digital evidence analysis for fraud investigation",
      "status": "open",
      "created_at": "2026-06-21T12:00:00Z"
    }
  ],
  "count": 1
}
```

#### Get Specific Case
```
GET /api/v1/cases/{case_id}
```
**Path Parameters:**
- `case_id`: UUID of the case

**Response (200):**
```json
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "title": "Evidence Analysis - Case #001",
  "description": "Digital evidence analysis for fraud investigation",
  "status": "open",
  "created_at": "2026-06-21T12:00:00Z"
}
```

**Response (404):**
```json
{
  "detail": "Case with ID {case_id} not found"
}
```

#### Create Case
```
POST /api/v1/cases
```
**Request Body:**
```json
{
  "title": "Evidence Analysis - Case #001",
  "description": "Digital evidence analysis for fraud investigation",
  "status": "open"
}
```

**Response (201):**
```json
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "title": "Evidence Analysis - Case #001",
  "description": "Digital evidence analysis for fraud investigation",
  "status": "open",
  "created_at": "2026-06-21T12:00:00Z"
}
```

**Response (400):**
```json
{
  "detail": [
    {
      "loc": ["body", "title"],
      "msg": "field required",
      "type": "value_error.missing"
    }
  ]
}
```

#### Update Case
```
PUT /api/v1/cases/{case_id}
```
**Request Body (all fields optional):**
```json
{
  "title": "Updated Title",
  "description": "Updated description",
  "status": "closed"
}
```

**Response (200):**
```json
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "title": "Updated Title",
  "description": "Updated description",
  "status": "closed",
  "created_at": "2026-06-21T12:00:00Z"
}
```

#### Delete Case
```
DELETE /api/v1/cases/{case_id}
```
**Response (204):** No Content

#### Search Cases
```
GET /api/v1/cases/search/query?q=search_term&limit=100
```
**Query Parameters:**
- `q`: Search query (searches title and description)
- `limit`: Maximum results (1-1000, default: 100)

**Response (200):**
```json
{
  "data": [
    {
      "id": "123e4567-e89b-12d3-a456-426614174000",
      "title": "Evidence Analysis - Case #001",
      "description": "Digital evidence analysis for fraud investigation",
      "status": "open",
      "created_at": "2026-06-21T12:00:00Z"
    }
  ],
  "count": 1
}
```

## Error Handling

All errors follow a consistent format:

```json
{
  "error": "Error Type",
  "detail": "Detailed error message",
  "status_code": 400
}
```

### Common Status Codes

| Code | Meaning |
|------|---------|
| 200 | OK - Successful GET request |
| 201 | Created - Successful POST request |
| 204 | No Content - Successful DELETE request |
| 400 | Bad Request - Invalid parameters |
| 404 | Not Found - Resource doesn't exist |
| 500 | Server Error - Internal error |

## Future Module Architecture

The architecture supports easy addition of new modules:

### Evidence Upload Module
```
app/
├── routes/evidence.py
├── services/evidence_service.py
├── schemas/evidence_schema.py
└── models/evidence.py
```

### OCR Processing Module
```
app/
├── routes/ocr.py
├── services/ocr_service.py
├── schemas/ocr_schema.py
└── services/external/ocr_provider.py
```

### Entity Extraction Module
```
app/
├── routes/entities.py
├── services/entity_service.py
├── schemas/entity_schema.py
└── services/external/nlp_provider.py
```

### Timeline Generation Module
```
app/
├── routes/timeline.py
├── services/timeline_service.py
├── schemas/timeline_schema.py
```

### Investigation Copilot Module
```
app/
├── routes/copilot.py
├── services/copilot_service.py
├── schemas/copilot_schema.py
└── services/external/llm_provider.py
```

## Best Practices Implemented

### ✅ Code Organization
- Clear separation of concerns (routes, services, models, schemas)
- Modular structure for easy feature additions
- DRY (Don't Repeat Yourself) principles

### ✅ API Design
- RESTful endpoint design
- Consistent error handling
- Comprehensive API documentation
- Proper HTTP status codes

### ✅ Data Validation
- Pydantic models for request validation
- Type hints for all functions
- Example data in schema documentation

### ✅ Configuration
- Environment-based configuration
- Secure credential management
- Flexible settings

### ✅ Error Handling
- Global exception handlers
- Meaningful error messages
- Proper HTTP status codes

### ✅ CORS Support
- Configurable CORS origins
- Support for cross-origin requests
- Production-ready configuration

### ✅ Database Connection
- Singleton pattern for Supabase client
- Connection pooling
- Error handling for connection issues

### ✅ Logging & Monitoring
- Startup/shutdown event logging
- Request/response validation
- Error tracking

## Development Workflow

### Adding a New Endpoint

1. **Create Schema** (`app/schemas/new_feature_schema.py`)
   ```python
   class NewFeatureSchema(BaseModel):
       field: str
   ```

2. **Create Service** (`app/services/new_feature_service.py`)
   ```python
   class NewFeatureService:
       @staticmethod
       def create_item(data: NewFeatureSchema):
           # Business logic
           pass
   ```

3. **Create Route** (`app/routes/new_feature.py`)
   ```python
   @router.post("/items")
   async def create_item(data: NewFeatureSchema):
       return NewFeatureService.create_item(data)
   ```

4. **Register Route** in `app/main.py`
   ```python
   app.include_router(new_feature.router, prefix=settings.API_PREFIX)
   ```

## Troubleshooting

### Import Errors on Windows
If you encounter import issues:
```bash
# Ensure you're in the backend directory
cd backend
# Re-install packages
pip install -r requirements.txt --force-reinstall
```

### Supabase Connection Failed
1. Verify `.env` file exists in `backend/` directory
2. Check Supabase credentials are correct
3. Ensure Supabase project is active
4. Check internet connection

### Port Already in Use
```bash
# Use a different port
uvicorn app.main:app --reload --port 8001
```

### CORS Errors
Update `CORS_ORIGINS` in `.env`:
```env
CORS_ORIGINS=["http://localhost:3000", "http://your-frontend-url"]
```

## Performance Optimization Tips

1. **Database Indexing**: Create indexes on frequently queried columns
2. **Pagination**: Always use pagination for large result sets
3. **Caching**: Consider adding Redis for frequently accessed data
4. **Connection Pooling**: Already implemented in Supabase client
5. **Async Operations**: All endpoints are async-ready

## Security Considerations

- ✅ Environment variables for sensitive data
- ✅ CORS properly configured
- ✅ Input validation with Pydantic
- ✅ SQL injection prevention (Supabase ORM)
- ⚠️ TODO: Add authentication (JWT)
- ⚠️ TODO: Add rate limiting
- ⚠️ TODO: Add request logging/audit trail

## Deployment

### Docker Deployment

```dockerfile
FROM python:3.14-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Environment Variables for Production
```env
ENVIRONMENT=production
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-anon-key
CORS_ORIGINS=["https://your-frontend-domain"]
```

## Contributing

1. Follow the project structure
2. Add proper type hints
3. Include docstrings for all functions
4. Update API documentation
5. Test all endpoints before committing

## License

MIT License - See LICENSE file for details

## Support

For issues and questions, contact the development team or create an issue in the repository.

---

**Sherlock AI Backend** | v1.0.0 | AI-Powered Digital Evidence & Investigation Automation Platform
