<template>
  <div class="admin-page">
    <!-- 顶部导航 -->
    <header class="admin-header">
      <div class="header-left">
        <span class="logo">🏨</span>
        <span class="logo-text">{{ editForm.title || 'XX酒店' }} · 管理后台</span>
      </div>
      <div class="header-right">
        <button class="btn-preview" @click="openPreview">👁️ 预览首页</button>
        <button class="btn-home" @click="$router.push('/')">🏠 返回首页</button>
      </div>
    </header>

    <div class="admin-layout">
      <!-- 左侧边栏 -->
      <aside class="admin-sidebar">
        <div class="sidebar-section">
          <div class="sidebar-title">基本信息</div>
          <a class="sidebar-link active" @click="activeTab = 'basic'" href="#basic">
            <span>📋</span> 基本信息
          </a>
          <a class="sidebar-link" @click="activeTab = 'contact'" href="#contact">
            <span>📞</span> 联系方式
          </a>
          <a class="sidebar-link" @click="activeTab = 'images'" href="#images">
            <span>🖼️</span> 图片管理
          </a>
        </div>
        <div class="sidebar-section">
          <div class="sidebar-title">内容管理</div>
          <a class="sidebar-link" @click="activeTab = 'gallery'" href="#gallery">
            <span>🛏️</span> 客房展示
          </a>
          <a class="sidebar-link" @click="activeTab = 'features'" href="#features">
            <span>✨</span> 酒店设施
          </a>
        </div>
        <div class="sidebar-section">
          <div class="sidebar-title">系统</div>
          <a class="sidebar-link" @click="activeTab = 'history'" href="#history">
            <span>📜</span> 修改历史
          </a>
          <a class="sidebar-link" @click="activeTab = 'live'" href="#live">
            <span>🔴</span> 实时推送状态
          </a>
        </div>
      </aside>

      <!-- 右侧主内容区 -->
      <main class="admin-main">
        <!-- 实时通知栏 -->
        <div v-if="wsConnected" class="ws-status connected">
          🔴 已连接实时推送 · 页面更新自动同步
        </div>
        <div v-else class="ws-status disconnected">
          ⚫ 实时推送已断开 · 手动刷新页面查看最新内容
        </div>

        <!-- ========== 基本信息 ========== -->
        <section v-if="activeTab === 'basic'" class="tab-section">
          <div class="section-header">
            <h2>🏨 基本信息</h2>
            <p>设置酒店名称、副标题和简介描述</p>
          </div>
          <div class="form-card">
            <div class="form-group">
              <label>酒店名称（标题）<span class="required">*</span></label>
              <input v-model="editForm.title" type="text" placeholder="例如：XX酒店" />
            </div>
            <div class="form-group">
              <label>副标题 / Slogan</label>
              <input v-model="editForm.subtitle" type="text" placeholder="例如：尊享品质，悦享生活" />
            </div>
            <div class="form-group">
              <label>酒店简介</label>
              <textarea v-model="editForm.description" rows="5"
                placeholder="请输入酒店简介文字..."></textarea>
            </div>
          </div>
        </section>

        <!-- ========== 联系方式 ========== -->
        <section v-if="activeTab === 'contact'" class="tab-section">
          <div class="section-header">
            <h2>📞 联系方式</h2>
            <p>设置酒店地址和联系电话，这些信息会展示在首页联系区域</p>
          </div>
          <div class="form-card">
            <div class="form-row-2">
              <div class="form-group">
                <label>联系电话</label>
                <input v-model="editForm.phone" type="text" placeholder="例如：400-888-8888" />
              </div>
              <div class="form-group">
                <label>酒店地址</label>
                <input v-model="editForm.address" type="text" placeholder="例如：XX市XX区XX路XX号" />
              </div>
            </div>
            <div class="contact-preview">
              <h4>📱 联系方式预览</h4>
              <div class="preview-cards">
                <div class="preview-card">
                  <span class="preview-icon">📞</span>
                  <span class="preview-label">电话</span>
                  <span class="preview-value">{{ editForm.phone || '未设置' }}</span>
                </div>
                <div class="preview-card">
                  <span class="preview-icon">📍</span>
                  <span class="preview-label">地址</span>
                  <span class="preview-value">{{ editForm.address || '未设置' }}</span>
                </div>
              </div>
            </div>
          </div>
        </section>

        <!-- ========== 图片管理 ========== -->
        <section v-if="activeTab === 'images'" class="tab-section">
          <div class="section-header">
            <h2>🖼️ 图片管理</h2>
            <p>选择首页 Banner 主图，所有图片均来自本地 hotel_img 目录</p>
          </div>
          <div class="form-card">
            <div class="form-group">
              <label>选择 Banner 主图</label>
              <div class="image-grid">
                <div
                  v-for="img in availableImages"
                  :key="img.url"
                  class="image-option"
                  :class="{ selected: editForm.banner_image === img.url }"
                  @click="editForm.banner_image = img.url"
                >
                  <img :src="img.url" :alt="img.name" />
                  <div class="image-overlay">
                    <span>{{ img.name }}</span>
                  </div>
                  <div v-if="editForm.banner_image === img.url" class="image-selected-badge">✓ 已选择</div>
                </div>
              </div>
              <div class="current-image">
                <strong>当前选择：</strong>
                <img v-if="editForm.banner_image" :src="editForm.banner_image" class="current-img" />
                <span>{{ editForm.banner_image || '未选择' }}</span>
              </div>
            </div>
          </div>
        </section>

        <!-- ========== 客房展示 ========== -->
        <section v-if="activeTab === 'gallery'" class="tab-section">
          <div class="section-header">
            <h2>🛏️ 客房展示</h2>
            <p>从可用图片中选择展示在客房展示区的图片（最多8张）</p>
          </div>
          <div class="form-card">
            <div class="form-group">
              <label>选择客房图片</label>
              <div class="image-grid">
                <div
                  v-for="img in availableImages"
                  :key="img.url"
                  class="image-option"
                  :class="{ selected: galleryImages.includes(img.url) }"
                  @click="toggleGalleryImage(img.url)"
                >
                  <img :src="img.url" :alt="img.name" />
                  <div class="image-overlay">
                    <span>{{ img.name }}</span>
                  </div>
                  <div v-if="galleryImages.includes(img.url)" class="image-selected-badge">✓ 已选</div>
                </div>
              </div>
              <div class="gallery-preview">
                <strong>已选择 {{ galleryImages.length }} 张</strong>
                <div class="gallery-thumb-list">
                  <div v-for="url in galleryImages" :key="url" class="gallery-thumb">
                    <img :src="url" />
                    <button class="thumb-remove" @click.stop="toggleGalleryImage(url)">✕</button>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </section>

        <!-- ========== 酒店设施 ========== -->
        <section v-if="activeTab === 'features'" class="tab-section">
          <div class="section-header">
            <h2>✨ 酒店设施</h2>
            <p>添加或删除酒店特色设施标签，每个设施会带上表情图标展示</p>
          </div>
          <div class="form-card">
            <div class="form-group">
              <label>当前设施列表</label>
              <div class="features-list">
                <div v-for="(f, i) in editForm.features" :key="i" class="feature-tag">
                  <span>{{ getFeatureIcon(f) }}</span>
                  <span>{{ f }}</span>
                  <button class="feature-remove" @click="removeFeature(i)">✕</button>
                </div>
              </div>
            </div>
            <div class="form-group">
              <label>添加新设施</label>
              <div class="add-feature-row">
                <input v-model="newFeature" type="text" placeholder="例如：游泳池"
                  @keyup.enter="addFeature" />
                <button class="btn-add" @click="addFeature" :disabled="!newFeature.trim()">+ 添加</button>
              </div>
              <div class="quick-add">
                <span>快捷添加：</span>
                <button v-for="f in quickFeatures" :key="f.name"
                  class="quick-btn"
                  :disabled="editForm.features.includes(f.name)"
                  @click="editForm.features.push(f.name)">
                  {{ f.icon }} {{ f.name }}
                </button>
              </div>
            </div>
          </div>
        </section>

        <!-- ========== 修改历史 ========== -->
        <section v-if="activeTab === 'history'" class="tab-section">
          <div class="section-header">
            <h2>📜 修改历史</h2>
            <p>查看所有历史版本记录，可追溯每次修改的内容</p>
          </div>
          <div class="form-card">
            <div v-if="historyLoading" class="loading-state">加载中...</div>
            <div v-else-if="history.length === 0" class="empty-state">
              暂无修改历史记录
            </div>
            <div v-else class="history-list">
              <div v-for="h in history" :key="h.id" class="history-item">
                <div class="history-time">
                  <span class="time-icon">📅</span>
                  {{ formatDate(h.created_at) }}
                </div>
                <div class="history-content">
                  <div><strong>标题：</strong>{{ h.title }}</div>
                  <div><strong>副标题：</strong>{{ h.subtitle }}</div>
                  <div><strong>电话：</strong>{{ h.phone }}</div>
                  <div><strong>地址：</strong>{{ h.address }}</div>
                </div>
              </div>
            </div>
            <div class="form-actions" style="margin-top:1rem">
              <button class="btn-reset-full" @click="resetHotel" :disabled="saving">
                🗑️ 重置为默认数据
              </button>
            </div>
          </div>
        </section>

        <!-- ========== 实时推送状态 ========== -->
        <section v-if="activeTab === 'live'" class="tab-section">
          <div class="section-header">
            <h2>🔴 实时推送状态</h2>
            <p>WebSocket 连接状态，保存后所有访客将实时看到更新</p>
          </div>
          <div class="form-card">
            <div class="ws-detail">
              <div class="ws-row">
                <span class="ws-label">连接状态</span>
                <span class="ws-value" :class="wsConnected ? 'green' : 'red'">
                  {{ wsConnected ? '✅ 已连接' : '❌ 已断开' }}
                </span>
              </div>
              <div class="ws-row">
                <span class="ws-label">WebSocket 地址</span>
                <code>ws://localhost:8000/ws</code>
              </div>
              <div class="ws-row">
                <span class="ws-label">推送机制</span>
                <span class="ws-value">保存后自动广播到所有已连接的访客页面</span>
              </div>
              <div class="ws-row">
                <span class="ws-label">连接数</span>
                <span class="ws-value">当前有 {{ wsCount }} 个活跃连接</span>
              </div>
            </div>
            <div class="info-box">
              💡 <strong>提示：</strong>修改保存后，所有正在浏览首页的访客会立即看到更新后的内容，无需刷新页面。
            </div>
          </div>
        </section>

        <!-- 底部保存栏 -->
        <div class="save-bar">
          <div class="save-info">
            <span v-if="lastSaved" class="last-saved">上次保存：{{ lastSaved }}</span>
            <span v-if="hasChanges" class="unsaved-hint">有未保存的修改</span>
          </div>
          <div class="save-actions">
            <button class="btn-discard" @click="discardChanges" :disabled="!hasChanges">↩ 放弃修改</button>
            <button class="btn-save-main" @click="saveAll" :disabled="saving">
              {{ saving ? '保存中...' : '💾 保存全部' }}
            </button>
          </div>
        </div>

        <!-- 保存状态提示 -->
        <transition name="fade">
          <div v-if="saveStatus" class="save-status-toast" :class="saveStatus.type">
            {{ saveStatus.message }}
          </div>
        </transition>
      </main>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted, onUnmounted, watch } from 'vue'
