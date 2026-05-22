"""
认证相关 Pydantic 模型
"""
from pydantic import BaseModel, Field, model_validator


class RegisterRequest(BaseModel):
    phone: str = Field(..., max_length=20, pattern=r'^1[3-9]\d{9}$')
    password: str = Field(..., min_length=6, max_length=20)
    password_confirm: str = Field(..., alias="passwordConfirm")
    role: str = Field(default="student")

    @model_validator(mode='after')
    def passwords_match(self):
        if self.password != self.password_confirm:
            raise ValueError('两次密码输入不一致')
        return self


class LoginRequest(BaseModel):
    phone: str = Field(..., max_length=20, pattern=r'^1[3-9]\d{9}$')
    password: str = Field(...)


class AuthResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user_id: str
    role: str


class UserInfo(BaseModel):
    id: str
    phone: str | None
    role: str
    nickname: str
    avatar_url: str

    class Config:
        from_attributes = True


class OAuthProvider(BaseModel):
    name: str
    display_name: str
    icon: str


class OAuthProvidersResponse(BaseModel):
    providers: list[OAuthProvider]


class OAuthAuthorizeResponse(BaseModel):
    authorization_url: str


class OAuthCallbackResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user_id: str
    role: str
