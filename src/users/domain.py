############################

# The contents of this file should remain in sync with the contents 
# found in https://github.com/SoulLens/the_way_backend/blob/main/src/users/domain.py

###########################


from dataclasses import dataclass
from datetime import datetime
from uuid import UUID


@dataclass
class User:
    id: UUID
    email: str
    email_hash: str
    password_hash: str
    updated_at: datetime
    created_at: datetime


@dataclass(frozen=True)
class UserCreate:
    email: str
    password_hash: str
