"""API layer — FastAPI app, routes, and template wiring."""

from pathlib import Path

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from .config import get_settings
from .repository import LinkRepository
from .service import (
    CodeGenerationError,
    LinkNotFound,
    ShortenerService,
    ValidationError,
)

BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

# Paths that must never be treated as short codes.
RESERVED_CODES = {"", "shorten", "favicon.ico", "static"}


def create_app(settings=None) -> FastAPI:
    settings = settings or get_settings()
    repository = LinkRepository(settings.db_path)
    repository.init()
    service = ShortenerService(repository, settings)

    app = FastAPI(title="linkz URL shortener")

    @app.get("/", response_class=HTMLResponse)
    def index(request: Request):
        return templates.TemplateResponse(
            request, "index.html", {"error": None, "value": ""}
        )

    @app.post("/shorten", response_class=HTMLResponse)
    def shorten(request: Request, long_url: str = Form(...)):
        try:
            code = service.create_short_link(long_url)
        except ValidationError as exc:
            return templates.TemplateResponse(
                request,
                "index.html",
                {"error": str(exc), "value": long_url},
                status_code=400,
            )
        except CodeGenerationError:
            return templates.TemplateResponse(
                request,
                "index.html",
                {
                    "error": "Something went wrong. Please try again.",
                    "value": long_url,
                },
                status_code=500,
            )
        short_url = str(request.base_url).rstrip("/") + "/" + code
        return templates.TemplateResponse(
            request, "result.html", {"short_url": short_url, "code": code}
        )

    @app.get("/{code}")
    def redirect(request: Request, code: str):
        if code in RESERVED_CODES:
            return templates.TemplateResponse(
                request, "404.html", {}, status_code=404
            )
        try:
            long_url = service.resolve(code)
        except LinkNotFound:
            return templates.TemplateResponse(
                request, "404.html", {}, status_code=404
            )
        return RedirectResponse(url=long_url, status_code=302)

    return app


app = create_app()
