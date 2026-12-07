"""Routes exposed by API version 1."""

from fastapi import APIRouter

router = APIRouter()


@router.get("")
async def version_info() -> dict[str, str]:
    """Report the mounted API version without exposing business functionality."""
    return {"api_version": "v1"}
