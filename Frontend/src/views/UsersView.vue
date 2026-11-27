<template>
  <div class="view-container">
    <div class="view-header">
      <h2>Users</h2>
      <button @click="showForm = !showForm" class="btn btn-primary">
        {{ showForm ? 'Cancel' : 'Add User' }}
      </button>
    </div>

    <div v-if="showForm" class="form-container">
      <form @submit.prevent="submitForm">
        <div class="form-group">
          <label>Username</label>
          <input v-model="form.username" required placeholder="Enter username" />
        </div>
        <div class="form-group">
          <label>Email</label>
          <input v-model="form.email" type="email" required placeholder="Enter email" />
        </div>
        <div class="form-group">
          <label>First Name</label>
          <input v-model="form.first_name" placeholder="Enter first name" />
        </div>
        <div class="form-group">
          <label>Last Name</label>
          <input v-model="form.last_name" placeholder="Enter last name" />
        </div>
        <button type="submit" class="btn btn-success">{{ editingId ? 'Update' : 'Create' }} User</button>
      </form>
    </div>

    <div v-if="loading" class="loading">Loading users...</div>
    <div v-else-if="error" class="error">{{ error }}</div>
    <div v-else-if="users.length === 0" class="empty">No users found</div>
    <div v-else class="table-container">
      <table class="table">
        <thead>
          <tr>
            <th>ID</th>
            <th>Username</th>
            <th>Email</th>
            <th>First Name</th>
            <th>Last Name</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="user in users" :key="user.id">
            <td>{{ user.id }}</td>
            <td>{{ user.username }}</td>
            <td>{{ user.email }}</td>
            <td>{{ user.first_name }}</td>
            <td>{{ user.last_name }}</td>
            <td class="actions">
              <button @click="editUser(user)" class="btn btn-sm btn-warning">Edit</button>
              <button @click="deleteUser(user.id)" class="btn btn-sm btn-danger">Delete</button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { usersAPI_client } from '../api'

export default {
  setup() {
    const users = ref([])
    const loading = ref(false)
    const error = ref(null)
    const showForm = ref(false)
    const editingId = ref(null)
    const form = ref({
      username: '',
      email: '',
      first_name: '',
      last_name: '',
    })

    const fetchUsers = async () => {
      loading.value = true
      error.value = null
      try {
        const response = await usersAPI_client.getAll()
        users.value = response.data
      } catch (err) {
        error.value = 'Failed to load users. Make sure the users service is running on port 8003.'
      } finally {
        loading.value = false
      }
    }

    const submitForm = async () => {
      try {
        if (editingId.value) {
          await usersAPI_client.update(editingId.value, form.value)
        } else {
          await usersAPI_client.create(form.value)
        }
        form.value = {
          username: '',
          email: '',
          first_name: '',
          last_name: '',
        }
        editingId.value = null
        showForm.value = false
        await fetchUsers()
      } catch (err) {
        error.value = `Failed to ${editingId.value ? 'update' : 'create'} user`
      }
    }

    const editUser = (user) => {
      form.value = { ...user }
      editingId.value = user.id
      showForm.value = true
    }

    const deleteUser = async (id) => {
      if (confirm('Are you sure?')) {
        try {
          await usersAPI_client.delete(id)
          await fetchUsers()
        } catch (err) {
          error.value = 'Failed to delete user'
        }
      }
    }

    onMounted(fetchUsers)

    return {
      users,
      loading,
      error,
      showForm,
      editingId,
      form,
      submitForm,
      editUser,
      deleteUser,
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
