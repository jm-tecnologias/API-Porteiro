from sqlalchemy import select
from sqlalchemy.orm import Session

from Building_Master.database.schema.employee_user_schema import UserSchema
from Building_Master.utils.baseDao import BaseDAO


class UserDAO(BaseDAO[UserSchema]):
    def __init__(self, database: Session):
        super().__init__(
            database=database,
            model=UserSchema
        )

    def find_by_username(self, username: str) -> UserSchema:
        stmt = select(UserSchema).where(UserSchema.username == username)
        return self.database.scalar(stmt)
