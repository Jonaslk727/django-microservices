<template>
  <div class="view-container">
    <div class="view-header">
      <h2>Products</h2>
      <button @click="showForm = !showForm" class="btn btn-primary">
        {{ showForm ? 'Cancel' : 'Add Product' }}
      </button>
    </div>

    <div v-if="showForm" class="form-container">
      <form @submit.prevent="submitForm">
        <div class="form-group">
          <label>Product Name</label>
          <input v-model="form.name" required placeholder="Enter product name" />
        </div>
        <div class="form-group">
          <label>Price</label>
          <input v-model.number="form.price" type="number" required step="0.01" placeholder="Enter price" />
        </div>
        <button type="submit" class="btn btn-success">{{ editingId ? 'Update' : 'Create' }} Product</button>
      </form>
    </div>

    <div v-if="loading" class="loading">Loading products...</div>
    <div v-else-if="error" class="error">{{ error }}</div>
    <div v-else-if="products.length === 0" class="empty">No products found</div>
    <div v-else class="table-container">
      <table class="table">
        <thead>
          <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Price</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="product in products" :key="product.id">
            <td>{{ product.id }}</td>
            <td>{{ product.name }}</td>
            <td>${{ product.price.toFixed(2) }}</td>
            <td class="actions">
              <button @click="editProduct(product)" class="btn btn-sm btn-warning">Edit</button>
              <button @click="deleteProduct(product.id)" class="btn btn-sm btn-danger">Delete</button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { productsAPI } from '../api'

export default {
  setup() {
    const products = ref([])
    const loading = ref(false)
    const error = ref(null)
    const showForm = ref(false)
    const editingId = ref(null)
    const form = ref({
      name: '',
      price: 0,
    })

    const fetchProducts = async () => {
      loading.value = true
      error.value = null
      try {
        const response = await productsAPI.getAll()
        products.value = response.data
      } catch (err) {
        error.value = 'Failed to load products. Make sure the catalog service is running on port 8001.'
      } finally {
        loading.value = false
      }
    }

    const submitForm = async () => {
      try {
        if (editingId.value) {
          await productsAPI.update(editingId.value, form.value)
        } else {
          await productsAPI.create(form.value)
        }
        form.value = { name: '', price: 0 }
        editingId.value = null
        showForm.value = false
        await fetchProducts()
      } catch (err) {
        error.value = `Failed to ${editingId.value ? 'update' : 'create'} product`
      }
    }

    const editProduct = (product) => {
      form.value = { ...product }
      editingId.value = product.id
      showForm.value = true
    }

    const deleteProduct = async (id) => {
      if (confirm('Are you sure?')) {
        try {
          await productsAPI.delete(id)
          await fetchProducts()
        } catch (err) {
          error.value = 'Failed to delete product'
        }
      }
    }

    onMounted(fetchProducts)

    return {
      products,
      loading,
      error,
      showForm,
      editingId,
      form,
      submitForm,
      editProduct,
      deleteProduct,
    }
  },
}
</script>

<style scoped>
.view-container {
  animation: fadeIn 0.3s ease-in;
}

@keyframes fadeIn {
  from {
    opacity: 0;
  }
  to {
    opacity: 1;
  }
}

.view-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.view-header h2 {
  color: #333;
  font-size: 24px;
}

.form-container {
  background: #f8f9fa;
  padding: 20px;
  border-radius: 8px;
  margin-bottom: 20px;
  border: 1px solid #dee2e6;
}

.form-group {
  margin-bottom: 15px;
}

.form-group label {
  display: block;
  margin-bottom: 5px;
  font-weight: 600;
  color: #333;
}

.form-group input {
  width: 100%;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 14px;
}

.form-group input:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}

.btn {
  padding: 10px 20px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
  transition: all 0.3s ease;
}

.btn-primary {
  background: #667eea;
  color: white;
}

.btn-primary:hover {
  background: #5568d3;
}

.btn-success {
  background: #28a745;
  color: white;
  width: 100%;
}

.btn-success:hover {
  background: #218838;
}

.btn-sm {
  padding: 6px 12px;
  font-size: 12px;
  margin-right: 5px;
}

.btn-warning {
  background: #ffc107;
  color: #333;
}

.btn-warning:hover {
  background: #e0a800;
}

.btn-danger {
  background: #dc3545;
  color: white;
}

.btn-danger:hover {
  background: #c82333;
}

.loading,
.error,
.empty {
  text-align: center;
  padding: 40px 20px;
  font-size: 16px;
  border-radius: 8px;
  background: #f8f9fa;
}

.error {
  color: #dc3545;
  background: #f8d7da;
  border: 1px solid #f5c6cb;
}

.empty {
  color: #666;
}

.table-container {
  overflow-x: auto;
}

.table {
  width: 100%;
  border-collapse: collapse;
  margin-top: 20px;
}

.table thead {
  background: #f8f9fa;
}

.table th,
.table td {
  padding: 12px;
  text-align: left;
  border-bottom: 1px solid #dee2e6;
}

.table th {
  font-weight: 600;
  color: #333;
}

.table tbody tr:hover {
  background: #f8f9fa;
}

.actions {
  display: flex;
  gap: 5px;
}
</style>
