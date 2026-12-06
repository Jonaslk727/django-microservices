# System Architecture

## Overview Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                     DOCKER COMPOSE NETWORK                       │
│                      (microservices)                              │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐
│  │   FRONTEND       │  │   CATALOG        │  │   ORDERS         │
│  │   (Vue.js 3)     │  │   SERVICE        │  │   SERVICE        │
│  │   Port 5173      │  │   Port 8001      │  │   Port 8002      │
│  │                  │  │                  │  │                  │
│  │ - Products Tab   │  │ ┌──────────────┐ │  │ ┌──────────────┐ │
│  │ - Orders Tab     │  │ │  Repository  │ │  │ │  Repository  │ │
│  │ - Users Tab      │  │ │  (Products   │ │  │ │  (Orders     │ │
│  │                  │  │ │   List)      │ │  │ │   List)      │ │
│  │ ┌──────────────┐ │  │ └──────────────┘ │  │ └──────────────┘ │
│  │ │   api.js     │ │  │                  │  │                  │
│  │ │ - Axios      │◄──┼──GET /products/  │  │ ┌──────────────┐ │
│  │ │ - 3 clients  │   │ POST /products/  │  │ │  Calls →     │ │
│  │ └──────────────┘ │  │ PUT /products/   │  │ │ Catalog API  │ │
│  │                  │  │ DELETE /products/│  │ │ to validate  │ │
│  │                  │  │                  │  │ │ products     │ │
│  │                  │  │                  │  │ └──────────────┘ │
│  │                  │  │                  │  │                  │
│  │                  │  │                  │  │ GET /orders/     │
│  │                  │  │                  │  │ POST /orders/    │
│  │                  │  │                  │  │ PUT /orders/     │
│  │                  │  │                  │  │ DELETE /orders/  │
│  └──────────────────┘  └──────────────────┘  └──────────────────┘
│         ▲                      ▲                      ▲
│         │                      │                      │
│         │ HTTP                 │ HTTP                 │ HTTP
│         │ Requests             │ Requests             │ Requests
│         └──────────────────────┴──────────────────────┘
│                                                                   │
│  ┌──────────────────────────────────────────────────────────────┐
│  │                 USERS SERVICE (Port 8003)                     │
│  │                                                                │
│  │              ┌──────────────────────┐                         │
│  │              │  Repository          │                         │
│  │              │  (Users List)        │                         │
│  │              └──────────────────────┘                         │
│  │                                                                │
│  │              GET /users/                                      │
│  │              POST /users/                                     │
│  │              PUT /users/<id>/                                 │
│  │              DELETE /users/<id>/                              │
│  │                                                                │
│  └──────────────────────────────────────────────────────────────┘
│                                                                   │
└─────────────────────────────────────────────────────────────────┘

                     HOST MACHINE
              (Windows/Linux/Mac)

              Port Mappings:
              - 8001:8001 (Catalog)
              - 8002:8002 (Orders)
              - 8003:8003 (Users)
              - 5173:5173 (Frontend)
```

## Microservices Communication Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                        FRONTEND (Vue.js)                         │
│                      http://localhost:5173                       │
└─────────────────────────────────────────────────────────────────┘
                              │
                    ┌─────────┼─────────┐
                    │         │         │
                    ▼         ▼         ▼
           ┌──────────────┐ ┌──────────────┐ ┌──────────────┐
           │  Products    │ │  Orders      │ │  Users       │
           │  API         │ │  API         │ │  API         │
           │  :8001       │ │  :8002       │ │  :8003       │
           └──────────────┘ └──────────────┘ └──────────────┘
                    │             │                 │
                    └──────────────┼─────────────────┘
                                   │
                        Request Processing
                                   │
                    ┌──────────────┴─────────────────┐
                    │                                │
              ┌─────▼──────┐                   ┌──────▼─────┐
              │   View      │                   │ Repository │
              │   Layer     │                   │   Layer    │
              └─────┬──────┘                   └──────┬─────┘
                    │                                │
              ┌─────▼──────────────────────────────┐ │
              │  Validation & Processing           │◄─┘
              │  - Input validation                │
              │  - Business logic                  │
              │  - Service integration             │
              └─────┬──────────────────────────────┘
                    │
                    ▼
         ┌────────────────────────┐
         │ HTTP Response           │
         │ (JSON + Status Code)    │
         └────────────────────────┘
                    │
                    ▼
         ┌────────────────────────┐
         │ Frontend Updates UI     │
         │ - Updates table         │
         │ - Shows errors          │
         │ - Refresh data          │
         └────────────────────────┘
```

## Service Architecture Details

### Each Microservice Structure

