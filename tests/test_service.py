import pytest

from app.service import (
    CodeGenerationError,
    LinkNotFound,
    ShortenerService,
    ValidationError,
)


# --- validation (BR-1) ---

def test_validate_url_accepts_http_and_https(service):
    assert service.validate_url("http://example.com") == "http://example.com"
    assert service.validate_url("https://example.com/x") == "https://example.com/x"


def test_validate_url_trims_whitespace(service):
    assert service.validate_url("  https://example.com  ") == "https://example.com"


@pytest.mark.parametrize(
    "bad",
    ["", "   ", "ftp://example.com", "javascript:alert(1)", "example.com", "https://"],
)
def test_validate_url_rejects_invalid(service, bad):
    with pytest.raises(ValidationError):
        service.validate_url(bad)


# --- code generation (BR-2) ---

def test_generate_code_format(service, settings):
    code = service.generate_code()
    assert len(code) == settings.code_length
    assert all(ch in settings.alphabet for ch in code)


def test_generate_code_retries_then_raises_when_space_exhausted(repository, settings):
    # Force collisions by using a 1-char alphabet that is already taken.
    settings.alphabet = "a"
    settings.code_length = 1
    settings.max_code_retries = 3
    repository.add("a", "https://example.com/taken")
    svc = ShortenerService(repository, settings)
    with pytest.raises(CodeGenerationError):
        svc.generate_code()


# --- create (Op-1) ---

def test_create_short_link_creates_record(service, repository):
    code = service.create_short_link("https://example.com/a")
    assert repository.find_by_code(code).long_url == "https://example.com/a"


def test_create_short_link_dedup_returns_same_code(service):
    first = service.create_short_link("https://example.com/a")
    second = service.create_short_link("https://example.com/a")
    assert first == second


def test_create_short_link_invalid_raises(service):
    with pytest.raises(ValidationError):
        service.create_short_link("not-a-url")


# --- resolve (Op-2) ---

def test_resolve_returns_url_and_increments_counter(service, repository):
    code = service.create_short_link("https://example.com/a")
    assert service.resolve(code) == "https://example.com/a"
    assert service.resolve(code) == "https://example.com/a"
    assert repository.find_by_code(code).visit_count == 2


def test_resolve_unknown_code_raises(service):
    with pytest.raises(LinkNotFound):
        service.resolve("missing")