import { fetchHotelInfo, updateHotelInfo, fetchImages, resetHotelInfo, setupWebSocket } from '../api'

const activeTab = ref('basic')
const saving = ref(false)
const saveStatus = ref(null)
const lastSaved = ref(null)
const history = ref([])
const historyLoading = ref(false)
const newFeature = ref('')
const wsConnected = ref(false)
const wsCount = ref(0)
let ws = null
let originalData = null

const editForm = reactive({
  title: '',
  subtitle: '',
  description: '',
  phone: '',
  address: '',
  banner_image: '',
  features: []
})

const galleryImages = ref([])

const availableImages = ref([])

const quickFeatures = [
  { name: '免费WiFi', icon: '📶' },
  { name: '24小时前台', icon: '🛎️' },
  { name: '停车场', icon: '🅿️' },
  { name: '餐厅', icon: '🍽️' },
  { name: '健身房', icon: '💪' },
  { name: '会议室', icon: '💼' },
  { name: '游泳池', icon: '🏊' },
  { name: 'SPA', icon: '💆' },
  { name: '酒吧', icon: '🍸' },
  { name: '接机服务', icon: '✈️' }
]

const hasChanges = computed(() => {
  if (!originalData) return false
  return (
    editForm.title !== originalData.title ||
    editForm.subtitle !== originalData.subtitle ||
    editForm.description !== originalData.description ||
    editForm.phone !== originalData.phone ||
    editForm.address !== originalData.address ||
    editForm.banner_image !== originalData.banner_image ||
    JSON.stringify(editForm.features) !== JSON.stringify(originalData.features) ||
    JSON.stringify(galleryImages.value) !== JSON.stringify(originalData.gallery_images)
  )
})

