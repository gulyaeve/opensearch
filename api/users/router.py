from typing import Sequence
from fastapi import APIRouter
from api.log_settings import logger

from api.users.schemas import UserRegScheme
from opensearch_client_async import client


index_name = "users"

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.post("/register", status_code=201)
async def register_user(user: UserRegScheme):
    logger.info(f"New user {user}")
    logger.info(user.model_dump_json())
    response = await client.create(index=index_name, body=user.model_dump_json(), id=user.login)
    return response


@router.get("")
async def get_all_users() -> Sequence[UserRegScheme]:
    response = await client.search(index=index_name)
    result = []
    for user in response["hits"]["hits"]:
        result.append(user["_source"])
    return result