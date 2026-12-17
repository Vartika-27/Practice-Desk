from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload
from app.api.deps import get_current_user, require_firm_membership
from app.db.session import get_db
from app.models import Firm, FirmMembership, User
from app.schemas.firm import FirmCreate, FirmMembershipRead

router = APIRouter(prefix="/firms", tags=["firms"])


@router.post("", response_model=FirmMembershipRead, status_code=status.HTTP_201_CREATED)
def create_firm(payload: FirmCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    firm = Firm(name=payload.name.strip(), created_by_user_id=user.id)
    db.add(firm)
    db.flush()
    db.add(FirmMembership(firm_id=firm.id, user_id=user.id, role="owner"))
    db.commit()
    db.refresh(firm)
    return {"firm": firm, "role": "owner"}


@router.get("", response_model=list[FirmMembershipRead])
def list_firms(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    memberships = db.scalars(select(FirmMembership).options(joinedload(FirmMembership.firm)).where(FirmMembership.user_id == user.id)).all()
    return [{"firm": item.firm, "role": item.role} for item in memberships]


@router.get("/{firm_id}/membership")
def get_firm_membership(firm_id: UUID, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    membership = require_firm_membership(db, user.id, firm_id)
    return {"firm_id": str(firm_id), "user_id": str(user.id), "role": membership.role}

from sqlalchemy import func
from app.schemas.firm import FirmMemberCreate
from app.models import User


@router.post("/{firm_id}/members", status_code=status.HTTP_201_CREATED)
def add_firm_member(firm_id: UUID, payload: FirmMemberCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    actor = require_firm_membership(db, user.id, firm_id)
    if actor.role not in {"owner", "admin"}:
        raise HTTPException(status_code=403, detail="Only firm owners and admins can add firm members")
    target = db.scalar(select(User).where(func.lower(User.email) == str(payload.email).lower()))
    if not target:
        raise HTTPException(status_code=404, detail="User account not found; the user must register first")
    existing = db.scalar(select(FirmMembership).where(FirmMembership.firm_id == firm_id, FirmMembership.user_id == target.id))
    if existing:
        raise HTTPException(status_code=409, detail="User is already a member of this firm")
    membership = FirmMembership(firm_id=firm_id, user_id=target.id, role=payload.role)
    db.add(membership)
    db.commit()
    return {"firm_id": str(firm_id), "user_id": str(target.id), "email": target.email, "role": payload.role}


@router.get("/{firm_id}/members")
def list_firm_members(firm_id: UUID, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    require_firm_membership(db, user.id, firm_id)
    rows = db.execute(select(FirmMembership, User).join(User, User.id == FirmMembership.user_id).where(FirmMembership.firm_id == firm_id)).all()
    return [{"user_id": str(member.user_id), "email": account.email, "full_name": account.full_name, "role": member.role} for member, account in rows]