const getFeatureIcon = (name) => {
  const f = quickFeatures.find(q => q.name === name)
  return f ? f.icon : '✨'
}

const addFeature = () => {
  const f = newFeature.value.trim()
  if (f && !editForm.features.includes(f)) {
    editForm.features.push(f)
    newFeature.value = ''
  }
}

const removeFeature = (index) => {
  editForm.features.splice(index, 1)
}

const toggleGalleryImage = (url) => {
  const idx = galleryImages.value.indexOf(url)
  if (idx >= 0) {
    galleryImages.value.splice(idx, 1)
  } else if (galleryImages.value.length < 8) {
    galleryImages.value.push(url)
  }
}

const formatDate = (dateStr) => {
  const d = new Date(dateStr)
  return d.toLocaleString('zh-CN', {
    year: 'numeric', month: '2-digit', day: '2-digit',
    hour: '2-digit', minute: '2-digit'
  })
}

const loadHotelInfo = async () => {
  try {
    const data = await fetchHotelInfo()
    Object.assign(editForm, {
      title: data.title || '',
      subtitle: data.subtitle || '',
      description: data.description || '',
      phone: data.phone || '',
      address: data.address || '',
      banner_image: data.banner_image || ''
    })
    editForm.features = Array.isArray(data.features) ? [...data.features] : []
    galleryImages.value = Array.isArray(data.gallery_images) ? [...data.gallery_images] : []
    originalData = {
      title: editForm.title,
      subtitle: editForm.subtitle,
      description: editForm.description,
      phone: editForm.phone,
      address: editForm.address,
      banner_image: editForm.banner_image,
      features: [...editForm.features],
      gallery_images: [...galleryImages.value]
    }
  } catch (error) {
    showToast('error', '加载数据失败: ' + error.message)
  }
}

