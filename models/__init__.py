"""模型定义模块"""
from .user_models import (
    User,
    UserRegisterCreate,
    UserData,
    RegisterResponse,
    LoginResponse,
    LoginVO,
)
from .appointment_models import (
    Appointment,
    STATUS_TEXT_MAP,
    AppointmentCreate,
    AppointmentUpdateBody,
    AppointmentData,
    AppointmentDataWithReason,
    AddAppointmentResponse,
    AppointmentsListData,
    GetAppointmentsResponse,
    UpdateAppointmentResponse,
    CancelAppointmentResponse,
)

__all__ = [
    "User",
    "UserRegisterCreate",
    "UserData",
    "RegisterResponse",
    "LoginResponse",
    "LoginVO",
    "Appointment",
    "STATUS_TEXT_MAP",
    "AppointmentCreate",
    "AppointmentUpdateBody",
    "AppointmentData",
    "AppointmentDataWithReason",
    "AddAppointmentResponse",
    "AppointmentsListData",
    "GetAppointmentsResponse",
    "UpdateAppointmentResponse",
    "CancelAppointmentResponse",
]
