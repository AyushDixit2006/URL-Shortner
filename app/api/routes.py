from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from app.database.connection import SessionLocal
from app.schemas.url import URLCreate, URLResponse
from app.services.url_service import create_short_url, get_original_url


router = APIRouter()


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@router.post("/shorten", response_model=URLResponse)
def shorten_url(
    request: URLCreate,
    db: Session = Depends(get_db)
):
    url = create_short_url(
        db=db,
        original_url=str(request.url)
    )

    return URLResponse(
        short_code=url.short_code,
        short_url=f"http://localhost:8000/{url.short_code}"
    )


@router.get("/{short_code}")
def redirect_to_original_url(
    short_code: str,
    db: Session = Depends(get_db)
):
    url = get_original_url(
        db=db,
        short_code=short_code
    )

    if url is None:
        raise HTTPException(
            status_code=404,
            detail="Short URL not found"
        )

    url.click_count += 1
    db.commit()

    return RedirectResponse(
        url=url.original_url,
        status_code=307
    )