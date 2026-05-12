from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from backend.app.core.database import Base
from backend.app.services.memory_service import MemoryService


def test_memory_service_stores_messages() -> None:
    engine = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False})
    TestingSessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
    Base.metadata.create_all(bind=engine)

    with TestingSessionLocal() as db:
        service = MemoryService(db)
        service.add_message("p1", "user", "hola")
        rows = service.get_recent("p1", limit=5)
        assert len(rows) == 1
        assert rows[0].text == "hola"
