# Quick Start Guide

## Prerequisites
- Docker and Docker Compose installed
- Or Node.js 20+ and Python 3.14+ for local development

## 🚀 Start Everything with Docker Compose (Recommended)

```bash
# Navigate to project root
cd django-microservices

# Build and start all services
docker-compose up --build

# Wait for all services to start (about 1-2 minutes)
```

Then open:
- **Frontend Dashboard**: http://localhost:5173
- **Catalog API**: http://localhost:8001/products/
- **Orders API**: http://localhost:8002/orders/
- **Users API**: http://localhost:8003/users/

## 📱 Using the Frontend

1. Go to http://localhost:5173
2. Click on **Products** tab to manage products
3. Click on **Orders** tab to manage orders
4. Click on **Users** tab to manage users

Each tab allows you to:
- **View** all items in a table
- **Create** new items using the form
- **Update** items (Products and Users)
- **Delete** items

## 🔧 Local Development Setup

If you prefer to run services locally:

### Setup Services
```bash
# From project root, install dependencies
pip install -r requirements.txt

# In Terminal 1 - Catalog Service
cd Services/catalog
python manage.py runserver 8001

# In Terminal 2 - Orders Service
cd Services/orders
set CATALOG_SERVICE_URL=http://127.0.0.1:8001  # Windows
# export CATALOG_SERVICE_URL=http://127.0.0.1:8001  # Linux/Mac
python manage.py runserver 8002

# In Terminal 3 - Users Service
cd Services/users
python manage.py runserver 8003

# In Terminal 4 - Frontend
cd Frontend
npm install
npm run dev
```

## 📊 Test the APIs

### Quick API Test (Windows)
```bash
# In Command Prompt
test-services.bat
```

### Quick API Test (Linux/Mac)
```bash
bash test-services.sh
```

### Manual API Test Examples

```bash
# Get all products
curl http://localhost:8001/products/

# Create a product
curl -X POST http://localhost:8001/products/ \
  -H "Content-Type: application/json" \
  -d "{\"name\": \"Gaming Mouse\", \"price\": 49.99}"

# Get all orders
curl http://localhost:8002/orders/

# Create an order
curl -X POST http://localhost:8002/orders/ \
  -H "Content-Type: application/json" \
  -d "{\"product_id\": 1, \"quantity\": 2}"

# Get all users
curl http://localhost:8003/users/

# Create a user
curl -X POST http://localhost:8003/users/ \
  -H "Content-Type: application/json" \
  -d "{\"username\": \"alice\", \"email\": \"alice@example.com\", \"first_name\": \"Alice\", \"last_name\": \"Smith\"}"
```

## 🛑 Stop Services

### Docker Compose
```bash
# Stop all services
docker-compose down

# Stop and remove all data
docker-compose down -v
```

### Local Services
Press `Ctrl+C` in each terminal

## 📝 Sample Data

The services come pre-populated with sample data:

### Products (Catalog)
1. Gaming Mouse - $299.99
2. Mechanical Keyboard - $799.99
3. Gaming Headset - $499.99

### Users
1. john_doe - john@example.com
2. jane_smith - jane@example.com

### Orders
(Empty - create via frontend or API)

## 🐛 Troubleshooting

### Services won't start
- Check if ports 8001, 8002, 8003, 5173 are available
- Try: `docker-compose down -v && docker-compose up --build`

### Frontend can't reach backend
- Check if services are running: `docker-compose ps`
- Check CORS settings in Django settings.py
- Verify service URLs in `Frontend/src/api.js`

### CORS errors
- Ensure all services are running
- Check browser console for exact error
- Verify CORS_ALLOWED_ORIGINS in service settings

### Database errors
- Repositories use in-memory storage, no database needed
- If issues persist, delete container data: `docker-compose down -v`

## 📚 Documentation

- **Full README**: See [README.md](README.md)
- **Implementation Details**: See [IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md)
- **Frontend**: See [Frontend/README.md](Frontend/README.md)

## 🎯 Next Steps

1. ✅ Explore the frontend dashboard
2. ✅ Create some products, orders, and users
3. ✅ Test the API endpoints directly
4. ✅ Check the logs: `docker-compose logs -f <service_name>`
5. ✅ Review the code and repositories
6. ✅ Plan database migration when ready

## 💡 Tips

- Use the frontend for easy CRUD operations
- Use curl/Postman for direct API testing
- Check Docker logs for debugging: `docker-compose logs`
- Services communicate via Docker network automatically
- Repositories can be easily swapped for database models

---

**Ready to start?** Run: `docker-compose up --build` 🚀
