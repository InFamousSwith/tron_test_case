from typing import List

import requests
import tronpy

from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

import models
import schemas
import tron_client
from database import engine, SessionLocal
from models import WalletRequest

app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/wallet", response_model=schemas.WalletInfo)
def get_wallet_info(payload: schemas.WalletRequestCreate, db: Session = Depends(get_db)):
    try:
        info = tron_client.get_wallet_info(payload.address)
    except tronpy.exceptions.BadAddress:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid Tron address format."
        )
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 429:
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail="Too many requests to Tron API. Please try again later."
            )
        else:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="Tron API service unavailable. Please try again later."
            )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Unexpected error: {str(e)}"
        )

    db_entry = WalletRequest(address=payload.address)
    db.add(db_entry)
    db.commit()
    db.refresh(db_entry)

    if info is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Wallet not found on Tron network."
        )

    return info


@app.get("/get_last_requests", response_model=List[schemas.WalletRequestResponse])
def get_wallet_requests(limit: int = 10, db: Session = Depends(get_db)):
    return db.query(WalletRequest).order_by(WalletRequest.timestamp.desc()).limit(limit).all()


if __name__ == "__main__":
    import uvicorn
    models.Base.metadata.create_all(bind=engine)
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
