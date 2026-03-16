from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]
KNOWLEDGE_DIR = BASE_DIR / "knowledge"
SAMPLES_DIR = BASE_DIR / "samples"


def read_markdown(name: str) -> str:
    return (KNOWLEDGE_DIR / name).read_text(encoding="utf-8")


def read_sample(name: str) -> str:
    return (SAMPLES_DIR / name).read_text(encoding="utf-8")
