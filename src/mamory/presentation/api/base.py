from pydantic import BaseModel, ConfigDict


class BaseRequest(BaseModel):
    model_config = ConfigDict(frozen=True, extra="ignore")


class BaseResponse(BaseModel):
    model_config = ConfigDict(frozen=True)
