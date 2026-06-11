from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.schemas.inventory_schema import (
    StockIn,
    StockOut
)
from app.services.inventory_service import (
    InventoryService
)

router = APIRouter(
    prefix="/inventory",
    tags=["Inventory Management"]
)


@router.post("/stock-in")
def stock_in(
    inventory: StockIn,
    db: Session = Depends(get_db)
):

    try:

        return InventoryService.stock_in(
            db,
            inventory
        )

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.post("/stock-out")
def stock_out(
    inventory: StockOut,
    db: Session = Depends(get_db)
):

    try:

        return InventoryService.stock_out(
            db,
            inventory
        )

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.get("/history")
def inventory_history(
    db: Session = Depends(get_db)
):

    return InventoryService.inventory_history(
        db
    )