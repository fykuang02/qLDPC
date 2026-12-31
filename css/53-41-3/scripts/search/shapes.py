from pathlib import Path
import json

DATA = json.loads(Path(__file__).with_name("shapes.json").read_bytes())


def shape(h):
    return DATA[h][0]
