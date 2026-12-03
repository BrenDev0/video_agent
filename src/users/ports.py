from collections.abc import Callable, Awaitable
from uuid import UUID

from .domain import User, UserCreate


CreateUserFn = Callable[[UserCreate], Awaitable[User]]
GetUserByIdFn = Callable[[UUID], Awaitable[User | None]]
GetUserByEmailFn = Callable[[str], Awaitable[User | None]]
DeleteUserByIdFn = Callable[[UUID], Awaitable[User | None]]

