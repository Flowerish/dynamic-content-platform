<template>
  <div class="hotel-home">
    <!-- 顶部导航栏 -->
    <header class="navbar">
      <div class="navbar-inner">
        <div class="logo">{{ hotel.title || 'XX酒店' }}</div>
        <nav class="nav-links">
          <a href="#banner">首页</a>
          <a href="#about">关于我们</a>
          <a href="#gallery">客房展示</a>
          <a href="#features">酒店设施</a>
          <a href="#contact">联系我们</a>
        </nav>
        <div class="nav-phone">
          <span class="phone-icon">📞</span>
          <span>{{ hotel.phone || '400-123-4567' }}</span>
        </div>
      </div>
    </header>

    <!-- Banner 轮播区 -->
    <section id="banner" class="banner">
      <div class="banner-overlay"></div>
      <img
        :src="hotel.banner_image || '/images/2.webp'"
        :alt="hotel.title"
        class="banner-img"
      />
      <div class="banner-content">
        <h1 class="banner-title">{{ hotel.title || 'XX酒店' }}</h1>
        <p class="banner-subtitle">{{ hotel.subtitle || '您的理想之选' }}</p>
        <p class="banner-desc">{{ hotel.description || '' }}</p>
        <div class="banner-actions">
          <a href="#gallery" class="btn btn-primary">查看客房</a>
          <a href="#contact" class="btn btn-outline">立即预订</a>
        </div>
      </div>
    </section>

    <!-- 关于我们 -->
    <section id="about" class="section about-section">
      <div class="container">
        <h2 class="section-title">关于我们</h2>
        <p class="about-text">{{ hotel.description || '欢迎莅临XX酒店，我们为您提供舒适的住宿环境和优质的服务体验。' }}</p>
        <div class="about-cards">
          <div class="about-card">
            <div class="card-icon">🏨</div>
            <h3>舒适客房</h3>
            <p>精心设计的客房，配备高品质床品与现代化设施</p>
          </div>
          <div class="about-card">
            <div class="card-icon">🍽️</div>
            <h3>美食餐饮</h3>
            <p>精选食材，由名厨主理，为您呈现味蕾盛宴</p>
          </div>
          <div class="about-card">
            <div class="card-icon">💼</div>
            <h3>商务会议</h3>
            <p>专业会议设施，满足各类商务活动需求</p>
          </div>
        </div>
      </div>
    </section>

    <!-- 客房展示 -->
    <section id="gallery" class="section gallery-section">
      <div class="container">
        <h2 class="section-title">客房展示</h2>
        <div class="gallery-grid">
          <div
            v-for="(img, index) in galleryList"
            :key="index"
            class="gallery-item"
          >
            <img :src="img" :alt="'客房图片 ' + (index + 1)" />
            <div class="gallery-caption">
              {{ galleryCaptions[index] || ('客房 ' + (index + 1)) }}
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 酒店设施/特色 -->
    <section id="features" class="section features-section">
      <div class="container">
        <h2 class="section-title">酒店设施</h2>
        <div class="features-grid">
          <div
            v-for="(feature, index) in featuresList"
            :key="index"
            class="feature-item"
          >
            <span class="feature-icon">{{ featureIcons[index] || '✨' }}</span>
            <span>{{ feature }}</span>
          </div>
        </div>
      </div>
    </section>

    <!-- 联系我们 -->
    <section id="contact" class="section contact-section">
      <div class="container">
        <h2 class="section-title">联系我们</h2>
        <div class="contact-info">
          <div class="contact-card">
            <div class="contact-icon">📍</div>
            <h4>地址</h4>
            <p>{{ hotel.address || 'XX市XX区XX路XX号' }}</p>
          </div>
          <div class="contact-card">
            <div class="contact-icon">📞</div>
            <h4>联系电话</h4>
            <p><a :href="'tel:' + (hotel.phone || '400-123-4567')">{{ hotel.phone || '400-123-4567' }}</a></p>
          </div>
          <div class="contact-card">
            <div class="contact-icon">🕐</div>
            <h4>前台服务</h4>
            <p>24小时全天候服务</p>
          </div>
        </div>
      </div>
    </section>

    <!-- 页脚 -->
    <footer class="footer">
      <p>&copy; {{ currentYear }} {{ hotel.title || 'XX酒店' }} · 版权所有</p>
      <p class="footer-note">本页面内容可通过后台 API 动态更新</p>
    </footer>

  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted, onUnmounted } from 'vue'
import { fetchHotelInfo, setupWebSocket } from '../api'

// 酒店数据
const hotel = reactive({
  title: '',
  subtitle: '',
  description: '',
  phone: '',
  address: '',
  banner_image: '',
  gallery_images: [],
  features: []
})

