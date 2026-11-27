import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost'

const catalogAPI = axios.create({
  baseURL: `${API_BASE_URL}:8001`,
  headers: {
    'Content-Type': 'application/json',
  },
})

const ordersAPI = axios.create({
  baseURL: `${API_BASE_URL}:8002`,
  headers: {
    'Content-Type': 'application/json',
  },
})

const usersAPI = axios.create({
  baseURL: `${API_BASE_URL}:8003`,
  headers: {
    'Content-Type': 'application/json',
  },
})

export const productsAPI = {
  getAll: () => catalogAPI.get('/products/'),
  get: (id) => catalogAPI.get(`/products/${id}/`),
  create: (data) => catalogAPI.post('/products/', data),
  update: (id, data) => catalogAPI.put(`/products/${id}/`, data),
  delete: (id) => catalogAPI.delete(`/products/${id}/`),
}

export const ordersAPI_client = {
  getAll: () => ordersAPI.get('/orders/'),
  get: (id) => ordersAPI.get(`/orders/${id}/`),
  create: (data) => ordersAPI.post('/orders/', data),
  update: (id, data) => ordersAPI.put(`/orders/${id}/`, data),
  delete: (id) => ordersAPI.delete(`/orders/${id}/`),
}

export const usersAPI_client = {
  getAll: () => usersAPI.get('/users/'),
  get: (id) => usersAPI.get(`/users/${id}/`),
  create: (data) => usersAPI.post('/users/', data),
  update: (id, data) => usersAPI.put(`/users/${id}/`, data),
  delete: (id) => usersAPI.delete(`/users/${id}/`),
}

export default catalogAPI
