from fastapi import Header, HTTPException, status, Request
from app.config import API_TOKEN
from app.logger import logger

def verify_token(request: Request, x_api_token: str = Header(None)):
    if x_api_token != API_TOKEN:
        logger.warning(f"Unauthorized acess attempt from IP: {request.client.host}") # type:ignore
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="You're not authorized boss"
        )
    logger.info(f"Authorized request from IP: {request.client.host}") # type:ignore