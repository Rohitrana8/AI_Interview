from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.auth import oauth2_scheme, verify_token
from app.crud import get_user_by_email

router = APIRouter(tags=["Users"])


@router.get("/me")
def get_me(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    email = verify_token(token)

    user = get_user_by_email(db, email)

    return {
        "id": user.id,
        "full_name": user.full_name,
        "email": user.email
    }