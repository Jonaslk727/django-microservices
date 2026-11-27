# Dependencies Reference

## Backend Dependencies (Python)

### Core Framework
- **Django 6.1.3** - Web framework
- **djangorestframework 3.18.3** - REST API framework
- **django-cors-headers 4.3.1** - CORS support

### Support Libraries
- **asgiref 3.13.0** - ASGI server
- **requests 2.34.2** - HTTP client (for inter-service communication)
- **sqlparse 0.6.1** - SQL parser
- **tzdata 2026.6** - Timezone data
- **urllib3 2.8.0** - HTTP client library
- **certifi 2026.11.20** - Certificate validation
- **charset-normalizer 3.5.3** - Charset detection
- **idna 3.20** - Internationalized domain names

### Installation

```bash
pip install -r requirements.txt
```

### Complete requirements.txt
```
asgiref==3.13.0
certifi==2026.11.20
charset-normalizer==3.5.3
Django==6.1.3
djangorestframework==3.18.3
django-cors-headers==4.3.1
idna==3.20
requests==2.34.2
sqlparse==0.6.1
tzdata==2026.6
urllib3==2.8.0
```

## Frontend Dependencies (Node.js)

### Production
- **vue 3.3.4** - Frontend framework
- **axios 1.5.0** - HTTP client

### Development
- **@vitejs/plugin-vue 4.3.4** - Vite Vue plugin
- **vite 4.4.9** - Build tool and dev server

### Installation

```bash
cd Frontend
npm install
```

### Complete package.json
```json
{
  "dependencies": {
    "vue": "^3.3.4",
    "axios": "^1.5.0"
  },
  "devDependencies": {
    "@vitejs/plugin-vue": "^4.3.4",
    "vite": "^4.4.9"
  }
}
```

## Runtime Requirements

### Docker
- **Docker** - Container platform
  - Version: 20.10+ recommended
  - Install: https://docs.docker.com/get-docker/

- **Docker Compose** - Orchestration
  - Version: 1.29+ recommended
  - Installed with Docker Desktop

### Python (for local development)
- **Python 3.14** - Python runtime
  - Download: https://www.python.org/downloads/
  - Virtual environment recommended

### Node.js (for local frontend development)
- **Node.js 20+** - JavaScript runtime
  - Download: https://nodejs.org/
  - npm: Included with Node.js
- **npm 10+** - Package manager

## System Requirements

### Minimum Specifications
- **CPU**: 2 cores
- **RAM**: 2GB
- **Disk**: 2GB free space
- **OS**: Linux, macOS, Windows 10/11

### Recommended Specifications
- **CPU**: 4+ cores
- **RAM**: 4GB+
- **Disk**: 5GB free space
- **OS**: Linux (Ubuntu 20.04+), macOS, Windows 11

## Ports Used

| Service | Port | Protocol |
|---------|------|----------|
| Catalog | 8001 | HTTP |
| Orders | 8002 | HTTP |
| Users | 8003 | HTTP |
| Frontend | 5173 | HTTP |

**Note**: Ensure these ports are available on your system.

## Optional Dependencies (for future enhancements)

### Database
- **psycopg2** - PostgreSQL adapter
- **mysqlclient** - MySQL adapter
- **sqlalchemy** - ORM (alternative to Django ORM)

### Authentication
- **djangorestframework-simplejwt** - JWT tokens
- **django-oauth-toolkit** - OAuth2

### Message Queue
- **celery** - Async task queue
- **redis** - Cache and message broker
- **pika** - RabbitMQ client

### Testing
- **pytest** - Testing framework
- **pytest-django** - Django pytest plugin
- **coverage** - Code coverage
- **faker** - Fake data generation

### Monitoring
- **sentry-sdk** - Error tracking
- **prometheus-client** - Metrics collection

### Documentation
- **drf-spectacular** - OpenAPI/Swagger
- **mkdocs** - Static site generator

## Installation Instructions

### Quick Setup (Docker)

```bash
# Clone repository
git clone <repository-url>
cd django-microservices

# Build and run with Docker Compose
docker-compose up --build
```

### Local Development Setup

```bash
# Install Python dependencies
pip install -r requirements.txt

# Frontend setup
cd Frontend
npm install
cd ..

# Run services (each in separate terminal)
cd Services/catalog
python manage.py runserver 8001

cd Services/orders
export CATALOG_SERVICE_URL=http://127.0.0.1:8001  # Linux/Mac
# set CATALOG_SERVICE_URL=http://127.0.0.1:8001  # Windows CMD
python manage.py runserver 8002

cd Services/users
python manage.py runserver 8003

cd Frontend
npm run dev
```

## Troubleshooting

### Python-related issues
```bash
# Check Python version
python --version  # Should be 3.14+

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate  # Windows

# Reinstall dependencies
pip install --upgrade -r requirements.txt
```

### Node-related issues
```bash
# Check Node and npm version
node --version  # Should be 20+
npm --version   # Should be 10+

# Clear npm cache
npm cache clean --force

# Reinstall packages
rm -rf node_modules package-lock.json
npm install
```

### Docker issues
```bash
# Check Docker version
docker --version
docker-compose --version

# Clean up Docker
docker-compose down -v
docker system prune

# Rebuild
docker-compose up --build
```

### Port conflicts
```bash
# Find process using port (Linux/Mac)
lsof -i :8001

# Find process using port (Windows)
netstat -ano | findstr :8001

# Kill process (Linux/Mac)
kill -9 <PID>

# Kill process (Windows)
taskkill /PID <PID> /F
```

## Version Compatibility

### Tested Versions
- **Python**: 3.14.x
- **Django**: 6.1.3
- **Node.js**: 20.x, 21.x
- **Docker**: 20.10+, 24.x
- **Docker Compose**: 1.29+, 2.x

### Browser Compatibility (Frontend)
- Chrome/Chromium: 90+
- Firefox: 88+
- Safari: 14+
- Edge: 90+

## Security Notes

⚠️ **Important**: 
- Never commit `requirements-lock.txt` with pinned versions without testing
- Keep Django and dependencies updated for security patches
- Use environment variables for sensitive data
- Enable HTTPS in production
- Implement proper authentication (JWT, OAuth2)

## Update Procedure

### Updating Python Dependencies
```bash
# Check for updates
pip list --outdated

# Update specific package
pip install --upgrade django

# Update all packages
pip install --upgrade -r requirements.txt
```

### Updating Node Dependencies
```bash
# Check for updates
npm outdated

# Update specific package
npm install vue@latest

# Update all packages
npm update
```

## Documentation Links

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [Vue.js Documentation](https://vuejs.org/)
- [Vite Documentation](https://vitejs.dev/)
- [Axios Documentation](https://axios-http.com/)
- [Docker Documentation](https://docs.docker.com/)

---

For the most up-to-date information, check the README.md and individual service documentation.
