from pydantic import BaseModel,Field, field_validator
from typing import List,Optional
from datetime import datetime

class AddAppointmentDataDTO(BaseModel):
    customer_name: str = Field(..., min_length=1, max_length=100)
    department: str = Field(..., min_length=1, max_length=100)
    end_time: str = Field(..., alias="endTime", description="结束时间,格式:YYYY-MM-DD HH:MM:SS")
    reason: str = Field(..., min_length=1, max_length=500)
    start_time: str = Field(..., alias="startTime", description="开始时间,格式:YYYY-MM-DD HH:MM:SS")

    @field_validator('start_time', 'end_time')
    def validate_datetime(cls, v):
        try:
            datetime.strptime(v, '%Y-%m-%d %H:%M:%S')
        except ValueError:
            raise ValueError('时间格式必须为 YYYY-MM-DD HH:MM:SS')
        return v

    class Config:
        populate_by_name = True

class AppointmentOut(BaseModel):
    id: int
    name: str
    department: str
    start_time: str
    end_time: str
    status: int
    status_text: str
    create_time: str
    change_time: str

    class Config:
        from_attributes = True

class BaseResponseAppointment(BaseModel):
    code: int
    message: str
    data: AppointmentOut

class Data(BaseModel):
    appointments: List[AppointmentOut]
    total: int

class BaseResponseGetAppointmentsVO(BaseModel):
    code: Optional[int] = None
    data: Data
    message: str
    success: bool

class UpdateAppointmentsDTO(BaseModel):
    id: int = Field(..., description="预约ID")
    reason: str = Field(..., min_length=1, max_length=500)
    start_time: str = Field(..., alias="startTime", description="开始时间")
    end_time: str = Field(..., alias="endTime", description="结束时间")

    @field_validator('start_time', 'end_time')
    def validate_datetime(cls, v):
        try:
            datetime.strptime(v, '%Y-%m-%d %H:%M:%S')
        except ValueError:
            raise ValueError('时间格式必须为 YYYY-MM-DD HH:MM:SS')
        return v