
import json
import sys
from pathlib import Path


APP_NAME = "AD Password Change"
APP_VERSION = "0.1.0"

RESOURCE_DIR = Path(__file__).resolve().parents[1]

APP_DIR = (
    Path(sys.executable).resolve().parent
    if getattr(sys, "frozen", False)
    else RESOURCE_DIR
)

CONFIG_PATH = APP_DIR / "config.json"
ICON_PATH = RESOURCE_DIR / "assets" / "pf.ico"


def load_domain() -> str:
    if not CONFIG_PATH.exists():
        return ""

    with CONFIG_PATH.open(encoding="utf-8") as file:
        config = json.load(file)

    return config.get("domain", "").strip()
