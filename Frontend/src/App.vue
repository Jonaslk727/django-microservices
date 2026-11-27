<template>
  <div class="app-container">
    <header class="app-header">
      <h1>Microservices Dashboard</h1>
      <nav class="nav-tabs">
        <button 
          v-for="tab in tabs" 
          :key="tab"
          @click="activeTab = tab"
          :class="{ active: activeTab === tab }"
          class="nav-btn"
        >
          {{ tab }}
        </button>
      </nav>
    </header>

    <main class="app-content">
      <component v-if="activeTab === 'Products'" :is="ProductsView" />
      <component v-if="activeTab === 'Orders'" :is="OrdersView" />
      <component v-if="activeTab === 'Users'" :is="UsersView" />
    </main>
  </div>
</template>

<script>
import { ref } from 'vue'
import ProductsView from './views/ProductsView.vue'
import OrdersView from './views/OrdersView.vue'
import UsersView from './views/UsersView.vue'

export default {
  components: {
    ProductsView,
    OrdersView,
    UsersView,
  },
  setup() {
    const activeTab = ref('Products')
    const tabs = ['Products', 'Orders', 'Users']

    return {
      activeTab,
      tabs,
      ProductsView,
      OrdersView,
      UsersView,
    }
  },
}
</script>

<style scoped>
.app-container {
  background: white;
  border-radius: 12px;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
  overflow: hidden;
  animation: slideUp 0.5s ease-out;
}

@keyframes slideUp {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.app-header {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 30px 20px;
}

.app-header h1 {
  font-size: 28px;
  margin-bottom: 20px;
}

.nav-tabs {
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
}

.nav-btn {
  padding: 10px 20px;
  border: 2px solid rgba(255, 255, 255, 0.5);
  background: rgba(255, 255, 255, 0.1);
  color: white;
  border-radius: 6px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 500;
  transition: all 0.3s ease;
}

.nav-btn:hover {
  background: rgba(255, 255, 255, 0.2);
  border-color: white;
}

.nav-btn.active {
  background: white;
  color: #667eea;
  border-color: white;
}

.app-content {
  padding: 30px;
  min-height: 400px;
}
</style>
