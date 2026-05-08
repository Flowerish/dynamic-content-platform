<template>
  <div class="page-container">
    <div v-if="loading" class="loading">
      <div class="spinner"></div>
      <p>加载中...</p>
    </div>
    
    <div v-else-if="error" class="error">
      <h2>⚠️ 页面不存在</h2>
      <p>{{ error }}</p>
      <router-link to="/" class="back-link">返回首页</router-link>
    </div>
    
    <div v-else class="page-content">
      <ContentRenderer 
        :title="pageData.title"
        :content="pageData.content"
        :metadata="pageData.metadata"
        :version="pageData.version"
        @update="handleUpdate"
      />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import { useRoute } from 'vue-router'
import { fetchPage, updatePage } from '../api'
import ContentRenderer from '../components/ContentRenderer.vue'

const route = useRoute()
const loading = ref(true)
const error = ref(null)
const pageData = ref({
  id: '',
  title: '',
  content: '',
  metadata: {},
  version: 1
})

const loadPage = async (pageId) => {
  loading.value = true
  error.value = null
  
  try {
    const data = await fetchPage(pageId)
    pageData.value = data
  } catch (err) {
    error.value = '页面加载失败，可能不存在'
    console.error('加载页面失败:', err)
  } finally {
    loading.value = false
  }
}

const handleUpdate = async (newData) => {
  try {
    const updated = await updatePage(pageData.value.id, {
      title: newData.title,
      content: newData.content,
      metadata: newData.metadata
    })
    pageData.value = updated
    alert('内容更新成功！')
  } catch (err) {
    console.error('更新失败:', err)
    alert('更新失败，请重试')
  }
}

onMounted(() => {
  loadPage(route.params.id)
})

watch(() => route.params.id, (newId) => {
  if (newId) {
    loadPage(newId)
  }
})
</script>

<style scoped>
.page-container {
  max-width: 1000px;
  margin: 0 auto;
}

.loading {
  text-align: center;
  padding: 4rem 2rem;
}

.spinner {
  width: 50px;
  height: 50px;
  border: 4px solid #f3f3f3;
  border-top: 4px solid #667eea;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin: 0 auto 1rem;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

.error {
  text-align: center;
  padding: 4rem 2rem;
  background: rgba(255, 255, 255, 0.95);
  border-radius: 20px;
}

.error h2 {
  color: #e74c3c;
  margin-bottom: 1rem;
}

.error p {
  color: #666;
  margin-bottom: 2rem;
}

.back-link {
  display: inline-block;
  padding: 0.75rem 1.5rem;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  text-decoration: none;
  border-radius: 8px;
  transition: transform 0.3s ease;
}

.back-link:hover {
  transform: translateY(-2px);
}

.page-content {
  background: rgba(255, 255, 255, 0.95);
  border-radius: 20px;
  overflow: hidden;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
}
</style>
