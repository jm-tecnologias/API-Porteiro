# import os
# from dotenv import load_dotenv
# from fastapi import HTTPException, status
# from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
# from jose import JWTError, jwt
#
# from fastapi import Depends
# security = HTTPBearer(auto_error=True)
# load_dotenv()
#
# JWT_SECRET_KEY = str(os.getenv("JWT_SECRET_KEY"))
# JWT_ALGORITHM = str(os.getenv("JWT_ALGORITHM"))
#
#
# def get_current_user(
#     credentials: HTTPAuthorizationCredentials = Depends(security),
# ) -> dict:
#     token = credentials.credentials
#
#     try:
#         payload = jwt.decode(
#             token,
#             JWT_SECRET_KEY,
#             algorithms=[JWT_ALGORITHM],
#         )
#
#         user_id = payload.get("sub")
#
#         if user_id is None:
#             raise HTTPException(
#                 status_code=status.HTTP_401_UNAUTHORIZED,
#                 detail="Token sem identificação do utilizador.",
#                 headers={"WWW-Authenticate": "Bearer"},
#             )
#
#         return {
#             "user_id": int(user_id),
#             "claims": payload,
#         }
#
#     except HTTPException:
#         raise
#
#     except (JWTError, ValueError, TypeError):
#         raise HTTPException(
#             status_code=status.HTTP_401_UNAUTHORIZED,
#             detail="Token inválido ou expirado.",
#             headers={"WWW-Authenticate": "Bearer"},
#         )
