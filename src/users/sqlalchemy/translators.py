from dataclasses import asdict

from src.core.cryptography import ports as crypto_ports
from .models import UserRow
from ..domain import User, UserCreate


def row_to_domain(
    row: UserRow,
    encryption: crypto_ports.EncryptionService
) -> User:
    return User(
        id=row.id,
        email=encryption.decrypt(row.encrypted_email),
        email_hash=row.email_hash,
        password_hash=row.password_hash,
        updated_at=row.updated_at,
        created_at=row.created_at
    )


def domain_create_to_row(
    domain_create: UserCreate,
    encryption: crypto_ports.EncryptionService,
    hashing: crypto_ports.HashingService
) -> UserRow:
    return UserRow(
        encrypted_email=encryption.encrypt(domain_create.email),
        email_hash=hashing.digest(domain_create.email),
        password_hash=domain_create.password_hash
    )