// 状态
let ws = null

// 计算属性
const currentYear = computed(() => new Date().getFullYear())

const galleryList = computed(() => {
  if (hotel.gallery_images && hotel.gallery_images.length > 0) {
    return hotel.gallery_images
  }
  // 默认图片
  return [
    '/images/1.jpeg',
    '/images/3.webp',
    '/images/4.webp',
    '/images/5.webp'
  ]
})

const galleryCaptions = computed(() => {
  return ['温馨现代客房', '豪华套房', '精致标准间', '酒店外观']
})

const featuresList = computed(() => {
  if (hotel.features && hotel.features.length > 0) {
    return hotel.features
  }
  return ['免费WiFi', '24小时前台', '停车场', '餐厅', '健身房', '会议室']
})

const featureIcons = computed(() => {
  const iconMap = {
    '免费WiFi': '📶',
    '24小时前台': '🛎️',
    '停车场': '🅿️',
    '餐厅': '🍽️',
    '健身房': '💪',
    '会议室': '💼',
    '游泳池': '🏊',
    'SPA': '💆',
    '酒吧': '🍸'
  }
  return featuresList.value.map(f => iconMap[f] || '✨')
})

// 加载酒店信息
const loadHotelInfo = async () => {
  try {
    const data = await fetchHotelInfo()
    Object.assign(hotel, {
      title: data.title || '',
      subtitle: data.subtitle || '',
      description: data.description || '',
      phone: data.phone || '',
      address: data.address || '',
      banner_image: data.banner_image || '',
      gallery_images: data.gallery_images || [],
      features: data.features || []
    })
    
  } catch (error) {
    console.error('加载酒店信息失败:', error)
  }
}

onMounted(async () => {
  await loadHotelInfo()
  
  // 建立 WebSocket 连接，监听后端推送的变更
  ws = setupWebSocket((message) => {
    if (message.type === 'hotel_updated' && message.data) {
      console.log('收到后端推送更新:', message.data)
      const d = message.data
      Object.assign(hotel, {
        title: d.title || '',
        subtitle: d.subtitle || '',
        description: d.description || '',
        phone: d.phone || '',
        address: d.address || '',
        banner_image: d.banner_image || '',
        gallery_images: d.gallery_images || [],
        features: d.features || []
      })
    }
  })
})

onUnmounted(() => {
  if (ws) ws.close()
})
</script>

<style scoped>
/* ========== 导航栏 ========== */
.navbar {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 1000;
  background: rgba(20, 20, 30, 0.92);
  backdrop-filter: blur(12px);
  padding: 0 2rem;
}

.navbar-inner {
  max-width: 1200px;
  margin: 0 auto;
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 70px;
}

.logo {
  font-size: 1.5rem;
  font-weight: 700;
  color: #d4a853;
  letter-spacing: 2px;
}

.nav-links {
  display: flex;
  gap: 2rem;
}

.nav-links a {
  color: rgba(255,255,255,0.85);
  text-decoration: none;
  font-size: 0.95rem;
  transition: color 0.3s;
}

.nav-links a:hover {
  color: #d4a853;
}

.nav-phone {
  color: #d4a853;
  font-weight: 600;
  font-size: 1rem;
}

.phone-icon {
  margin-right: 4px;
}

/* ========== Banner ========== */
.banner {
  position: relative;
  height: 100vh;
  min-height: 600px;
  overflow: hidden;
  display: flex;
  align-items: center;
  justify-content: center;
}

.banner-img {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center;
}

.banner-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: linear-gradient(
    to bottom,
    rgba(0,0,0,0.5) 0%,
    rgba(0,0,0,0.3) 50%,
    rgba(0,0,0,0.6) 100%
  );
  z-index: 1;
}

.banner-content {
  position: relative;
  z-index: 2;
  text-align: center;
  color: white;
  max-width: 800px;
  padding: 0 2rem;
}

.banner-title {
  font-size: 4rem;
  font-weight: 700;
  letter-spacing: 8px;
  margin-bottom: 1rem;
  text-shadow: 2px 4px 12px rgba(0,0,0,0.5);
}

.banner-subtitle {
  font-size: 1.6rem;
  color: #d4a853;
  letter-spacing: 4px;
  margin-bottom: 1.5rem;
  font-weight: 300;
}

.banner-desc {
  font-size: 1.15rem;
  line-height: 1.8;
  opacity: 0.9;
  margin-bottom: 2.5rem;
  max-width: 600px;
  margin-left: auto;
  margin-right: auto;
}

.banner-actions {
  display: flex;
  gap: 1rem;
  justify-content: center;
}

