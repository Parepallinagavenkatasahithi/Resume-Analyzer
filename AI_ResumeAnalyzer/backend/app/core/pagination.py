from dataclasses import dataclass
from typing import Dict, Generic, List, Sequence, TypeVar

from fastapi import Query, Response

T = TypeVar("T")

MAX_PAGE_LIMIT = 200
DEFAULT_PAGE_LIMIT = 50


@dataclass(frozen=True)
class PaginationParams:
    """Bounded pagination parameters for list endpoints."""

    limit: int
    offset: int


def get_pagination_params(
    limit: int = Query(default=DEFAULT_PAGE_LIMIT, ge=1, le=MAX_PAGE_LIMIT),
    offset: int = Query(default=0, ge=0),
) -> PaginationParams:
    """FastAPI dependency returning validated pagination bounds."""
    return PaginationParams(limit=limit, offset=offset)


def paginate_sequence(
    items: Sequence[T],
    params: PaginationParams,
    response: Response | None = None,
) -> Dict[str, object]:
    """Slice an in-memory sequence and optionally attach X-Total-Count header."""
    total = len(items)
    if response is not None:
        response.headers["X-Total-Count"] = str(total)

    page_items: List[T] = list(items[params.offset : params.offset + params.limit])
    return {
        "items": page_items,
        "total": total,
        "limit": params.limit,
        "offset": params.offset,
        "has_more": (params.offset + len(page_items)) < total,
    }
