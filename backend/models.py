# 酒店信息数据模型

from pydantic import BaseModel
from typing import Dict, Any, Optional, List
from datetime import datetime

class HotelInfoBase(BaseModel):
    """酒店信息基础模型"""
    title: str
    subtitle: str = ""
    description: str = ""
    phone: str = ""
    address: str = ""
    banner_image: str = ""
    gallery_images: List[str] = []
    features: List[str] = []

class HotelInfoCreate(HotelInfoBase):
    """创建酒店信息"""
    pass

class HotelInfoUpdate(BaseModel):
    """更新酒店信息（所有字段可选）"""
    title: Optional[str] = None
    subtitle: Optional[str] = None
    description: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    banner_image: Optional[str] = None
    gallery_images: Optional[List[str]] = None
    features: Optional[List[str]] = None

class HotelInfoResponse(HotelInfoBase):
    """酒店信息响应模型"""
    id: int
    updated_at: datetime
    
    class Config:
        from_attributes = True

class HotelInfoHistoryResponse(BaseModel):
    """历史记录响应模型"""
    id: int
    title: str
    subtitle: str
    description: str
    phone: str
    address: str
    banner_image: str
    gallery_images: List[str]
    features: List[str]
    created_at: datetime
    
    class Config:
        from_attributes = True

class WebSocketMessage(BaseModel):
    """WebSocket 消息模型"""
    type: str
    data: Optional[Dict[str, Any]] = None
    message: Optional[str] = None
