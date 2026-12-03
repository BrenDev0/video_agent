from fastapi import Request, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from starlette.datastructures import State
from typing import Any, Annotated, cast

from src.core.cryptography import ports as crypto_ports



def require_state(state: State, name: str) -> Any:
    dependency = getattr(state, name, None)

    if dependency is None:
        raise ValueError(f"No dependency '${name}' initilized in app")

    return dependency


def get_db_session(request: Request) -> AsyncSession:
    return cast(AsyncSession, require_state(request.state, 'db'))

DbSession = Annotated[AsyncSession, Depends(get_db_session)]


def get_encryption_service(request: Request) -> crypto_ports.EncryptionService:
    return cast(crypto_ports.EncryptionService, require_state(request.app.state))

EncryptionService = Annotated[crypto_ports.EncryptionService, Depends(get_encryption_service)]

def get_hashing_service(request: Request) -> crypto_ports.HashingService:
    return cast(crypto_ports.HashingService, require_state(request.app.state))

HashingService = Annotated[crypto_ports.HashingService, Depends(get_hashing_service)]