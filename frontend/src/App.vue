<template>
  <div id="app">
    <component :is="currentPage" />
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import HotelHome from './views/Home.vue'
import Admin from './views/Admin.vue'

const currentPath = ref(window.location.pathname)

const currentPage = computed(() => {
  if (currentPath.value === '/admin') return Admin
  return HotelHome
})

onMounted(() => {
  // 监听浏览器前进/后退
  window.addEventListener('popstate', () => {
    currentPath.value = window.location.pathname
  })
})

// 暴露给子组件使用的路由跳转
window.__navigateTo = (path) => {
  window.history.pushState(null, '', path)
  currentPath.value = path
}
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC',
    'Hiragino Sans GB', 'Microsoft YaHei', 'Helvetica Neue', Helvetica,
    Arial, sans-serif;
  background: #f5f5f5;
  color: #333;
  line-height: 1.6;
}

#app {
  min-height: 100vh;
}

a {
  color: inherit;
  text-decoration: none;
}
</style>
