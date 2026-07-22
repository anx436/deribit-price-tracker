import os
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient

from app.core.database import Base, get_db
from app.main import app

os.environ["TESTING"] = "true"

# Point to the Postgres test database we created
TEST_DATABASE_URL = "postgresql+psycopg://user:pass@db:5432/deribit_test"

@pytest.fixture(scope="function")
def test_db():
    """Connect to Postgres test database"""
    engine = create_engine(TEST_DATABASE_URL, echo=False)
    
    # Create all tables for the test
    Base.metadata.create_all(bind=engine)
    
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    db = TestingSessionLocal()
    
    yield db
    
    db.close()
    
    # Drop all tables after the test
    Base.metadata.drop_all(bind=engine)
    engine.dispose()

@pytest.fixture
def client(test_db):
    """TestClient with DB override"""
    def override_get_db():
        yield test_db
    
    app.dependency_overrides[get_db] = override_get_db
    
    with TestClient(app) as c:
        yield c
    
    app.dependency_overrides.clear()
