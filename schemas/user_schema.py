from pydantic import BaseModel


class UserRegister(BaseModel):

    name: str

    email: str

    password: str

    role: str


class ChangePassword(BaseModel):

    old_password: str

    new_password: str


class ForgotPassword(BaseModel):

    email: str


class ResetPassword(BaseModel):

    email: str

    new_password: str