# FastAPI LangGraph Template

A minimal, production-ready FastAPI template with LangGraph integration. Built with modern Python practices and modular architecture for scalable AI applications.

## 🌟 Features

- **Clean Architecture**

  - FastAPI with async/await support and uvloop optimization
  - Modular route structure ready for expansion
  - Environment-based configuration system
  - Comprehensive structured logging with request context
  - Rate limiting with configurable rules per endpoint

- **AI & LLM Integration**

  - LangGraph integration for AI agent workflows
  - Langfuse for LLM observability and monitoring
  - Multiple LLM model support (GPT-4o, GPT-5 variants)
  - Streaming responses for real-time interactions
  - Automatic retry logic with exponential backoff

- **Developer Experience**
  - Single command deployment for all environments
  - Hot reload in development
  - Type hints throughout codebase
  - Comprehensive error handling
  - Docker support
  - Expandable route structure for future features

## 🚀 Quick Start

### Prerequisites

- **Python 3.13+** (recommended)
- **Git** for version control

### Installation

1. **Clone the repository:**

   ```bash
   git clone <your-repository-url>
   cd SERVCO
   ```

2. **Install Python dependencies:**

   ```bash
   # Using uv (recommended)
   pip install uv
   uv sync

   # Or using pip
   pip install -r requirements.txt
   ```

### Environment Configuration

1. **Create main environment file:**

   ```bash
   cp .env.example .env
   ```

2. **Configure your environment in `.env`:**

   ```bash
   # Set your environment
   APP_ENV=development

   # Required API Keys
   OPENAI_API_KEY=your-openai-api-key-here

   # Optional: Langfuse for monitoring
   LANGFUSE_PUBLIC_KEY=your-langfuse-public-key
   LANGFUSE_SECRET_KEY=your-langfuse-secret-key
   ```

3. **Create environment-specific configuration:**

   ```bash
   # For development
   cp .env.development.example .env.development

   # For production
   cp .env.production.example .env.production
   ```

4. **Customize environment files as needed:**
   - Edit `.env.development` for local development settings
   - Edit `.env.production` for production deployment

### Running the Application

**Single command for all environments:**

```bash
python run.py
```

The application will:

- Automatically detect your environment from `APP_ENV`
- Load the appropriate configuration files
- Start the server with environment-specific settings

**Access your application:**

- **API**: http://localhost:8000
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

### Environment Examples

**Development Mode:**

```bash
# .env
APP_ENV=development

# Automatically enables:
# - Debug logging with colored console output
# - Hot reload on code changes
# - Relaxed rate limits for testing
```

**Production Mode:**

```bash
# .env
APP_ENV=production

# Automatically enables:
# - Warning-level JSON logging
# - No hot reload for stability
# - Strict rate limits
```

## 🏗️ Architecture

### Modular Structure

```
app/
├── routes/          # API Endpoints (ready for expansion)
│   ├── auth_routes.py    # Authentication endpoints (placeholder)
│   ├── user_routes.py    # User management endpoints (placeholder)
│   ├── session_routes.py # Session management endpoints (placeholder)
│   └── chat_routes.py    # Chat endpoints (placeholder)
├── core/            # Core Configuration & Services
│   ├── config.py         # Environment configuration
│   ├── logging.py        # Structured logging
│   ├── limiter.py        # Rate limiting
│   ├── middleware.py     # Request middleware
│   └── langgraph/        # LangGraph AI agent integration
├── services/        # Business Logic Services
│   └── llm.py           # LLM service integration
├── shared/          # Shared Utilities
│   └── exceptions.py    # Custom exception classes
└── utils/           # Utility Functions
    ├── graph.py         # Graph processing utilities
    └── sanitization.py  # Input sanitization
```

### Key Components

1. **Routes**: FastAPI endpoints with placeholder structure for easy expansion
2. **Core**: Configuration, logging, and middleware
3. **Services**: Business logic with proper error handling
4. **Shared**: Common utilities and custom exceptions
5. **LangGraph**: AI agent workflows and LLM integration

## 🔧 Configuration

### Environment Variables Priority

