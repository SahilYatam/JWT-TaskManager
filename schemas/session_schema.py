from pydantic import BaseModel
from uuid import UUID
from datetime import datetime

class SessionCreateInternal(BaseModel):
    user_id: UUID
    refresh_token_hash: str
    expires_at: datetime

class SessionResponse(BaseModel):
    id: UUID
    user_id: UUID
    expires_at: datetime
    is_revoked: bool

    class Config:
        from_attributes = True


class RefreshTokenRequest(BaseModel):
    refresh_token: str = Field(..., min_length=32)