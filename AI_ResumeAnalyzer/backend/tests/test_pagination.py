from fastapi import Depends, FastAPI, Response
from fastapi.testclient import TestClient

from app.core.pagination import PaginationParams, get_pagination_params, paginate_sequence


def test_paginate_sequence_slices_and_sets_total_header():
    app = FastAPI()

    @app.get("/items")
    def list_items(response: Response, page: PaginationParams = Depends(get_pagination_params)):
        return paginate_sequence(list(range(10)), page, response=response)

    client = TestClient(app)
    res = client.get("/items?limit=4&offset=4")
    assert res.status_code == 200
    assert res.headers["X-Total-Count"] == "10"
    assert res.json() == {
        "items": [4, 5, 6, 7],
        "total": 10,
        "limit": 4,
        "offset": 4,
        "has_more": True,
    }

    last = client.get("/items?limit=4&offset=8")
    assert last.status_code == 200
    assert last.json()["items"] == [8, 9]
    assert last.json()["has_more"] is False


def test_pagination_dependency_rejects_out_of_bounds():
    app = FastAPI()

    @app.get("/items")
    def list_items(page: PaginationParams = Depends(get_pagination_params)):
        return {"limit": page.limit, "offset": page.offset}

    client = TestClient(app)
    assert client.get("/items?limit=0").status_code == 422
    assert client.get("/items?limit=500").status_code == 422
    assert client.get("/items?offset=-1").status_code == 422