```
Services/
├── <service_name>/
│   ├── config/                    # Django project config
│   │   ├── __init__.py
│   │   ├── settings.py            # Django settings
│   │   │   ├── ALLOWED_HOSTS
│   │   │   ├── INSTALLED_APPS
│   │   │   ├── MIDDLEWARE
│   │   │   └── CORS_ALLOWED_ORIGINS
│   │   ├── urls.py                # URL routing
│   │   ├── wsgi.py                # WSGI app
│   │   └── asgi.py                # ASGI app
│   │
│   ├── <app_name>/                # Django app
│   │   ├── __init__.py
│   │   ├── views.py               # API endpoints
│   │   ├── repository.py           # Data storage (NEW)
│   │   ├── models.py              # Django models
│   │   ├── serializers.py         # (Optional)
│   │   ├── urls.py                # (Optional)
│   │   ├── admin.py
│   │   ├── apps.py
│   │   └── migrations/
│   │
│   ├── manage.py                  # Django CLI
│   ├── Dockerfile                 # Container config
│   └── db.sqlite3                 # (Dev only)
```

### Repository Pattern (In-Memory)

```python
# Example: ProductRepository

class ProductRepository:
    def __init__(self):
        # In-memory storage - Python list
        self.products = [
            {"id": 1, "name": "...", "price": ...},
            {"id": 2, "name": "...", "price": ...},
        ]
        self.next_id = 3
    
    # CRUD Operations
    def get_all() → List[Product]
    def get_by_id(id) → Product | None
    def create(name, price) → Product
    def update(id, name, price) → Product | None
    def delete(id) → bool
```

### View Layer - Request Handling

```python
# Example: views.py

@api_view(["GET", "POST"])
def get_products(request):
    if request.method == "GET":
        return Response(repository.get_all())
    elif request.method == "POST":
        # Validate input
        # Call repository.create()
        # Return 201 Created

@api_view(["GET", "PUT", "DELETE"])
def get_product(request, product_id):
    if request.method == "GET":
        return Response(repository.get_by_id(product_id))
    elif request.method == "PUT":
        return Response(repository.update(...))
    elif request.method == "DELETE":
        return Response(status=204)
```

## Frontend Architecture

```
Frontend/
├── src/
│   ├── App.vue                    # Main component
│   │   └── Tab Navigation
│   │       ├── Products
│   │       ├── Orders
│   │       └── Users
│   │
│   ├── views/
│   │   ├── ProductsView.vue       # CRUD UI
│   │   ├── OrdersView.vue         # CRUD UI
│   │   └── UsersView.vue          # CRUD UI
│   │       ├── Form Component
│   │       ├── Table Component
│   │       ├── Modal Component
│   │       └── Axios Requests
│   │
│   ├── api.js                     # API Clients
│   │   ├── catalogAPI             # Port 8001
│   │   ├── ordersAPI_client       # Port 8002
│   │   └── usersAPI_client        # Port 8003
│   │
│   └── main.js                    # App entry
│
├── Dockerfile                     # Multi-stage build
├── vite.config.js                 # Build config
├── package.json                   # Dependencies
└── index.html                     # HTML template
```

## Data Flow Example: Create Product

```
1. User Input
   └─► Frontend Form fills in name="Laptop", price=999.99
       └─► User clicks "Create Product"

2. Frontend Request
   └─► axios.post("http://localhost:8001/products/", {
           name: "Laptop",
           price: 999.99
       })

3. Backend Processing
   └─► ProductView receives POST request
       └─► Validates input (name, price)
       └─► Calls repository.create("Laptop", 999.99)
       └─► Repository appends to products list
       └─► Returns new product object
       └─► HTTP 201 Created response

4. Frontend Update
   └─► Receives response with new product
   └─► Fetches all products (GET /products/)
   └─► Updates UI table with new data
   └─► Shows success message

5. Final State
   └─► Database: products list now contains new product
   └─► UI: Table displays all products including new one
```

## Service Integration Example: Create Order

```
1. User Input
   └─► Frontend Order Form fills in product_id=1, quantity=2
       └─► User clicks "Create Order"

2. Frontend Request
   └─► axios.post("http://localhost:8002/orders/", {
           product_id: 1,
           quantity: 2
       })

3. Orders Service Processing
   └─► OrderView receives POST request
   └─► Validates input (product_id, quantity)
   └─► Calls requests.get("http://catalog:8001/products/1/")
       │
       └─► Inter-service Communication
           ├─► Catalog Service validates product exists
           └─► Returns product data or 404

4. Order Creation
   └─► If product exists:
       └─► repository.create(product_id, quantity, unit_price, total_price)
       └─► HTTP 201 Created response
   └─► If product not found:
       └─► HTTP 404 response

5. Frontend Update
   └─► Receives response
   └─► Fetches all orders
   └─► Updates UI
```

