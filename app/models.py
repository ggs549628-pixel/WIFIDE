from datetime import datetime, timezone
from sqlalchemy import String, Integer, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .database import Base

def utcnow():
    return datetime.now(timezone.utc)

class Router(Base):
    __tablename__ = "routers"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    address: Mapped[str] = mapped_column(String(255), nullable=False)
    ros_version: Mapped[str] = mapped_column(String(40), default="unknown")
    connection_mode: Mapped[str] = mapped_column(String(30), default="wireguard")
    enabled: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)

class Voucher(Base):
    __tablename__ = "vouchers"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    code: Mapped[str] = mapped_column(String(80), unique=True, index=True)
    profile: Mapped[str] = mapped_column(String(80), default="default")
    validity_minutes: Mapped[int] = mapped_column(Integer, default=0)
    status: Mapped[str] = mapped_column(String(20), default="unused")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)

class CustomerSession(Base):
    __tablename__ = "customer_sessions"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    router_id: Mapped[int | None] = mapped_column(ForeignKey("routers.id"), nullable=True)
    username: Mapped[str] = mapped_column(String(100))
    ip_address: Mapped[str | None] = mapped_column(String(64), nullable=True)
    mac_address: Mapped[str | None] = mapped_column(String(32), nullable=True)
    status: Mapped[str] = mapped_column(String(20), default="unknown")
    router = relationship("Router")
