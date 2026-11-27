#!/bin/bash
# Script to test all microservices APIs

API_BASE="http://localhost"
TIMEOUT=5

echo "Testing Microservices APIs..."
echo "=============================="

# Test Catalog Service
echo -e "\n1. Testing Catalog Service (port 8001)..."
echo "GET /products/"
curl -s -m $TIMEOUT "http://$API_BASE:8001/products/" | python -m json.tool || echo "Service not responding"

echo -e "\n2. Creating a product..."
curl -s -m $TIMEOUT -X POST "http://$API_BASE:8001/products/" \
  -H "Content-Type: application/json" \
  -d '{"name": "Test Product", "price": 99.99}' | python -m json.tool || echo "Service not responding"

# Test Orders Service
echo -e "\n3. Testing Orders Service (port 8002)..."
echo "GET /orders/"
curl -s -m $TIMEOUT "http://$API_BASE:8002/orders/" | python -m json.tool || echo "Service not responding"

echo -e "\n4. Creating an order..."
curl -s -m $TIMEOUT -X POST "http://$API_BASE:8002/orders/" \
  -H "Content-Type: application/json" \
  -d '{"product_id": 1, "quantity": 2}' | python -m json.tool || echo "Service not responding"

# Test Users Service
echo -e "\n5. Testing Users Service (port 8003)..."
echo "GET /users/"
curl -s -m $TIMEOUT "http://$API_BASE:8003/users/" | python -m json.tool || echo "Service not responding"

echo -e "\n6. Creating a user..."
curl -s -m $TIMEOUT -X POST "http://$API_BASE:8003/users/" \
  -H "Content-Type: application/json" \
  -d '{"username": "testuser", "email": "test@example.com", "first_name": "Test", "last_name": "User"}' | python -m json.tool || echo "Service not responding"

# Test Frontend
echo -e "\n7. Testing Frontend (port 5173)..."
curl -s -m $TIMEOUT "http://$API_BASE:5173" | head -20 || echo "Service not responding"

echo -e "\n=============================="
echo "Testing completed!"
