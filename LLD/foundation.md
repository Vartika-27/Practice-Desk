# Practice Desk V2 — Low-Level Design: Foundation

## Identity and tenancy tables

- `users`: unique normalized email, Argon2 password hash, active flag.
- `firms`: accounting practices and creator.
- `firm_memberships`: one membership per firm/user; role is owner, admin or accountant.
- `clients`: client workspace owned by exactly one firm.
- `client_memberships`: client-scoped role (accountant or client_user), firm scope and user.

## Ownership constraints

`client_memberships(firm_id, user_id)` references the matching firm membership. `client_memberships(firm_id, client_id)` references the matching client. These composite foreign keys prevent a membership row from joining a user from one firm to a client in another firm. Routes still perform explicit authorization checks.

## Role rules in Batch 1

- Owner/admin: create client workspaces and add firm members.
- Accountant: access only assigned client workspaces; cannot create workspaces or assign members.
- Client user: receives only explicitly assigned client workspace membership. Later resource routes must enforce the client_user-specific upload/chat-only policy.

## Initial API

- `POST /api/v1/auth/register`
- `POST /api/v1/auth/login`
- `GET /api/v1/auth/me`
- `POST /api/v1/firms`
- `GET /api/v1/firms`
- `POST /api/v1/firms/{firm_id}/members`
- `GET /api/v1/firms/{firm_id}/members`
- `POST /api/v1/firms/{firm_id}/clients`
- `GET /api/v1/firms/{firm_id}/clients`
- `POST /api/v1/firms/{firm_id}/clients/{client_id}/members`
- `GET /api/v1/firms/{firm_id}/clients/{client_id}/access`

All protected routes derive the actor from the verified bearer token. Request-supplied IDs are checked against the actor's memberships.
