from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel

from app.core.exceptions import register_exception_handlers


class ItemPayload(BaseModel):
    count: int


def test_exception_handlers_return_unified_envelope():
    app = FastAPI()
    register_exception_handlers(app)

    @app.get("/fail")
    def fail():
        raise HTTPException(status_code=404, detail="Resume not found")

    @app.post("/items")
    def create_item(item: ItemPayload):
        return item

    client = TestClient(app)

    res_404 = client.get("/fail")
    assert res_404.status_code == 404
    assert res_404.json()["error"]["code"] == "HTTP_404"
    assert res_404.json()["error"]["message"] == "Resume not found"

    res_422 = client.post("/items", json={"count": "bad"})
    assert res_422.status_code == 422
    assert res_422.json()["error"]["code"] == "VALIDATION_ERROR"
    assert len(res_422.json()["error"]["details"]) >= 1