The system loads configuration files in this order (highest to lowest priority):

1. `.env.{APP_ENV}.local` (e.g., `.env.development.local`)
2. `.env.{APP_ENV}` (e.g., `.env.development`)
3. `.env.local`
4. `.env`

### Required Environment Variables

```bash
# Core Configuration
APP_ENV=development                    # Environment: development, production, staging, test
OPENAI_API_KEY=your-api-key           # OpenAI API key for LLM

# Optional Configuration
LANGFUSE_PUBLIC_KEY=                  # Langfuse monitoring (optional)
LANGFUSE_SECRET_KEY=                  # Langfuse monitoring (optional)
DEBUG=false                           # Enable debug mode
LOG_LEVEL=INFO                        # Logging level
ALLOWED_ORIGINS=*                     # CORS allowed origins
```

## 🐳 Docker Deployment

### Using Docker Compose

1. **Build and run:**

   ```bash
   docker-compose up --build
   ```

2. **Environment-specific deployment:**

   ```bash
   # Development
   APP_ENV=development docker-compose up

   # Production
   APP_ENV=production docker-compose up
   ```

### Manual Docker Build

```bash
# Build image
docker build -t servco-app .

# Run container
docker run -p 8000:8000 --env-file .env servco-app
```

## 🔌 API Reference

### System Endpoints

- `GET /` - API information
- `GET /health` - Health check
- `GET /api/v1/health` - API health check
- `GET /docs` - Swagger UI documentation
- `GET /redoc` - ReDoc documentation

### Expandable Route Structure

The application includes placeholder routes ready for implementation:

- `GET /api/v1/auth/*` - Authentication endpoints (ready to implement)
- `GET /api/v1/users/*` - User management endpoints (ready to implement)
- `GET /api/v1/sessions/*` - Session management endpoints (ready to implement)
- `GET /api/v1/chat/*` - Chat endpoints (ready to implement)

## 🧪 Development

### Adding New Endpoints

1. **Choose the appropriate route file** in `app/routes/`
2. **Add your endpoint** following FastAPI patterns
3. **Import and use** shared exceptions from `app.shared.exceptions`
4. **Add rate limiting** using the limiter from `app.core.limiter`

Example:

```python
from fastapi import APIRouter
from app.core.limiter import limiter
from app.shared.exceptions import ValidationException

router = APIRouter()

@router.post("/example")
@limiter.limit("10 per minute")
async def example_endpoint():
    return {"message": "Hello World"}
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app

# Run specific test file
pytest tests/test_auth.py
```

### Code Quality

```bash
# Format code
black app/
isort app/

# Lint code
flake8 app/
mypy app/
```

## 🚀 Deployment

### Production Checklist

1. **Environment Configuration:**

   - Set `APP_ENV=production`
   - Configure production OpenAI API key
   - Set appropriate `ALLOWED_ORIGINS`

2. **Security:**

   - Enable HTTPS
   - Set up proper firewall rules
   - Use environment variables for secrets
   - Enable rate limiting

3. **Monitoring:**
   - Configure Langfuse for LLM monitoring
   - Set up log aggregation
   - Set up health check alerts

### Environment-Specific Deployment

```bash
# Staging
APP_ENV=staging python run.py

# Production
APP_ENV=production python run.py
```

## 🛠️ Troubleshooting

### Common Issues

1. **Port Already in Use:**

   ```bash
   # Find process using port 8000
   lsof -i :8000

   # Kill process
   kill -9 <PID>
   ```

2. **Import Errors:**

   ```bash
   # Reinstall dependencies
   pip install -r requirements.txt

   # Or with uv
   uv sync
   ```

3. **Environment Variables Not Loading:**
   - Check `.env` file exists and has correct format
   - Verify `APP_ENV` is set correctly
   - Ensure no spaces around `=` in env files

### Logging

View application logs:

```bash
# Development (console output)
python run.py

# Production (check log files)
tail -f logs/app.log
```

## 📚 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [Langfuse Documentation](https://langfuse.com/docs)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes and add tests
4. Run tests and ensure they pass
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
