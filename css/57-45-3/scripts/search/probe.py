from pathlib import Path
import json

F = Path(__file__).parent


def read(name):
    return json.loads((F / (name + ".json")).read_bytes())


def store(name, result):
    (F / (name + ".json")).write_text(json.dumps(result))
