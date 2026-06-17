def test_add_and_find_by_code(repository):
    link = repository.add("abc123", "https://example.com/a")
    assert link.code == "abc123"
    assert link.visit_count == 0

    found = repository.find_by_code("abc123")
    assert found is not None
    assert found.long_url == "https://example.com/a"


def test_find_by_code_missing_returns_none(repository):
    assert repository.find_by_code("nope12") is None


def test_find_by_long_url_exact_match(repository):
    repository.add("abc123", "https://example.com/a")
    assert repository.find_by_long_url("https://example.com/a").code == "abc123"
    # case difference is NOT a match (exact-match dedup, BR-3)
    assert repository.find_by_long_url("https://EXAMPLE.com/a") is None


def test_code_exists(repository):
    assert repository.code_exists("abc123") is False
    repository.add("abc123", "https://example.com/a")
    assert repository.code_exists("abc123") is True


def test_increment_visits(repository):
    repository.add("abc123", "https://example.com/a")
    repository.increment_visits("abc123")
    repository.increment_visits("abc123")
    assert repository.find_by_code("abc123").visit_count == 2


def test_persistence_across_connections(repository, settings):
    repository.add("abc123", "https://example.com/a")
    # A brand-new repository on the same db file sees the data (BR-6).
    from app.repository import LinkRepository

    other = LinkRepository(settings.db_path)
    assert other.find_by_code("abc123") is not None
