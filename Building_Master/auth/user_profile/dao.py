from sqlalchemy import select
from sqlalchemy.orm import Session

from Building_Master.database.schema.user_profile_schema import UserProfileSchema
from utils.baseDao import BaseDAO


class UserProfileDAO(BaseDAO[UserProfileSchema]):
    def __init__(self, database: Session):
        super().__init__(
            database=database,
            model=UserProfileSchema
        )

    def check_user_profile(self, profile_id: int, employee_user_id: int) -> UserProfileSchema:
        stmt = (select(UserProfileSchema).where(UserProfileSchema.profile_id == profile_id)
                .where(UserProfileSchema.employee_user_id == employee_user_id)
                .where(UserProfileSchema.is_active == 1))
        return self.database.scalar(stmt)
