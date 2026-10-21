"""预约数据库操作（增删改查）"""
from datetime import datetime
from sqlmodel import Session, select

from models.appointment_models import (
    Appointment,
    AppointmentCreate,
    AppointmentUpdateBody,
    STATUS_TEXT_MAP,
)


def create_appointment(db: Session, body: AppointmentCreate) -> Appointment:
    """添加预约"""
    apt = Appointment(
        name=body.customer_name,
        department=body.department,
        start_time=body.startTime,
        end_time=body.endTime,
        reason=body.reason,
        status=0,
        status_text=STATUS_TEXT_MAP.get(0, "待开始"),
    )
    db.add(apt)
    db.commit()
    db.refresh(apt)
    return apt


def get_appointments(db: Session) -> tuple[list[Appointment], int]:
    """查询所有预约，返回 (列表, 总数)"""
    stmt = select(Appointment)
    rows = list(db.exec(stmt).all())
    return rows, len(rows)


def get_appointment_by_id(db: Session, appointment_id: int) -> Appointment | None:
    """根据 id 查询预约"""
    stmt = select(Appointment).where(Appointment.id == appointment_id)
    return db.exec(stmt).first()


def update_appointment(db: Session, body: AppointmentUpdateBody) -> Appointment | None:
    """修改预约：更新 startTime、endTime、reason 及 change_time"""
    apt = get_appointment_by_id(db, body.id)
    if not apt:
        return None
    apt.start_time = body.startTime
    apt.end_time = body.endTime
    apt.reason = body.reason
    apt.change_time = datetime.now()
    db.add(apt)
    db.commit()
    db.refresh(apt)
    return apt


def cancel_appointment(db: Session, appointment_id: int) -> bool:
    """取消预约：删除记录，成功返回 True"""
    apt = get_appointment_by_id(db, appointment_id)
    if not apt:
        return False
    db.delete(apt)
    db.commit()
    return True
