@echo off
REM Script to test all microservices APIs on Windows

setlocal enabledelayedexpansion
set API_BASE=localhost
set TIMEOUT=5

echo Testing Microservices APIs...
echo ==============================

REM Test Catalog Service
echo.
echo 1. Testing Catalog Service (port 8001)...
echo GET /products/
curl -s --max-time %TIMEOUT% "http://%API_BASE%:8001/products/" || echo Service not responding

REM Test creating a product
echo.
echo 2. Creating a product...
curl -s --max-time %TIMEOUT% -X POST "http://%API_BASE%:8001/products/" ^
  -H "Content-Type: application/json" ^
  -d "{\"name\": \"Test Product\", \"price\": 99.99}" || echo Service not responding

REM Test Orders Service
echo.
echo 3. Testing Orders Service (port 8002)...
echo GET /orders/
curl -s --max-time %TIMEOUT% "http://%API_BASE%:8002/orders/" || echo Service not responding

REM Test creating an order
echo.
echo 4. Creating an order...
curl -s --max-time %TIMEOUT% -X POST "http://%API_BASE%:8002/orders/" ^
  -H "Content-Type: application/json" ^
  -d "{\"product_id\": 1, \"quantity\": 2}" || echo Service not responding

REM Test Users Service
echo.
echo 5. Testing Users Service (port 8003)...
echo GET /users/
curl -s --max-time %TIMEOUT% "http://%API_BASE%:8003/users/" || echo Service not responding

REM Test creating a user
echo.
echo 6. Creating a user...
curl -s --max-time %TIMEOUT% -X POST "http://%API_BASE%:8003/users/" ^
  -H "Content-Type: application/json" ^
  -d "{\"username\": \"testuser\", \"email\": \"test@example.com\", \"first_name\": \"Test\", \"last_name\": \"User\"}" || echo Service not responding

REM Test Frontend
echo.
echo 7. Testing Frontend (port 5173)...
curl -s --max-time %TIMEOUT% "http://%API_BASE%:5173" || echo Service not responding

echo.
echo ==============================
echo Testing completed!
pause
