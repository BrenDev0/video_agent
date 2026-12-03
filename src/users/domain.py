############################

# The contents of this file should remain in sync with the contents 
# found in https://github.com/SoulLens/the_way_backend/blob/main/src/users/domain.py

###########################


from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum
from uuid import UUID

class Role(StrEnum):
    OWNER = "owner"
    ADMIN = "admin"
    MEMBER = "member"



@dataclass
class User:
    id: UUID
    encrypted_email: str
    email_hash: str
    password_hash: str
    role: Role
    updated_at: datetime
    created_at: datetime


@dataclass(frozen=True)
class UserCreate:
    encrypted_email: str
    email_hash: str
    password_hash: str
    role: Role
