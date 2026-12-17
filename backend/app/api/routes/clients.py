from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.api.deps import get_current_user, require_firm_membership
from app.db.session import get_db
from app.models import Client, ClientMembership, FirmMembership, User
from app.schemas.client import ClientCreate, ClientMemberCreate, ClientRead

router = APIRouter(prefix="/firms/{firm_id}/clients", tags=["client workspaces"])


@router.post("", response_model=ClientRead, status_code=status.HTTP_201_CREATED)
def create_client(firm_id: UUID, payload: ClientCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    firm_member = require_firm_membership(db, user.id, firm_id)
    if firm_member.role not in {"owner", "admin"}:
        raise HTTPException(status_code=403, detail="Only firm owners and admins can create client workspaces")
    client = Client(firm_id=firm_id, name=payload.name.strip(), created_by_user_id=user.id)
    db.add(client)
    db.flush()
    db.add(ClientMembership(firm_id=firm_id, client_id=client.id, user_id=user.id, role="accountant"))
    db.commit()
    db.refresh(client)
    return client


@router.get("", response_model=list[ClientRead])
def list_clients(firm_id: UUID, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    require_firm_membership(db, user.id, firm_id)
    query = (select(Client).join(ClientMembership, ClientMembership.client_id == Client.id)
             .where(Client.firm_id == firm_id, ClientMembership.firm_id == firm_id, ClientMembership.user_id == user.id)
             .order_by(Client.name))
    return list(db.scalars(query).all())


@router.post("/{client_id}/members", status_code=status.HTTP_201_CREATED)
def assign_client_member(firm_id: UUID, client_id: UUID, payload: ClientMemberCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    actor = require_firm_membership(db, user.id, firm_id)
    if actor.role not in {"owner", "admin"}:
        raise HTTPException(status_code=403, detail="Only firm owners and admins can assign client members")
    client = db.scalar(select(Client).where(Client.id == client_id, Client.firm_id == firm_id))
    if not client:
        raise HTTPException(status_code=404, detail="Client workspace not found")
    target_firm_membership = db.scalar(select(FirmMembership).where(FirmMembership.firm_id == firm_id, FirmMembership.user_id == payload.user_id))
    if not target_firm_membership:
        raise HTTPException(status_code=422, detail="User must first be a member of this firm")
    existing = db.scalar(select(ClientMembership).where(ClientMembership.client_id == client_id, ClientMembership.user_id == payload.user_id))
    if existing:
        raise HTTPException(status_code=409, detail="User is already assigned to this client")
    membership = ClientMembership(firm_id=firm_id, client_id=client_id, user_id=payload.user_id, role=payload.role)
    db.add(membership)
    db.commit()
    return {"client_id": str(client_id), "user_id": str(payload.user_id), "role": payload.role}


@router.get("/{client_id}/access")
def verify_client_access(firm_id: UUID, client_id: UUID, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    membership = db.scalar(select(ClientMembership).where(ClientMembership.firm_id == firm_id, ClientMembership.client_id == client_id, ClientMembership.user_id == user.id))
    if not membership:
        raise HTTPException(status_code=404, detail="Client workspace not found")
    return {"firm_id": str(firm_id), "client_id": str(client_id), "role": membership.role}
