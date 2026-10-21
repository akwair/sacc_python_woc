"""FastAPI应用主文件 - 只包含路由定义"""
from typing import Annotated
from fastapi import Depends, FastAPI, HTTPException
from sqlmodel import Session, SQLModel
from fastapi.security import OAuth2PasswordRequestForm
from database import (
    engine,
    get_session,
    check_username_exists,
    create_user_in_db,
    get_user_by_username,
    verify_password,
    create_appointment,
    get_appointments,
    update_appointment as update_appointment_in_db,
    cancel_appointment as cancel_appointment_in_db,
)
from models import (
    UserRegisterCreate,
    RegisterResponse,
    LoginResponse,
    AppointmentCreate,
    AppointmentUpdateBody,
    AddAppointmentResponse,
    GetAppointmentsResponse,
    UpdateAppointmentResponse,
    CancelAppointmentResponse,
)
from utils import (
    get_current_user_username,
    create_token,
    user_to_data,
    appointment_to_data,
    appointment_to_data_with_reason,
)

# 启动时创建表（User、Appointment 等均在 models 中定义）
SQLModel.metadata.create_all(engine)

app = FastAPI()

# ---------- 用户路由 ----------

@app.post("/users/register", response_model=RegisterResponse)
def register_user(user_data: UserRegisterCreate, db: Session = Depends(get_session)):
    """用户注册"""
    if check_username_exists(db, user_data.username):
        raise HTTPException(status_code=400, detail="用户名已存在")
    user = create_user_in_db(db, user_data)
    return RegisterResponse(
        code=200,
        data=user_to_data(user), #从db里拿出来的数据要转换一下
        message="注册成功",
    )

@app.post("/users/login", response_model=LoginResponse)
async def login_user(
    credentials: Annotated[OAuth2PasswordRequestForm, Depends()],
    db: Session = Depends(get_session),
):
    """用户登录 - 支持 JSON Body 与 OAuth2 表单；返回含 access_token/token_type，Swagger 可自动带 token"""
    username = credentials.username
    password = credentials.password
    user = get_user_by_username(db, username)
    if not user or not verify_password(password, user.password):
        raise HTTPException(status_code=401, detail="用户名或密码错误")
    token = create_token(user.id, user.username)
    return LoginResponse(
        code=200,
        data={"token": token},
        message="登录成功",
        access_token=token,
        token_type="bearer",
    )

# ---------- 预约路由（均需 Authorization: Bearer <token>） ----------

@app.post("/appointments", response_model=AddAppointmentResponse)
def add_appointment(
    body: AppointmentCreate,
    db: Session = Depends(get_session),
    _username: str = Depends(get_current_user_username), #让我看看你的token健不健康
):
    """添加预约"""
    apt = create_appointment(db, body)
    return AddAppointmentResponse(
        code=200,
        message="添加成功",
        data=appointment_to_data(apt),
    )


@app.get("/appointments", response_model=GetAppointmentsResponse)
def list_appointments(
    db: Session = Depends(get_session),
    _username: str = Depends(get_current_user_username),
):
    """查询所有预约"""
    appointments, total = get_appointments(db)
    return GetAppointmentsResponse(
        success=True,
        code=200,
        message="查询成功",
        data={
            "appointments": [appointment_to_data(a) for a in appointments],
            "total": total,
        },
    )


@app.post("/appointments/update", response_model=UpdateAppointmentResponse)
def update_appointment(
    body: AppointmentUpdateBody,
    db: Session = Depends(get_session),
    _username: str = Depends(get_current_user_username),
):
    """修改预约"""
    apt = update_appointment_in_db(db, body)
    if not apt:
        raise HTTPException(status_code=404, detail="预约不存在")
    return UpdateAppointmentResponse(
        code=200,
        message="修改成功",
        data=appointment_to_data_with_reason(apt),
    )


@app.delete("/appointments/{id}", response_model=CancelAppointmentResponse)
def cancel_appointment(
    id: int,
    db: Session = Depends(get_session),
    _username: str = Depends(get_current_user_username),
):
    """取消预约"""
    ok = cancel_appointment_in_db(db, id)
    if not ok:
        raise HTTPException(status_code=404, detail="预约不存在或已取消")
    return CancelAppointmentResponse(
        code=200,
        data=True,
        message="取消成功",
    )
