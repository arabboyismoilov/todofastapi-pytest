from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi import Depends, HTTPException
from typing import Annotated
from jose import jwt, JWTError
from app.schemas.auth_schemas import LoggedUser
from app.core.config import settings

def get_current_user(token_payload: Annotated[HTTPAuthorizationCredentials, Depends(HTTPBearer())]):
    jwt_token = token_payload.credentials
    try:
        paylaod = jwt.decode(jwt_token, settings.JWT_SECRET_KEY, settings.JWT_ALGO)
        return LoggedUser.model_validate(paylaod)
    except JWTError:
        raise HTTPException(status_code=401, detail="Token is not valid")
    

CurrentUserDep = Annotated[LoggedUser, Depends(get_current_user)]