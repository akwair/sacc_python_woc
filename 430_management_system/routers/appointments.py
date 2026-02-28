from fastapi import APIRouter, HTTPException, Query,Path,Request
from core.limiter import limiter
from datetime import datetime
from models.appointment import Appointment
from schemas.appointment import (
    AddAppointmentDataDTO,
    BaseResponseGetAppointmentsVO,
    BaseResponseAppointment,
    UpdateAppointmentsDTO,
    AppointmentOut,
    Data as AppointmentListData,
)
from schemas.response import BaseResponseBoolean
router = APIRouter(prefix="/appointments", tags=["预约管理"])

@router.post("/", response_model=BaseResponseAppointment)
@limiter.limit("10/minute")
async def create_appointment(request: Request, data: AddAppointmentDataDTO):
    """
    添加预约
    - **customer_name**: 预约人姓名
    - **department**: 部门
    - **start_time**: 开始时间
    - **end_time**: 结束时间
    - **reason**: 预约事由
    """
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # 创建预约
    appointment = await Appointment.create(
        name=data.customer_name,
        department=data.department,
        start_time=data.start_time,
        end_time=data.end_time,
        reason=data.reason,
        status=0,                     
        status_text="待审批",
        create_time=now_str,
        change_time=now_str
    )
    
    # 返回响应
    return BaseResponseAppointment(
        code=200,
        message="预约创建成功",
        data=await AppointmentOut.from_tortoise_orm(appointment)
    )

@router.get("/", response_model=BaseResponseGetAppointmentsVO)
@limiter.limit("30/minute")
async def list_appointments(
    request: Request,
    page: int = Query(1, ge=1, description="页码"),
    page_size: int = Query(10, ge=1, le=100, description="每页条数")
):
    """
    查询预约列表（分页）
    - **page**: 页码，默认 1
    - **page_size**: 每页条数,默认10,最大100
    """
    # 计算总记录数
    total = await Appointment.all().count()
    
    # 分页查询
    appointments = await Appointment.all().offset((page - 1) * page_size).limit(page_size)
    
    # 转换为 Pydantic 模型列表
    appointment_list = [await AppointmentOut.from_tortoise_orm(a) for a in appointments]
    
    return BaseResponseGetAppointmentsVO(
        code=200,
        message="查询成功",
        success=True,
        data=AppointmentListData(
            appointments=appointment_list,
            total=total
        )
    )

@router.post("/update", response_model=BaseResponseBoolean)
@limiter.limit("10/minute")
async def update_appointment(request: Request, data: UpdateAppointmentsDTO):
    """
    修改预约信息
    - **id**: 预约ID
    - **reason**: 预约事由
    - **start_time**: 开始时间
    - **end_time**: 结束时间
    """
    # 查找预约
    appointment = await Appointment.get_or_none(id=data.id)
    if not appointment:
        raise HTTPException(status_code=404, detail="预约不存在")
    
    # 更新字段
    appointment.reason = data.reason
    appointment.start_time = data.start_time
    appointment.end_time = data.end_time
    appointment.change_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    await appointment.save()
    
    return BaseResponseBoolean(
        code=200,
        message="修改成功",
        data=True
    )

@router.delete("/{id}", response_model=BaseResponseBoolean)
@limiter.limit("10/minute")
async def delete_appointment(request: Request, id: str = Path(..., description="预约ID")):
    """
    取消预约
    - **appointment_id**: 预约ID
    """
    try:
        appointment_id = int(id)
    except ValueError:
        raise HTTPException(status_code=400, detail="ID格式错误,必须为整数")
    deleted = await Appointment.filter(id=appointment_id).delete()
    if not deleted:
        raise HTTPException(status_code=404, detail="预约不存在")
    
    return BaseResponseBoolean(
        code=200,
        message="取消成功",
        data=True
    )