from pydantic import BaseModel

class BaseResponseBoolean(BaseModel):
    code: int
    message: str
    data: bool