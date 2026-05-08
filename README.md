# Dynamic Content Platform - 动态内容管理平台

一个基于 Vue.js + FastAPI 的前后端分离项目，实现后端动态替换前端页面内容的功能。

## 🚀 项目特性

- ✅ 前后端分离架构
- ✅ RESTful API 设计
- ✅ 实时内容更新（WebSocket）
- ✅ 响应式设计
- ✅ 内容版本管理

## 📦 技术栈

### 前端
- Vue 3 + Composition API
- Vite 构建工具
- Axios HTTP 客户端
- WebSocket 实时通信

### 后端
- FastAPI (Python)
- SQLite 数据库
- Pydantic 数据验证
- WebSocket 支持

## 🛠️ 安装步骤

### 1. 克隆项目
```bash
git clone <repository-url>
cd dynamic-content-platform
```

### 2. 安装后端依赖
```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
```

### 3. 启动后端服务
```bash
python main.py
```
后端将运行在 http://localhost:8000

### 4. 安装前端依赖
```bash
cd ../frontend
npm install
```

### 5. 启动前端开发服务器
```bash
npm run dev
```
前端将运行在 http://localhost:5173

## 📖 使用说明

### API 端点

#### 获取页面内容
```
GET /api/pages/{page_id}
```

#### 更新页面内容
```
PUT /api/pages/{page_id}
Body: {
  "title": "页面标题",
  "content": "页面内容",
  "metadata": {}
}
```

#### 获取所有页面列表
```
GET /api/pages
```

#### WebSocket 实时更新
```
WS /ws
连接后可接收页面内容变更通知
```

### 前端组件

#### ContentRenderer
动态内容渲染组件，支持：
- 标题渲染
- 富文本内容渲染
- 元数据展示
- 自动刷新

## 🎯 核心功能演示

1. **内容管理**
   - 通过后端 API 创建和更新页面内容
   - 内容实时同步到前端显示

2. **实时更新**
   - WebSocket 连接保持实时通信
   - 内容变更立即推送到所有连接的客户端

3. **版本控制**
   - 每次更新保存历史版本
   - 支持回滚到指定版本

## 🔧 配置说明

### 后端环境变量 (.env)
```
DATABASE_URL=sqlite:///./app.db
SECRET_KEY=your-secret-key-here
ALLOWED_ORIGINS=http://localhost:5173
```

### 前端配置 (vite.config.js)
```javascript
server: {
  proxy: {
    '/api': 'http://localhost:8000',
    '/ws': 'ws://localhost:8000'
  }
}
```

## 📝 示例代码

### 更新页面内容（Python）
```python
import requests

response = requests.put(
    'http://localhost:8000/api/pages/home',
    json={
        'title': '欢迎页面',
        'content': '这是动态更新的内容',
        'metadata': {
            'author': '管理员',
            'updated_at': '2024-01-01'
        }
    }
)
print(response.json())
```

### 前端调用
```javascript
import { ref } from 'vue'
import { fetchPage } from './api'

const pageContent = ref({})

async function loadPage(pageId) {
  pageContent.value = await fetchPage(pageId)
}
```

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

## 📄 License

MIT
