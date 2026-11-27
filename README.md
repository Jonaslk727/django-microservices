# Django Microservices Project

A complete microservices architecture using Django REST Framework with three services (Catalog, Orders, Users) and a Vue.js frontend.

## Project Structure

```
django-microservices/
├── Services/
│   ├── catalog/          # Product Catalog Service (port 8001)
│   │   ├── config/
│   │   ├── products/
│   │   │   ├── views.py
│   │   │   ├── repository.py
│   │   │   └── ...
│   │   ├── Dockerfile
│   │   └── manage.py
│   ├── orders/           # Orders Service (port 8002)
│   │   ├── config/
│   │   ├── orders/
│   │   │   ├── views.py
│   │   │   ├── repository.py
│   │   │   └── ...
│   │   ├── Dockerfile
│   │   └── manage.py
│   └── users/            # Users Service (port 8003)
│       ├── config/
│       ├── users/
│       │   ├── views.py
│       │   ├── repository.py
│       │   └── ...
│       ├── Dockerfile
│       └── manage.py
├── Frontend/             # Vue.js Frontend (port 5173)
│   ├── src/
│   │   ├── views/
│   │   ├── App.vue
│   │   ├── main.js
│   │   └── api.js
│   ├── Dockerfile
│   ├── package.json
│   ├── vite.config.js
│   └── index.html
├── compose.yaml          # Docker Compose configuration
├── requirements.txt      # Python dependencies
└── README.md
```

## Services Overview

### Catalog Service (Port 8001)
- **Base URL**: `http://localhost:8001`
- **Endpoints**:
  - `GET /products/` - Get all products
  - `POST /products/` - Create a new product
  - `GET /products/<id>/` - Get product by ID
  - `PUT /products/<id>/` - Update product
  - `DELETE /products/<id>/` - Delete product

### Orders Service (Port 8002)
- **Base URL**: `http://localhost:8002`
- **Endpoints**:
  - `GET /orders/` - Get all orders
  - `POST /orders/` - Create a new order
  - `GET /orders/<id>/` - Get order by ID
  - `PUT /orders/<id>/` - Update order status
  - `DELETE /orders/<id>/` - Delete order
- **Notes**: Integrates with Catalog Service to validate products

### Users Service (Port 8003)
- **Base URL**: `http://localhost:8003`
- **Endpoints**:
  - `GET /users/` - Get all users
  - `POST /users/` - Create a new user
  - `GET /users/<id>/` - Get user by ID
  - `PUT /users/<id>/` - Update user
  - `DELETE /users/<id>/` - Delete user

### Frontend (Port 5173)
- **Base URL**: `http://localhost:5173`
- Built with Vue.js 3 and Vite
- Provides a dashboard to manage Products, Orders, and Users
- Uses Axios for API calls

## Getting Started

### Prerequisites
- Docker and Docker Compose
- Node.js 20+ (for local frontend development)
- Python 3.14+ (for local service development)

### Running with Docker Compose

1. Clone the repository
```bash
cd django-microservices
```

2. Build and start all services
```bash
docker-compose up --build
```

3. Access the services:
   - Frontend: http://localhost:5173
   - Catalog API: http://localhost:8001
   - Orders API: http://localhost:8002
   - Users API: http://localhost:8003

### Running Individual Services Locally

#### Catalog Service
```bash
cd Services/catalog
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r ../../requirements.txt
python manage.py runserver 8001
```

#### Orders Service
```bash
cd Services/orders
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r ../../requirements.txt
export CATALOG_SERVICE_URL=http://127.0.0.1:8001
python manage.py runserver 8002
```

#### Users Service
```bash
cd Services/users
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r ../../requirements.txt
python manage.py runserver 8003
```

#### Frontend
```bash
cd Frontend
npm install
npm run dev
```

## API Examples

### Create a Product
```bash
curl -X POST http://localhost:8001/products/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Laptop", "price": 999.99}'
```

### Create an Order
```bash
curl -X POST http://localhost:8002/orders/ \
  -H "Content-Type: application/json" \
  -d '{"product_id": 1, "quantity": 2}'
```

### Create a User
```bash
curl -X POST http://localhost:8003/users/ \
  -H "Content-Type: application/json" \
  -d '{"username": "john_doe", "email": "john@example.com", "first_name": "John", "last_name": "Doe"}'
```

## Architecture

Each service follows a consistent pattern:

1. **Views** - Handle HTTP requests and responses
2. **Repository** - In-memory data storage using Python lists
3. **Models** - (Optional) Can be extended with Django ORM models

The in-memory repositories are suitable for demonstration. For production, consider:
- Using Django ORM with a proper database (PostgreSQL, MySQL, etc.)
- Implementing caching layers (Redis)
- Adding message queues (RabbitMQ, Kafka) for async operations

## CORS Configuration

All services are configured to accept requests from the frontend and other services:
- `http://localhost:5173` - Local frontend dev server
- `http://frontend:5173` - Frontend container
- `http://localhost:3000` - Alternative dev port
- `http://localhost:8080` - Alternative dev port

## Technologies

- **Backend**: Django 6.1.3, Django REST Framework 3.18.3
- **Frontend**: Vue.js 3.3.4, Vite 4.4.9, Axios 1.5.0
- **Containerization**: Docker & Docker Compose
- **Communication**: HTTP/JSON

## Development

### Adding a New Service

1. Create a new directory under `Services/`
2. Set up Django project structure
3. Implement views and repository
4. Create Dockerfile
5. Add service to `compose.yaml`
6. Update settings.py ALLOWED_HOSTS

### Extending the Frontend

1. Create new Vue components in `src/views/`
2. Add API calls in `src/api.js`
3. Import and use in `src/App.vue`

## Troubleshooting

### Services can't communicate
- Check if all containers are on the same network
- Verify service names in environment variables and compose.yaml
- Ensure ports are correctly mapped

### CORS errors in frontend
- Verify CORS_ALLOWED_ORIGINS in service settings.py
- Check if corsheaders middleware is installed
- Ensure frontend URL matches the allowed origins

### Port conflicts
- Change port mappings in compose.yaml
- Update frontend API URLs in api.js

## License

MIT