const loadImages = async () => {
  try {
    const data = await fetchImages()
    availableImages.value = data.images || []
  } catch (error) {
    console.error('加载图片列表失败:', error)
  }
}

const loadHistory = async () => {
  historyLoading.value = true
  try {
    const res = await fetch('/api/hotel/history')
    history.value = await res.json()
  } catch (error) {
    console.error('加载历史失败:', error)
  } finally {
    historyLoading.value = false
  }
}

const showToast = (type, message) => {
  saveStatus.value = { type, message }
  setTimeout(() => { saveStatus.value = null }, 5000)
}

const saveAll = async () => {
  saving.value = true
  saveStatus.value = null
  try {
    await updateHotelInfo({
      title: editForm.title,
      subtitle: editForm.subtitle,
      description: editForm.description,
      phone: editForm.phone,
      address: editForm.address,
      banner_image: editForm.banner_image,
      gallery_images: JSON.stringify(galleryImages.value),
      features: JSON.stringify(editForm.features)
    })
    originalData = {
      title: editForm.title,
      subtitle: editForm.subtitle,
      description: editForm.description,
      phone: editForm.phone,
      address: editForm.address,
      banner_image: editForm.banner_image,
      features: [...editForm.features],
      gallery_images: [...galleryImages.value]
    }
    lastSaved.value = new Date().toLocaleTimeString('zh-CN')
    showToast('success', '✅ 保存成功！首页已自动更新，所有访客实时看到最新内容。')
    if (activeTab.value === 'history') loadHistory()
  } catch (error) {
    showToast('error', '❌ 保存失败: ' + (error.response?.data?.detail || error.message))
  } finally {
    saving.value = false
  }
}

