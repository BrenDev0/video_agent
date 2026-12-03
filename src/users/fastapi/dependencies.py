from functools import partial

from src.api.fastapi import dependencies as api_dependencies
from ..domain import UserCreate
from ..sqlalchemy import adapter
from ..ports import GetUserByIdFn, GetUserByEmailFn, CreateUserFn, DeleteUserByIdFn



def provide_create_user_fn(
    db: api_dependencies.DbSession,
    encrytpion: api_dependencies.EncryptionService,
    hashing: api_dependencies.HashingService
) -> CreateUserFn:
    return partial(adapter.create, db, encrytpion, hashing)

