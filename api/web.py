from fastapi import FastAPI
from api.users.router import router as users_router
from api.log_settings import logger


app = FastAPI()
app.include_router(users_router)


@app.get("/")
async def hello():
    logger.info("hello")
    logger.info("Used root endpoint")
    return {"Hello": "World"}