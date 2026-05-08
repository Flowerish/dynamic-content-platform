import sys
import os
from pathlib import Path

# 确保 backend 目录在 Python 搜索路径中，避免 "No module named 'database'" 错误
backend_dir = Path(__file__).parent.resolve()
if str(backend_dir) not in sys.path:
    sys.path.insert(0, str(backend_dir))

from fastapi import FastAPI, HTTPException, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from typing import List, Dict, Any
import json
from datetime import datetime

from database import SessionLocal, engine, Base, HotelInfo, HotelInfoHistory
from pydantic import BaseModel

# 创建数据库表
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="XX酒店管理系统",
    description="酒店首页动态内容管理 API",
    version="1.0.0"
)

# 获取当前文件所在目录（backend 目录）
BASE_DIR = Path(__file__).parent.resolve()
# 酒店图片目录（桌面上的 hotel_img）
HOTEL_IMG_DIR = BASE_DIR / ".." / "frontend" / "hotel_img"

# CORS 配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 挂载静态文件服务 - 提供酒店图片访问
@app.get("/images/{filename}")
async def get_hotel_image(filename: str):
    """获取酒店图片"""
    file_path = HOTEL_IMG_DIR / filename
    if not file_path.exists():
        raise HTTPException(status_code=404, detail=f"图片 {filename} 不存在")
    return FileResponse(str(file_path))

@app.get("/api/images")
async def list_images():
    """列出所有可用的酒店图片"""
    images = []
    if HOTEL_IMG_DIR.exists():
        for f in HOTEL_IMG_DIR.iterdir():
            if f.suffix.lower() in ('.jpg', '.jpeg', '.png', '.webp', '.gif'):
                images.append({
                    "name": f.name,
                    "url": f"/images/{f.name}"
                })
    return {"images": images}

# Pydantic 模型
class HotelInfoCreate(BaseModel):
    title: str
    subtitle: str = ""
    description: str = ""
    phone: str = ""
    address: str = ""
    banner_image: str = ""
    gallery_images: str = ""  # JSON 数组字符串
    features: str = ""  # JSON 数组字符串

class HotelInfoUpdate(BaseModel):
    title: str = None
    subtitle: str = None
    description: str = None
    phone: str = None
    address: str = None
    banner_image: str = None
    gallery_images: str = None
    features: str = None

class HotelInfoResponse(BaseModel):
    id: int
    title: str
    subtitle: str
    description: str
    phone: str
    address: str
    banner_image: str
    gallery_images: str
    features: str
    updated_at: datetime
    
    class Config:
        from_attributes = True

# WebSocket 连接管理
class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)

    async def broadcast(self, message: str):
        for connection in self.active_connections[:]:
            try:
                await connection.send_text(message)
            except Exception:
                pass

manager = ConnectionManager()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ========== API 端点 ==========

@app.get("/")
async def root():
    return {
        "message": "XX酒店管理系统 API",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/api/hotel", response_model=HotelInfoResponse)
async def get_hotel_info():
    """获取酒店首页信息"""
    db = SessionLocal()
    try:
        hotel = db.query(HotelInfo).first()
        if not hotel:
            # 返回默认数据
            return HotelInfoResponse(
                id=0,
                title="XX酒店",
                subtitle="您的理想之选",
                description="欢迎莅临XX酒店，我们为您提供舒适的住宿环境和优质的服务体验。",
                phone="400-123-4567",
                address="XX市XX区XX路XX号",
                banner_image="/images/2.webp",
                gallery_images=json.dumps(["/images/1.jpeg", "/images/3.webp", "/images/4.webp", "/images/5.webp"]),
                features=json.dumps(["免费WiFi", "24小时前台", "停车场", "餐厅", "健身房", "会议室"]),
                updated_at=datetime.utcnow()
            )
        return hotel
    finally:
        db.close()

@app.put("/api/hotel", response_model=HotelInfoResponse)
async def update_hotel_info(update_data: HotelInfoUpdate):
    """更新酒店首页信息（动态替换）"""
    db = SessionLocal()
    try:
        hotel = db.query(HotelInfo).first()
        
        if not hotel:
            # 首次创建
            hotel = HotelInfo(
                title=update_data.title or "XX酒店",
                subtitle=update_data.subtitle or "",
                description=update_data.description or "",
                phone=update_data.phone or "",
                address=update_data.address or "",
                banner_image=update_data.banner_image or "",
                gallery_images=update_data.gallery_images or "[]",
                features=update_data.features or "[]"
            )
            db.add(hotel)
            db.commit()
            db.refresh(hotel)
        else:
            # 保存历史版本
            history = HotelInfoHistory(
                title=hotel.title,
                subtitle=hotel.subtitle,
                description=hotel.description,
                phone=hotel.phone,
                address=hotel.address,
                banner_image=hotel.banner_image,
                gallery_images=hotel.gallery_images,
                features=hotel.features
            )
            db.add(history)
            
            # 更新字段
            if update_data.title is not None:
                hotel.title = update_data.title
            if update_data.subtitle is not None:
                hotel.subtitle = update_data.subtitle
            if update_data.description is not None:
                hotel.description = update_data.description
            if update_data.phone is not None:
                hotel.phone = update_data.phone
            if update_data.address is not None:
                hotel.address = update_data.address
            if update_data.banner_image is not None:
                hotel.banner_image = update_data.banner_image
            if update_data.gallery_images is not None:
                hotel.gallery_images = update_data.gallery_images
            if update_data.features is not None:
                hotel.features = update_data.features
            
            hotel.updated_at = datetime.utcnow()
            db.commit()
            db.refresh(hotel)
        
        # 广播更新通知到所有前端连接
        await manager.broadcast(json.dumps({
            "type": "hotel_updated",
            "data": {
                "title": hotel.title,
                "subtitle": hotel.subtitle,
                "description": hotel.description,
                "phone": hotel.phone,
                "address": hotel.address,
                "banner_image": hotel.banner_image,
                "gallery_images": json.loads(hotel.gallery_images) if hotel.gallery_images else [],
                "features": json.loads(hotel.features) if hotel.features else [],
                "updated_at": hotel.updated_at.isoformat()
            }
        }))
        
        return hotel
    finally:
        db.close()

@app.get("/api/hotel/history")
async def get_hotel_history():
    """获取酒店信息修改历史"""
    db = SessionLocal()
    try:
        history = db.query(HotelInfoHistory).order_by(
            HotelInfoHistory.created_at.desc()
        ).all()
        return history
    finally:
        db.close()

@app.post("/api/hotel/reset")
async def reset_hotel_info():
    """重置为默认数据"""
    db = SessionLocal()
    try:
        # 清除现有数据
        db.query(HotelInfo).delete()
        db.query(HotelInfoHistory).delete()
        db.commit()
        return {"message": "已重置为默认数据"}
    finally:
        db.close()

# WebSocket 端点
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket 连接，用于实时推送酒店信息变更"""
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            try:
                message = json.loads(data)
                await websocket.send_text(json.dumps({
                    "type": "ack",
                    "message": "消息已接收"
                }))
            except json.JSONDecodeError:
                await websocket.send_text(json.dumps({
                    "type": "error",
                    "message": "无效的JSON格式"
                }))
    except WebSocketDisconnect:
        manager.disconnect(websocket)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
