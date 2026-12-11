import json
from pathlib import Path
from typing import Any

import jsonschema


class OrderValidator:
    def __init__(self, schema_path: Path) -> None:
        with open(schema_path, encoding="utf-8") as f:
            self.schema = json.load(f)
        self.validator = jsonschema.Draft7Validator(self.schema)

    def validate(self, payload: dict[str, Any]) -> None:
        self.validator.validate(payload)

    def is_valid(self, payload: dict[str, Any]) -> bool:
        return self.validator.is_valid(payload)
