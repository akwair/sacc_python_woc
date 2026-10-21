"""数据转换工具函数"""
from models.user_models import User, UserData
from models.appointment_models import Appointment, AppointmentData, AppointmentDataWithReason

#用户注册的时候只输入3个字段，但是输出的时候会返回很多，这些东西从数据库里来
def user_to_data(user: User) -> UserData:
    """将User模型转换为UserData"""
    return UserData(
        id=user.id,
        username=user.username,
        email=user.email,
        password=user.password,
        userType=user.user_type,
        createTime=user.create_time.strftime("%Y-%m-%d %H:%M:%S"),
        updateTime=user.update_time.strftime("%Y-%m-%d %H:%M:%S"),
        idDelete=user.id_delete,
    )


def appointment_to_data(apt: Appointment) -> AppointmentData:
    """将Appointment模型转换为AppointmentData"""
    return AppointmentData(
        id=apt.id,
        name=apt.name,
        department=apt.department,
        startTime=apt.start_time,
        endTime=apt.end_time,
        status=apt.status,
        statusText=apt.status_text,
        createTime=apt.create_time.strftime("%Y-%m-%d %H:%M:%S"),
        changeTime=apt.change_time.strftime("%Y-%m-%d %H:%M:%S"),
    )


def appointment_to_data_with_reason(apt: Appointment) -> AppointmentDataWithReason:
    """将Appointment模型转换为AppointmentDataWithReason(包含reason字段)"""
    return AppointmentDataWithReason(
        id=apt.id,
        name=apt.name,
        department=apt.department,
        startTime=apt.start_time,
        endTime=apt.end_time,
        reason=apt.reason,
        status=apt.status,
        statusText=apt.status_text,
        createTime=apt.create_time.strftime("%Y-%m-%d %H:%M:%S"),
        changeTime=apt.change_time.strftime("%Y-%m-%d %H:%M:%S"),
    )
