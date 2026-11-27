<template>
  <div class="view-container">
    <div class="view-header">
      <h2>Orders</h2>
      <button @click="showForm = !showForm" class="btn btn-primary">
        {{ showForm ? 'Cancel' : 'Create Order' }}
      </button>
    </div>

    <div v-if="showForm" class="form-container">
      <form @submit.prevent="submitForm">
        <div class="form-group">
          <label>Product ID</label>
          <input v-model.number="form.product_id" type="number" required placeholder="Enter product ID" />
        </div>
        <div class="form-group">
          <label>Quantity</label>
          <input v-model.number="form.quantity" type="number" required min="1" placeholder="Enter quantity" />
        </div>
        <button type="submit" class="btn btn-success">Create Order</button>
      </form>
    </div>

    <div v-if="loading" class="loading">Loading orders...</div>
    <div v-else-if="error" class="error">{{ error }}</div>
    <div v-else-if="orders.length === 0" class="empty">No orders found</div>
    <div v-else class="table-container">
      <table class="table">
        <thead>
          <tr>
            <th>ID</th>
            <th>Product</th>
            <th>Quantity</th>
            <th>Unit Price</th>
            <th>Total</th>
            <th>Status</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="order in orders" :key="order.id">
            <td>{{ order.id }}</td>
            <td>{{ order.product_name }}</td>
            <td>{{ order.quantity }}</td>
            <td>${{ order.unit_price.toFixed(2) }}</td>
            <td>${{ order.total_price.toFixed(2) }}</td>
            <td><span :class="['status', 'status-' + order.status]">{{ order.status }}</span></td>
            <td class="actions">
              <button @click="showStatusForm(order)" class="btn btn-sm btn-warning">Update Status</button>
              <button @click="deleteOrder(order.id)" class="btn btn-sm btn-danger">Delete</button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <div v-if="showStatusModal" class="modal-overlay" @click="showStatusModal = false">
      <div class="modal-content" @click.stop>
        <h3>Update Order Status</h3>
        <select v-model="statusForm.status" class="form-control">
          <option value="created">Created</option>
          <option value="processing">Processing</option>
          <option value="shipped">Shipped</option>
          <option value="delivered">Delivered</option>
          <option value="cancelled">Cancelled</option>
        </select>
        <div class="modal-actions">
          <button @click="updateStatus" class="btn btn-success">Update</button>
          <button @click="showStatusModal = false" class="btn">Cancel</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { ordersAPI_client } from '../api'

export default {
  setup() {
    const orders = ref([])
    const loading = ref(false)
    const error = ref(null)
    const showForm = ref(false)
    const showStatusModal = ref(false)
    const selectedOrder = ref(null)
    const form = ref({
      product_id: '',
      quantity: 1,
    })
    const statusForm = ref({
      status: 'created',
    })

    const fetchOrders = async () => {
      loading.value = true
      error.value = null
      try {
        const response = await ordersAPI_client.getAll()
        orders.value = response.data
      } catch (err) {
        error.value = 'Failed to load orders. Make sure the orders service is running on port 8002.'
      } finally {
        loading.value = false
      }
    }

    const submitForm = async () => {
      try {
        await ordersAPI_client.create(form.value)
        form.value = { product_id: '', quantity: 1 }
        showForm.value = false
        await fetchOrders()
      } catch (err) {
        error.value = err.response?.data?.error || 'Failed to create order'
      }
    }

    const showStatusForm = (order) => {
      selectedOrder.value = order
      statusForm.value.status = order.status
      showStatusModal.value = true
    }

    const updateStatus = async () => {
      if (!selectedOrder.value) return
      try {
        await ordersAPI_client.update(selectedOrder.value.id, statusForm.value)
        showStatusModal.value = false
        await fetchOrders()
      } catch (err) {
        error.value = 'Failed to update order status'
      }
    }

    const deleteOrder = async (id) => {
      if (confirm('Are you sure?')) {
        try {
          await ordersAPI_client.delete(id)
          await fetchOrders()
        } catch (err) {
          error.value = 'Failed to delete order'
        }
      }
    }

    onMounted(fetchOrders)

    return {
      orders,
      loading,
      error,
      showForm,
      showStatusModal,
      form,
      statusForm,
      submitForm,
      showStatusForm,
      updateStatus,
      deleteOrder,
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

.status {
  display: inline-block;
  padding: 4px 8px;
  border-radius: 4px;
  font-size: 12px;
  font-weight: 600;
}

.status-created {
  background: #d1ecf1;
  color: #0c5460;
}

.status-processing {
  background: #fff3cd;
  color: #856404;
}

.status-shipped {
  background: #cfe2ff;
  color: #084298;
}

.status-delivered {
  background: #d1e7dd;
  color: #0f5132;
}

.status-cancelled {
  background: #f8d7da;
  color: #842029;
}

.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
}

.modal-content {
  background: white;
  padding: 20px;
  border-radius: 8px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.3);
  min-width: 300px;
}

.modal-content h3 {
  margin-bottom: 15px;
  color: #333;
}

.form-control {
  width: 100%;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 4px;
  margin-bottom: 15px;
  font-size: 14px;
}

.form-control:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}

.modal-actions {
  display: flex;
  gap: 10px;
}

.modal-actions button {
  flex: 1;
}
</style>
