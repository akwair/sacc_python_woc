"""预约相关模型定义"""
from datetime import datetime
from pydantic import BaseModel
from sqlmodel import Field, SQLModel

# ============== 数据库表（SQLModel） ==============

# 预约状态：0 待开始 1 进行中 2 已完成 3 已取消
STATUS_TEXT_MAP: dict[int, str] = {
    0: "待开始",
    1: "进行中",
    2: "已完成",
    3: "已取消",
}

class Appointment(SQLModel, table=True):
    """预约表"""
    __tablename__ = "appointment"

    id: int | None = Field(default=None, primary_key=True)
    name: str  # 对应请求的 customer_name
    department: str
    start_time: str = Field(alias="startTime")
    end_time: str = Field(alias="endTime")
    reason: str | None = None
    status: int = 0
    status_text: str = Field(default="待开始", alias="statusText")
    create_time: datetime = Field(default_factory=datetime.now)
    change_time: datetime = Field(default_factory=datetime.now, alias="changeTime")

    model_config = {"populate_by_name": True}

# ============== 预约相关 Pydantic ==============
#添加预约的输入参数
class AppointmentCreate(BaseModel):
    """添加预约请求体"""
    customer_name: str
    department: str
    startTime: str
    endTime: str
    reason: str

#修改预约的输入参数
class AppointmentUpdateBody(BaseModel):
    """修改预约请求体"""
    id: int #预约的id和用户的id不一样
    startTime: str
    endTime: str
    reason: str

#添加预约的输出参数中的一个模块
class AppointmentData(BaseModel):
    """接口返回的预约对象"""
    id: int
    name: str
    department: str
    startTime: str
    endTime: str
    status: int
    statusText: str
    createTime: str
    changeTime: str

#比较通用的一个模块+特有的reason,修改预约的时候需要reason
class AppointmentDataWithReason(AppointmentData):
    """修改预约返回带 reason"""
    reason: str | None = None

#添加预约的输出参数
class AddAppointmentResponse(BaseModel):
    code: int = 200
    message: str = "添加成功"
    data: AppointmentData

#查询预约的输出参数中的一个data模块
class AppointmentsListData(BaseModel):
    appointments: list[AppointmentData]
    total: int

#查询预约的输出参数
class GetAppointmentsResponse(BaseModel):
    success: bool = True
    code: int = 200
    message: str = "查询成功"
    data: AppointmentsListData

#修改预约的输出参数
class UpdateAppointmentResponse(BaseModel):
    code: int = 200
    message: str = "修改成功"
    data: AppointmentDataWithReason

#取消预约的输出参数
class CancelAppointmentResponse(BaseModel):
    code: int = 200
    data: bool = True
    message: str = "取消成功"
