from jose import JWTError, jwt
from datetime import datetime, timedelta
from schema.users import TokenData
import os
from dotenv import load_dotenv
from fastapi import HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

oauth2_scheme = HTTPBearer()

load_dotenv()
# oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/users/login")

ACCESS_TOKEN_EXPIRE_MINUTES = os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES")
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")

def create_jwt(data:dict):
    to_encode = data.copy()

    expire = datetime.utcnow() + timedelta(minutes = int(ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})

    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def verify_token(token : str,crendtials_exception):
    try:
        payload = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        id : int = payload.get("user_id")
        if id is None:
            raise crendtials_exception
        
        token_data = TokenData(id=str(id),role=payload.get("role"))
        print(token_data)
    except JWTError:
        raise crendtials_exception
    
    return token_data
    
# def get_current_user(token: HTTPAuthorizationCredentials = Depends(oauth2_scheme)):
#     credentials_exception = HTTPException(
#         status_code=status.HTTP_401_UNAUTHORIZED,
#         detail="Could not validate credentials",
#         headers={"WWW-Authenticate": "Bearer"},
#     )

#     return verify_token(token.credentials, credentials_exception)

def get_current_user(
    token: HTTPAuthorizationCredentials = Depends(oauth2_scheme)
):
    # print("AUTHENTICATION DEPENDENCY CALLED")
    # print("TOKEN:", token.credentials)

    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    return verify_token(token.credentials, credentials_exception)


