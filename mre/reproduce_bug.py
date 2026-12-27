\"\"\"Minimal reproducible example for delete_task bug.

Reproduces: DELETE /tasks/{id} for non-existent id should return 404,
but returns 500 in the buggy version.

Run:
    python mre/reproduce_bug.py
\"\"\"

from fastapi.testclient import TestClient

from app.db.base import Base
from app.db.session import engine
from main import app


def main() -> None:
    Base.metadata.create_all(bind=engine)
    client = TestClient(app)

    response = client.delete("/tasks/does-not-exist")
    print("status:", response.status_code)
    print("body:", response.text)

    assert response.status_code == 404, (
        f"expected 404, got {response.status_code}: {response.text}"
    )
    print("OK: 404 returned as expected")


if __name__ == "__main__":
    main()