const discardChanges = () => {
  if (!originalData) return
  Object.assign(editForm, {
    title: originalData.title,
    subtitle: originalData.subtitle,
    description: originalData.description,
    phone: originalData.phone,
    address: originalData.address,
    banner_image: originalData.banner_image,
    features: [...originalData.features]
  })
  galleryImages.value = [...originalData.gallery_images]
  showToast('info', '已放弃修改，恢复到上次保存的状态')
}

const resetHotel = async () => {
  if (!confirm('确定要重置所有数据为默认值吗？此操作不可撤销！')) return
  saving.value = true
  try {
    await resetHotelInfo()
    await loadHotelInfo()
    showToast('success', '已重置为默认数据')
    loadHistory()
  } catch (error) {
    showToast('error', '重置失败: ' + error.message)
  } finally {
    saving.value = false
  }
}

const openPreview = () => {
  window.open('http://localhost:5173', '_blank')
}

onMounted(async () => {
  await Promise.all([loadHotelInfo(), loadImages()])

  // WebSocket 连接
  ws = setupWebSocket((msg) => {
    if (msg.type === 'hotel_updated') {
      wsConnected.value = true
      wsCount.value++
    }
    if (msg.type === 'ack') {
      wsConnected.value = true
    }
  })

  ws.onopen = () => { wsConnected.value = true }
  ws.onclose = () => { wsConnected.value = false }
  ws.onerror = () => { wsConnected.value = false }
})

onUnmounted(() => {
  if (ws) ws.close()
})
</script>

<style scoped>
/* ========== 整体布局 ========== */
.admin-page {
  display: flex;
  flex-direction: column;
  height: 100vh;
  background: #f0f2f5;
  font-family: -apple-system, BlinkMacSystemFont, 'PingFang SC', 'Microsoft YaHei', sans-serif;
}

/* ========== 顶部导航 ========== */
.admin-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  background: #1a1a2e;
  color: white;
  padding: 0 2rem;
  height: 60px;
  flex-shrink: 0;
  z-index: 100;
}

