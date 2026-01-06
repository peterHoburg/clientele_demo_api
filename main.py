from fastapi import (
    APIRouter,
    BackgroundTasks,
    Body,
    Depends,
    status,
    Query,
    FastAPI,
)

import pydantic

app = FastAPI()


router = APIRouter()


class Payload(pydantic.BaseModel):
    id_: int
    p_name: str


def dep():
    pass


async def dep_b(
    payload: Payload | None = Body(default=None),
    non_alias_name: str | None = Query(default=None, alias="aliasName"),
) -> dict:
    pass


@router.post(
    "/{id_}/assign",
    status_code=status.HTTP_200_OK,
    response_model=dict,
)
async def assign_post(
    payload: Payload,
    background_tasks: BackgroundTasks = BackgroundTasks(),
    c_dep: dict = Depends(dep),
    d_dep: dict = Depends(dep_b),
):
    pass


app.include_router(router)
