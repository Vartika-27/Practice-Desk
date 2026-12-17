from collections.abc import Generator
from uuid import UUID
import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from app.core.security import decode_access_token
from app.db.session import get_db
from app.models import User, FirmMembership, ClientMembership

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")


def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> User:
    try:
        user_id = decode_access_token(token)
    except (jwt.InvalidTokenError, ValueError, KeyError):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired access token", headers={"WWW-Authenticate": "Bearer"})
    user = db.get(User, user_id)
    if not user or not user.is_active:
        raise HTTPException(status_code=401, detail="User is inactive or does not exist")
    return user


def require_firm_membership(db: Session, user_id: UUID, firm_id: UUID) -> FirmMembership:
    membership = db.query(FirmMembership).filter_by(user_id=user_id, firm_id=firm_id).first()
    if not membership:
        raise HTTPException(status_code=404, detail="Firm not found")
    return membership


def require_client_membership(db: Session, user_id: UUID, firm_id: UUID, client_id: UUID) -> ClientMembership:
    membership = db.query(ClientMembership).filter_by(user_id=user_id, firm_id=firm_id, client_id=client_id).first()
    if not membership:
        raise HTTPException(status_code=404, detail="Client workspace not found")
    return membership