.header-left {
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

.logo {
  font-size: 1.6rem;
}

.logo-text {
  font-size: 1.05rem;
  font-weight: 600;
  color: #d4a853;
}

.header-right {
  display: flex;
  gap: 0.75rem;
}

.btn-preview, .btn-home {
  padding: 7px 16px;
  border-radius: 6px;
  border: none;
  cursor: pointer;
  font-size: 0.88rem;
  font-weight: 600;
  transition: all 0.2s;
}

.btn-preview {
  background: rgba(212,168,83,0.15);
  color: #d4a853;
  border: 1px solid rgba(212,168,83,0.4);
}

.btn-preview:hover {
  background: rgba(212,168,83,0.25);
}

.btn-home {
  background: rgba(255,255,255,0.1);
  color: rgba(255,255,255,0.8);
}

.btn-home:hover {
  background: rgba(255,255,255,0.2);
  color: white;
}

/* ========== 主体布局 ========== */
.admin-layout {
  display: flex;
  flex: 1;
  overflow: hidden;
}

/* ========== 侧边栏 ========== */
.admin-sidebar {
  width: 220px;
  background: white;
  border-right: 1px solid #e8e8e8;
  overflow-y: auto;
  flex-shrink: 0;
}

.sidebar-section {
  padding: 1.25rem 0;
  border-bottom: 1px solid #f0f0f0;
}

.sidebar-title {
  font-size: 0.72rem;
  font-weight: 700;
  color: #999;
  letter-spacing: 1px;
  text-transform: uppercase;
  padding: 0 1.25rem;
  margin-bottom: 0.5rem;
}

.sidebar-link {
  display: flex;
  align-items: center;
  gap: 0.6rem;
  padding: 0.65rem 1.25rem;
  color: #444;
  text-decoration: none;
  font-size: 0.9rem;
  cursor: pointer;
  transition: all 0.15s;
  border-left: 3px solid transparent;
}

.sidebar-link:hover {
  background: #f5f5f5;
  color: #1a1a2e;
}

.sidebar-link.active {
  background: #fff8ee;
  color: #d4a853;
  border-left-color: #d4a853;
  font-weight: 600;
}

/* ========== 主内容区 ========== */
.admin-main {
  flex: 1;
  overflow-y: auto;
  padding: 1.5rem;
  padding-bottom: 80px;
  position: relative;
}

/* ========== WebSocket 状态栏 ========== */
.ws-status {
  padding: 8px 16px;
  border-radius: 6px;
  font-size: 0.85rem;
  font-weight: 600;
  margin-bottom: 1.25rem;
  text-align: center;
}

.ws-status.connected {
  background: #e8f5e9;
  color: #2e7d32;
  border: 1px solid #c8e6c9;
}

.ws-status.disconnected {
  background: #f5f5f5;
  color: #757575;
  border: 1px solid #e0e0e0;
}

/* ========== Tab Section ========== */
.tab-section {
  margin-bottom: 2rem;
}

.section-header {
  margin-bottom: 1.25rem;
}

.section-header h2 {
  font-size: 1.4rem;
  color: #1a1a2e;
  margin-bottom: 0.4rem;
}

.section-header p {
  font-size: 0.88rem;
  color: #888;
}

/* ========== 表单卡片 ========== */
.form-card {
  background: white;
  border-radius: 10px;
  padding: 1.75rem;
  box-shadow: 0 1px 4px rgba(0,0,0,0.06);
  border: 1px solid #eee;
}

.form-group {
  margin-bottom: 1.25rem;
}

.form-group:last-child {
  margin-bottom: 0;
}

.form-group label {
  display: block;
  font-size: 0.88rem;
  font-weight: 600;
  color: #333;
  margin-bottom: 6px;
}

.required {
  color: #e53935;
}

.form-group input[type="text"],
.form-group textarea {
  width: 100%;
  padding: 10px 14px;
  border: 1px solid #ddd;
  border-radius: 6px;
  font-size: 0.92rem;
  outline: none;
  transition: border-color 0.2s;
  background: #fafafa;
  color: #222;
}

.form-group input:focus,
.form-group textarea:focus {
  border-color: #d4a853;
  background: white;
}

.form-group textarea {
  resize: vertical;
  line-height: 1.6;
}

.form-row-2 {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1.25rem;
}

/* ========== 图片网格 ========== */
.image-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(160px, 1fr));
  gap: 0.75rem;
  margin-bottom: 1rem;
}

.image-option {
  position: relative;
  border-radius: 8px;
  overflow: hidden;
  cursor: pointer;
  border: 2px solid #eee;
  transition: all 0.2s;
}

.image-option:hover {
  border-color: #d4a853;
  transform: scale(1.02);
}

.image-option.selected {
  border-color: #d4a853;
  box-shadow: 0 0 0 2px rgba(212,168,83,0.3);
}

.image-option img {
  width: 100%;
  height: 110px;
  object-fit: cover;
  display: block;
}

.image-overlay {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  background: linear-gradient(to top, rgba(0,0,0,0.7), transparent);
  color: white;
  font-size: 0.72rem;
  padding: 4px 8px;
  text-align: center;
}

.image-selected-badge {
  position: absolute;
  top: 6px;
  right: 6px;
  background: #d4a853;
  color: white;
  font-size: 0.72rem;
  font-weight: 700;
  padding: 2px 7px;
  border-radius: 10px;
}

