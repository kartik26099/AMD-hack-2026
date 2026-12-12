"""Production ASGI entry point for the learning tools."""
import importlib.util
import os
from pathlib import Path
import sys

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.wsgi import WSGIMiddleware
from flask import abort, request
from itsdangerous import BadSignature, URLSafeTimedSerializer

ROOT = Path(__file__).resolve().parent
origins = [url.strip().rstrip("/") for url in os.environ["FRONTEND_ORIGINS"].split(",") if url.strip()]
documents = URLSafeTimedSerializer(os.environ["DOCUMENT_SIGNING_KEY"], salt="faculty")
app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_methods=["GET", "POST"],
                   allow_headers=["Content-Type"])


def load_service(name, filename):
    # Several independent Flask projects use app.py and sibling imports.
    path = ROOT / filename
    spec = importlib.util.spec_from_file_location(f"service_{name}", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    sys.path.insert(0, str(path.parent))
    try:
        spec.loader.exec_module(module)
    finally:
        sys.path.pop(0)
    return module.app


def mount_flask(name, filename, routes):
    service = load_service(name, filename)

    @service.before_request
    def check_route():
        if request.path not in routes:
            abort(404)
        if name == "faculty" and request.path != "/upload-document":
            body = request.get_json()
            try:
                body["doc_id"] = documents.loads(str(body.get("doc_id", "")), max_age=86400)
            except BadSignature:
                abort(403, "Upload the document again.")

    @service.after_request
    def sign_document(response):
        if name == "faculty" and request.path == "/upload-document" and response.status_code == 200:
            data = response.get_json()
            data["document_id"] = documents.dumps(data["document_id"])
            response.set_data(service.json.dumps(data))
        return response

    app.mount("/" + name, WSGIMiddleware(service))


mount_flask("advisor", "ai advisor/app.py", {"/api/advisor", "/api/upload", "/api/generate-quiz", "/api/health"})
mount_flask("course", "ai course/course.py", {"/generatecourse", "/generatemultiplecourses", "/test"})
mount_flask("generator", "Ai DIy/app.py", {"/api/generate-roadmap", "/health"})
mount_flask("library", "ai library/app.py", {"/search", "/health"})
mount_flask("research", "ai research helper/app.py", {"/api/suggest-tools", "/api/generate-roadmap", "/health"})
mount_flask("faculty", "faculty/main.py", {"/upload-document", "/chat", "/generate-quiz", "/evaluate-quiz"})
app.mount("/evaluator", load_service("evaluator", "diy_project_evaluator/app/main.py"))


@app.get("/health")
def health():
    return {"status": "healthy"}
