import pytest

from app.config import Settings
from app.repository import LinkRepository
from app.service import ShortenerService


@pytest.fixture
def settings(tmp_path):
    return Settings(db_path=str(tmp_path / "test_links.db"))


@pytest.fixture
def repository(settings):
    repo = LinkRepository(settings.db_path)
    repo.init()
    return repo


@pytest.fixture
def service(repository, settings):
    return ShortenerService(repository, settings)


@pytest.fixture
def client(settings):
    from fastapi.testclient import TestClient

    from app.main import create_app

    app = create_app(settings)
    return TestClient(app, follow_redirects=False)