.current-image {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  font-size: 0.88rem;
  color: #666;
}

.current-img {
  width: 80px;
  height: 50px;
  object-fit: cover;
  border-radius: 4px;
  border: 1px solid #ddd;
}

/* ========== 客房图库预览 ========== */
.gallery-preview {
  margin-top: 0.75rem;
}

.gallery-preview strong {
  font-size: 0.85rem;
  color: #666;
  display: block;
  margin-bottom: 0.5rem;
}

.gallery-thumb-list {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
}

.gallery-thumb {
  position: relative;
  width: 70px;
}

.gallery-thumb img {
  width: 70px;
  height: 50px;
  object-fit: cover;
  border-radius: 4px;
  border: 1px solid #ddd;
}

.thumb-remove {
  position: absolute;
  top: -6px;
  right: -6px;
  width: 18px;
  height: 18px;
  background: #e53935;
  color: white;
  border: none;
  border-radius: 50%;
  font-size: 0.65rem;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
}

/* ========== 设施标签 ========== */
.features-list {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin-bottom: 1rem;
}

.feature-tag {
  display: flex;
  align-items: center;
  gap: 0.4rem;
  background: #f5f0e8;
  color: #5d4037;
  border: 1px solid #e8dcc8;
  padding: 5px 12px;
  border-radius: 20px;
  font-size: 0.88rem;
}

.feature-remove {
  background: none;
  border: none;
  color: #999;
  cursor: pointer;
  font-size: 0.75rem;
  margin-left: 2px;
}

.feature-remove:hover {
  color: #e53935;
}

.add-feature-row {
  display: flex;
  gap: 0.75rem;
}

.add-feature-row input {
  flex: 1;
  padding: 9px 14px;
  border: 1px solid #ddd;
  border-radius: 6px;
  font-size: 0.92rem;
  outline: none;
  background: #fafafa;
  color: #222;
}

.add-feature-row input:focus {
  border-color: #d4a853;
  background: white;
}

.btn-add {
  padding: 9px 18px;
  background: #d4a853;
  color: #1a1a2e;
  border: none;
  border-radius: 6px;
  font-weight: 600;
  cursor: pointer;
  font-size: 0.9rem;
  white-space: nowrap;
}

.btn-add:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.quick-add {
  margin-top: 0.75rem;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.8rem;
  color: #888;
}

.quick-btn {
  padding: 4px 10px;
  background: #f5f5f5;
  border: 1px solid #e0e0e0;
  border-radius: 20px;
  cursor: pointer;
  font-size: 0.8rem;
  transition: all 0.15s;
  color: #444;
}

.quick-btn:hover:not(:disabled) {
  background: #fff8ee;
  border-color: #d4a853;
  color: #d4a853;
}

.quick-btn:disabled {
  opacity: 0.4;
  cursor: not-allowed;
}

/* ========== 联系方式预览 ========== */
.contact-preview {
  margin-top: 1rem;
  padding: 1rem;
  background: #f9f9f9;
  border-radius: 8px;
}

.contact-preview h4 {
  font-size: 0.85rem;
  color: #666;
  margin-bottom: 0.75rem;
}

.preview-cards {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 0.75rem;
}

.preview-card {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  background: white;
  padding: 0.75rem;
  border-radius: 6px;
  border: 1px solid #eee;
  font-size: 0.88rem;
}

.preview-icon {
  font-size: 1.1rem;
}

.preview-label {
  color: #999;
  font-size: 0.8rem;
}

.preview-value {
  color: #333;
  font-weight: 600;
  margin-left: auto;
}

/* ========== 历史记录 ========== */
.loading-state, .empty-state {
  text-align: center;
  color: #999;
  padding: 2rem;
  font-size: 0.9rem;
}

.history-list {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}

.history-item {
  display: flex;
  gap: 1rem;
  padding: 1rem;
  background: #f9f9f9;
  border-radius: 8px;
  border: 1px solid #eee;
}