## Docker Compose Network

```
                    Host Network
                   (localhost)
                         │
         ┌───────────────┼───────────────┐
         │               │               │
        8001            8002            8003            5173
         │               │               │               │
         ▼               ▼               ▼               ▼
    ┌────────────────────────────────────────────────────────┐
    │          Docker Internal Network Bridge                 │
    │              (microservices network)                    │
    ├────────────────────────────────────────────────────────┤
    │   catalog:8001  │  orders:8002  │  users:8003         │
    │                 │               │                     │
    │ ┌─────────────┐ │ ┌─────────────┐ │ ┌─────────────┐  │
    │ │  Catalog    │ │ │  Orders     │ │ │   Users     │  │
    │ │ Container   │ │ │ Container   │ │ │ Container   │  │
    │ └─────────────┘ │ └─────────────┘ │ └─────────────┘  │
    │                 │        │          │                 │
    │ Python 3.14     │        │ http://catalog:8001        │
    │ Django 6.1      │        │          │                 │
    │                 │        └──────────┘                 │
    │                 │               │                      │
    │                 └───────────────┘  frontend:5173      │
    │                                │   │                  │
    │                           ┌────────────┐              │
    │                           │  Frontend   │              │
    │                           │ Container   │              │
    │                           │  (Node.js)  │              │
    │                           └────────────┘              │
    │                                                        │
    └────────────────────────────────────────────────────────┘
            ▲       ▲       ▲       ▲
            │       │       │       │
            └───────┼───────┼───────┘
                HTTP/JSON over Docker network
```

## Technology Stack

```
┌─────────────────────────────────────────────────────────────┐
│                    MICROSERVICES LAYER                       │
├─────────────────────────────────────────────────────────────┤
│ Python 3.14  │ Django 6.1.3  │ DRF 3.18.3  │ SQLite (dev)   │
├─────────────────────────────────────────────────────────────┤
│          Repository Pattern (In-Memory Python Lists)        │
├─────────────────────────────────────────────────────────────┤
│           Catalog  │  Orders   │  Users   (3 Services)      │
├─────────────────────────────────────────────────────────────┤
│            HTTP/JSON REST APIs (OpenAPI compatible)         │
└─────────────────────────────────────────────────────────────┘
                           △
                           │ HTTP
                           ▽
┌─────────────────────────────────────────────────────────────┐
│                     FRONTEND LAYER                           │
├─────────────────────────────────────────────────────────────┤
│  Vue.js 3.3.4  │  Vite 4.4.9  │  Axios 1.5.0               │
├─────────────────────────────────────────────────────────────┤
│          Responsive UI Dashboard (SPA)                       │
├─────────────────────────────────────────────────────────────┤
│      Products  │  Orders  │  Users  (3 Views)               │
└─────────────────────────────────────────────────────────────┘
                           △
                           │ HTTP
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                   CONTAINERIZATION LAYER                     │
├─────────────────────────────────────────────────────────────┤
│  Docker Compose  │  Multi-Stage Builds  │  Network Bridge   │
└─────────────────────────────────────────────────────────────┘
```

---

## Summary

This architecture provides:
✅ **Modularity** - Independent services
✅ **Scalability** - Each service can scale independently
✅ **Separation of Concerns** - Clear API boundaries
✅ **Easy Testing** - Services can be tested in isolation
✅ **Future-Proof** - Easy to migrate from in-memory to database
✅ **Developer-Friendly** - Clear structure and patterns

## Orders-to-Catalog Resilience

Orders calls Catalog synchronously when creating an order. The outbound request
is implemented in `Services/orders/orders/resilience.py` and is used by the
order view.

- **Timeout:** Each Catalog GET uses a 0.5-second connect timeout and a
  1-second read timeout. These apply to each attempt, not to the total request
  including retries.
- **Retries:** The HTTP adapter retries GET requests up to two times for
  connection/read failures and HTTP 502, 503, or 504 responses, with backoff.
  Writes are not retried. A Catalog 404 remains an order API 404.
- **Circuit breaker:** After three failed Catalog calls, further calls return
  HTTP 503 for 15 seconds. Then one half-open probe is allowed; success closes
  the breaker, while another failure opens it again. Network errors and
  upstream 5xx responses count as failures; upstream 4xx responses do not.

The implementation reuses the existing synchronous `requests` client and does
not add dependencies. It prevents requests from waiting indefinitely, retries
transient failures, and stops repeatedly contacting an unhealthy Catalog.

Retries can increase worst-case response time and load. The circuit breaker is
process-local, so each Orders worker or replica has independent state. This is
a simple fit for the current project; a strict end-to-end deadline or a shared
cross-replica breaker would require additional infrastructure.
