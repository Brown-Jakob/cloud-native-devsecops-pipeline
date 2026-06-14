from datetime import UTC, datetime

from fastapi import FastAPI

app = FastAPI(
    title="Cloud-Native DevSecOps Pipeline",
    version="0.1.0",
    description="A small service used to demonstrate CI, IaC, security scanning, and deployment.",
)


@app.get("/")
def read_root() -> dict[str, str]:
    return {
        "service": "cloud-native-devsecops-pipeline",
        "status": "running",
    }


@app.get("/health")
def health_check() -> dict[str, str]:
    return {
        "status": "ok",
        "checked_at": datetime.now(UTC).isoformat(),
    }

