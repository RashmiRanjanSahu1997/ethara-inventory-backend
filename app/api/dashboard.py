from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.dashboard import DashboardSummary, InventorySummary, SalesSummary
from app.services.dashboard_service import DashboardService

router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("", response_model=DashboardSummary)
def dashboard_summary(db: Session = Depends(get_db)):
    return DashboardService(db).summary()


@router.get("/inventory", response_model=InventorySummary)
def inventory_summary(db: Session = Depends(get_db)):
    summary = DashboardService(db).summary()
    return {
        "total_products": summary["total_products"],
        "total_stock": summary["total_stock"],
        "low_stock_products": summary["low_stock_products"],
    }


@router.get("/sales", response_model=SalesSummary)
def sales_summary(db: Session = Depends(get_db)):
    summary = DashboardService(db).summary()
    return {"total_orders": summary["total_orders"], "total_revenue": summary["total_revenue"]}
