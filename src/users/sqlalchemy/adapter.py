from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID

from src.core.cryptography import ports as crypyo_ports
from .models import UserRow
from .translators import row_to_domain, domain_create_to_row
from ..domain import UserCreate, User



async def create(
    db: AsyncSession, 
    encryption: crypyo_ports.EncryptionService,
    hashing: crypyo_ports.HashingService,
    domain_create: UserCreate
) -> User:
    row = domain_create_to_row(
        domain_create,
        encryption=encryption,
        hashing=hashing
    )
    db.add(row)
    await db.flush()
    await db.refresh(row)

    return row_to_domain(row, encryption)


async def get_by_id(
    db: AsyncSession, 
    encryption: crypyo_ports.EncryptionService,
    user_id: UUID
) -> User | None:
    stmt = select(UserRow).where(UserRow.id == user_id)

    result = await db.execute(stmt)
    row = result.scalar_one_or_none()

    return row_to_domain(row, encryption) if row else None


async def get_by_email(
    db: AsyncSession, 
    encryption: crypyo_ports.EncryptionService,
    hashing: crypyo_ports.HashingService,
    email: str,
) -> User | None:
    email_hash = hashing.digest(email)
    stmt = select(UserRow).where(UserRow.email_hash == email_hash)

    result = await db.execute(stmt)
    row = result.scalar_one_or_none()

    return row_to_domain(row, encryption) if row else None


async def delete_by_id(
    db: AsyncSession, 
    encryption: crypyo_ports.EncryptionService,
    user_id: UUID
) -> User | None:
    stmt = delete(UserRow).where(UserRow.id == user_id).returning(UserRow)

    result = await db.execute(stmt)

    row = result.scalar_one_or_none()

    return row_to_domain(row, encryption) if row else None