.history-time {
  display: flex;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.82rem;
  color: #888;
  white-space: nowrap;
  min-width: 150px;
}

.history-content {
  font-size: 0.85rem;
  color: #555;
  line-height: 1.8;
}

.history-content strong {
  color: #333;
}

/* ========== WebSocket 详情 ========== */
.ws-detail {
  background: #f9f9f9;
  border-radius: 8px;
  padding: 1rem;
  margin-bottom: 1rem;
}

.ws-row {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 0.6rem 0;
  font-size: 0.88rem;
  border-bottom: 1px solid #eee;
}

.ws-row:last-child {
  border-bottom: none;
}

.ws-label {
  min-width: 100px;
  color: #888;
  font-weight: 600;
}

.ws-value {
  color: #333;
}

.ws-value.green { color: #2e7d32; font-weight: 600; }
.ws-value.red { color: #e53935; font-weight: 600; }

code {
  background: #eee;
  padding: 2px 8px;
  border-radius: 4px;
  font-size: 0.82rem;
  color: #c62828;
}

.info-box {
  background: #e3f2fd;
  color: #1565c0;
  padding: 1rem;
  border-radius: 8px;
  font-size: 0.88rem;
  line-height: 1.6;
}

/* ========== 底部保存栏 ========== */
.save-bar {
  position: fixed;
  bottom: 0;
  left: 220px;
  right: 0;
  background: white;
  border-top: 1px solid #e0e0e0;
  padding: 0.85rem 1.5rem;
  display: flex;
  align-items: center;
  justify-content: space-between;
  z-index: 200;
  box-shadow: 0 -2px 10px rgba(0,0,0,0.06);
}

.save-info {
  display: flex;
  gap: 1rem;
  align-items: center;
  font-size: 0.85rem;
}

.last-saved {
  color: #888;
}

.unsaved-hint {
  color: #e53935;
  font-weight: 600;
}

.save-actions {
  display: flex;
  gap: 0.75rem;
}

.btn-discard {
  padding: 9px 20px;
  background: white;
  color: #666;
  border: 1px solid #ddd;
  border-radius: 6px;
  cursor: pointer;
  font-size: 0.9rem;
  transition: all 0.2s;
}

.btn-discard:hover:not(:disabled) {
  border-color: #e53935;
  color: #e53935;
}

.btn-save-main {
  padding: 9px 28px;
  background: #d4a853;
  color: #1a1a2e;
  border: none;
  border-radius: 6px;
  font-weight: 700;
  cursor: pointer;
  font-size: 0.95rem;
  transition: all 0.2s;
}

.btn-save-main:hover:not(:disabled) {
  background: #e6bc6a;
}

.btn-save-main:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.btn-reset-full {
  padding: 9px 20px;
  background: white;
  color: #e53935;
  border: 1px solid #ffcdd2;
  border-radius: 6px;
  cursor: pointer;
  font-size: 0.9rem;
  transition: all 0.2s;
}

.btn-reset-full:hover:not(:disabled) {
  background: #ffebee;
}

/* ========== Toast ========== */
.save-status-toast {
  position: fixed;
  bottom: 80px;
  right: 2rem;
  padding: 12px 20px;
  border-radius: 8px;
  font-size: 0.9rem;
  font-weight: 600;
  box-shadow: 0 4px 16px rgba(0,0,0,0.15);
  z-index: 1000;
}

.save-status-toast.success {
  background: #2e7d32;
  color: white;
}

.save-status-toast.error {
  background: #c62828;
  color: white;
}

.save-status-toast.info {
  background: #1565c0;
  color: white;
}

/* ========== 过渡 ========== */
.fade-enter-active, .fade-leave-active {
  transition: opacity 0.3s;
}
.fade-enter-from, .fade-leave-to {
  opacity: 0;
}

/* ========== 响应式 ========== */
@media (max-width: 900px) {
  .admin-sidebar { display: none; }
  .save-bar { left: 0; }
  .form-row-2 { grid-template-columns: 1fr; }
  .admin-layout { flex-direction: column; }
}
</style>
