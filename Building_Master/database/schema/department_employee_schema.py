from Building_Master.database.base import Base
from datetime import datetime, date
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean, Date


class DepartmentEmployeeSchema(Base):
    __tablename__ = 'department_employee'
    __table_args__ = {
        "schema": "master_building",
    }
    department_id = Column("department_id", Integer, ForeignKey("master_building.department.id"), nullable=False, primary_key=True)
    employee_id = Column("employee_id", Integer, ForeignKey("master_building.employee.id"), nullable=False, primary_key=True)
    position = Column("position", String(50), nullable=False)
    initial_date = Column("initial_date", Date, nullable=False)
    final_date = Column("final_date", Date, nullable=True)
    description = Column("description", String(1000), nullable=True)
    is_active = Column("is_active", Boolean, nullable=False, default=True)
    created_at = Column("created_at", DateTime, nullable=False, default=datetime.now, primary_key=True)
    updated_at = Column("updated_at", DateTime, nullable=False, default=datetime.now, onupdate=datetime.now)

    def __init__(self, department_id: int, employee_id: int, position: str, initial_date: date, final_date: date,
                 description: str | None):
        self.department_id = department_id
        self.employee_id = employee_id
        self.position = position
        self.initial_date = initial_date
        self.final_date = final_date
        self.description = description
