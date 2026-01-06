from __future__ import annotations

import typing

from clientele import api as clientele_api
from clients import config, schemas

client = clientele_api.APIClient(config=config.Config())


@client.post("/{id_}/assign", response_map={200: schemas.ResponseAssignPostIdAssignPost, 422: schemas.HTTPValidationError})

async def assign_post(data: schemas.Payload, result: schemas.HTTPValidationError | schemas.ResponseAssignPostIdAssignPost,, alias_name: typing.Optional[str | None] = None) -> schemas.HTTPValidationError | schemas.ResponseAssignPostIdAssignPost:
    """Assign Post
    """
    return result