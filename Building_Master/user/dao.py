from sqlalchemy import select
from sqlalchemy.orm import Session

from Building_Master.database.schema.user_schema import UserSchema
from utils.baseDao import BaseDAO, T


class UserDAO(BaseDAO[UserSchema]):
    def __init__(self, database: Session):
        super().__init__(
            database=database,
            model=UserSchema
        )

    def find_by_username(self, username: str) -> UserSchema:
        stmt = select(UserSchema).where(UserSchema.username == username)
        return self.database.scalar(stmt)

    def find_by_id(self, user_id: int) -> UserSchema:
        stmt = (select(UserSchema)
                .filter(UserSchema.is_active == 1)
                .where(UserSchema.id == user_id))
        return self.database.scalar(stmt)
