import axios from 'axios'

// API 基础配置
const api = axios.create({
  baseURL: '/api',
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json'
  }
})

// 获取酒店首页信息
export const fetchHotelInfo = async () => {
  const response = await api.get('/hotel')
  return response.data
}

// 更新酒店首页信息（动态替换）
export const updateHotelInfo = async (data) => {
  const response = await api.put('/hotel', data)
  return response.data
}

// 获取可用图片列表
export const fetchImages = async () => {
  const response = await api.get('/images')
  return response.data
}

// 重置酒店数据
export const resetHotelInfo = async () => {
  const response = await api.post('/hotel/reset')
  return response.data
}

// WebSocket 连接管理 - 实时监听内容变更
export const setupWebSocket = (onMessage) => {
  const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:'
  const wsUrl = `${protocol}//${window.location.host}/ws`
  
  const ws = new WebSocket(wsUrl)
  
  ws.onopen = () => {
    console.log('WebSocket 连接已建立')
  }
  
  ws.onmessage = (event) => {
    try {
      const message = JSON.parse(event.data)
      onMessage(message)
    } catch (e) {
      console.error('解析消息失败:', e)
    }
  }
  
  ws.onerror = (error) => {
    console.error('WebSocket 错误:', error)
  }
  
  ws.onclose = () => {
    console.log('WebSocket 连接已关闭，5秒后重连...')
    setTimeout(() => setupWebSocket(onMessage), 5000)
  }
  
  return ws
}

export default api
