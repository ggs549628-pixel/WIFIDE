from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from sqlalchemy import select, func
from .config import settings
from .database import Base, engine, get_db
from .models import Router, Voucher, CustomerSession
from .schemas import RouterCreate, RouterOut, VoucherCreate, VoucherOut, CustomerOut

Base.metadata.create_all(bind=engine)
app = FastAPI(title=settings.app_name, version="0.1.0")

@app.get("/", response_class=HTMLResponse)
def home():
    return HTMLResponse(open("app/static/index.html", encoding="utf-8").read())

@app.get("/api/dashboard")
def dashboard(db: Session = Depends(get_db)):
    return {
        "routers_total": db.scalar(select(func.count()).select_from(Router)) or 0,
        "routers_enabled": db.scalar(select(func.count()).select_from(Router).where(Router.enabled.is_(True))) or 0,
        "vouchers_total": db.scalar(select(func.count()).select_from(Voucher)) or 0,
        "vouchers_unused": db.scalar(select(func.count()).select_from(Voucher).where(Voucher.status == "unused")) or 0,
        "customers_tracked": db.scalar(select(func.count()).select_from(CustomerSession)) or 0,
        "live_monitoring": "not_connected"
    }

@app.post("/api/routers", response_model=RouterOut)
def add_router(payload: RouterCreate, db: Session = Depends(get_db)):
    item = Router(**payload.model_dump())
    db.add(item); db.commit(); db.refresh(item)
    return item

@app.get("/api/routers", response_model=list[RouterOut])
def list_routers(db: Session = Depends(get_db)):
    return list(db.scalars(select(Router).order_by(Router.id.desc())))

@app.delete("/api/routers/{router_id}")
def delete_router(router_id: int, db: Session = Depends(get_db)):
    item = db.get(Router, router_id)
    if not item: raise HTTPException(404, "Router not found")
    db.delete(item); db.commit()
    return {"ok": True}

@app.post("/api/vouchers", response_model=VoucherOut)
def add_voucher(payload: VoucherCreate, db: Session = Depends(get_db)):
    if db.scalar(select(Voucher).where(Voucher.code == payload.code)):
        raise HTTPException(409, "Voucher code already exists")
    item = Voucher(**payload.model_dump())
    db.add(item); db.commit(); db.refresh(item)
    return item

@app.get("/api/vouchers", response_model=list[VoucherOut])
def list_vouchers(db: Session = Depends(get_db)):
    return list(db.scalars(select(Voucher).order_by(Voucher.id.desc())))

@app.get("/api/customers", response_model=list[CustomerOut])
def list_customers(db: Session = Depends(get_db)):
    return list(db.scalars(select(CustomerSession).order_by(CustomerSession.id.desc())))

@app.get("/health")
def health():
    return {"status": "ok", "app": settings.app_name}