.btn {
  display: inline-block;
  padding: 14px 36px;
  border-radius: 4px;
  font-size: 1rem;
  font-weight: 600;
  text-decoration: none;
  transition: all 0.3s ease;
  cursor: pointer;
  border: none;
}

.btn-primary {
  background: #d4a853;
  color: #1a1a2e;
}

.btn-primary:hover {
  background: #e6bc6a;
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(212,168,83,0.4);
}

.btn-outline {
  background: transparent;
  color: white;
  border: 2px solid rgba(255,255,255,0.6);
}

.btn-outline:hover {
  border-color: #d4a853;
  color: #d4a853;
}

/* ========== 通用 Section ========== */
.section {
  padding: 80px 0;
}

.container {
  max-width: 1100px;
  margin: 0 auto;
  padding: 0 2rem;
}

.section-title {
  text-align: center;
  font-size: 2.2rem;
  font-weight: 700;
  color: #1a1a2e;
  margin-bottom: 3rem;
  position: relative;
}

.section-title::after {
  content: '';
  display: block;
  width: 60px;
  height: 3px;
  background: #d4a853;
  margin: 1rem auto 0;
}

/* ========== 关于我们 ========== */
.about-section {
  background: white;
}

.about-text {
  text-align: center;
  font-size: 1.1rem;
  color: #555;
  max-width: 700px;
  margin: 0 auto 3rem;
  line-height: 1.9;
}

.about-cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 2rem;
}

.about-card {
  text-align: center;
  padding: 2.5rem 2rem;
  border-radius: 8px;
  background: #fafafa;
  transition: transform 0.3s, box-shadow 0.3s;
}

.about-card:hover {
  transform: translateY(-6px);
  box-shadow: 0 12px 30px rgba(0,0,0,0.08);
}

.card-icon {
  font-size: 3rem;
  margin-bottom: 1rem;
}

.about-card h3 {
  font-size: 1.25rem;
  color: #1a1a2e;
  margin-bottom: 0.75rem;
}

.about-card p {
  color: #777;
  font-size: 0.95rem;
  line-height: 1.6;
}

/* ========== 客房展示 ========== */
.gallery-section {
  background: #f8f8f8;
}

.gallery-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 1.5rem;
}

.gallery-item {
  border-radius: 10px;
  overflow: hidden;
  box-shadow: 0 4px 16px rgba(0,0,0,0.08);
  transition: transform 0.3s;
}

.gallery-item:hover {
  transform: scale(1.03);
}

.gallery-item img {
  width: 100%;
  height: 220px;
  object-fit: cover;
  display: block;
}

.gallery-caption {
  background: #1a1a2e;
  color: white;
  text-align: center;
  padding: 10px;
  font-size: 0.95rem;
}

/* ========== 酒店设施 ========== */
.features-section {
  background: white;
}

.features-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
  gap: 1.5rem;
  max-width: 800px;
  margin: 0 auto;
}

.feature-item {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 1.2rem 1.5rem;
  background: #fafafa;
  border-radius: 8px;
  font-size: 1rem;
  color: #333;
  transition: background 0.3s;
}

.feature-item:hover {
  background: #f0e8d5;
}

.feature-icon {
  font-size: 1.5rem;
}

/* ========== 联系我们 ========== */
.contact-section {
  background: #1a1a2e;
  color: white;
}

.contact-section .section-title {
  color: white;
}

.contact-info {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 2rem;
}

.contact-card {
  text-align: center;
  padding: 2rem;
  background: rgba(255,255,255,0.06);
  border-radius: 10px;
  border: 1px solid rgba(212,168,83,0.2);
}

.contact-icon {
  font-size: 2.5rem;
  margin-bottom: 1rem;
}

.contact-card h4 {
  font-size: 1.15rem;
  color: #d4a853;
  margin-bottom: 0.5rem;
}

.contact-card p {
  opacity: 0.85;
  font-size: 0.98rem;
}

.contact-card a {
  color: #d4a853;
  text-decoration: none;
}

.contact-card a:hover {
  text-decoration: underline;
}

/* ========== 页脚 ========== */
.footer {
  background: #111;
  color: rgba(255,255,255,0.5);
  text-align: center;
  padding: 2rem;
  font-size: 0.9rem;
}

.footer-note {
  margin-top: 0.5rem;
  font-size: 0.82rem;
  opacity: 0.5;
}

/* ========== 响应式 ========== */
@media (max-width: 768px) {
  .navbar-inner {
    flex-wrap: wrap;
    height: auto;
    padding: 1rem 0;
  }

  .nav-links {
    display: none;
  }

  .banner-title {
    font-size: 2.5rem;
    letter-spacing: 4px;
  }

  .banner-subtitle {
    font-size: 1.2rem;
  }
}
</style>
