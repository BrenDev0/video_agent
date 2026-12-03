from dataclasses import asdict

from .models import UserRow
from ..domain import User, UserCreate


def row_to_domain(row: UserRow) -> User:
    return User(
        id=row.id,
        organization_id=row.organization_id,
        encrypted_email=row.encrypted_email,
        email_hash=row.email_hash,
        password_hash=row.password_hash,
        role=row.role,
        updated_at=row.updated_at,
        created_at=row.created_at
    )


def domain_create_to_row(domain_create: UserCreate) -> UserRow:
    return UserRow(**asdict(domain_create))