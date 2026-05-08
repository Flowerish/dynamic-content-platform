from sqlalchemy import Column, String, Text, JSON, DateTime, Integer, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import os

Base = declarative_base()

class HotelInfo(Base):
    """酒店首页信息模型"""
    __tablename__ = "hotel_info"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(255), nullable=False, default="XX酒店")
    subtitle = Column(String(255), default="")
    description = Column(Text, default="")
    phone = Column(String(50), default="")
    address = Column(String(500), default="")
    banner_image = Column(String(500), default="")
    gallery_images = Column(JSON, default=[])  # 图片URL列表
    features = Column(JSON, default=[])  # 酒店特色列表
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class HotelInfoHistory(Base):
    """酒店信息修改历史"""
    __tablename__ = "hotel_info_history"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(255))
    subtitle = Column(String(255))
    description = Column(Text)
    phone = Column(String(50))
    address = Column(String(500))
    banner_image = Column(String(500))
    gallery_images = Column(JSON)
    features = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)

# 数据库配置
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./hotel.db")

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
