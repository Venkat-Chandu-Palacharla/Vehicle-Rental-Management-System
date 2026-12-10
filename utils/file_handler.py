"""Safe JSON list persistence using atomic replacement."""

import json
import os
import tempfile
from pathlib import Path


class StorageError(Exception):
    """Raised when a JSON data file cannot be read or safely written."""


class JsonFileStore:
    """Read and atomically replace a JSON file containing a list of records."""

    def __init__(self, path: Path) -> None:
        self.path = Path(path)

    def load(self) -> list:
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            if not self.path.exists():
                self.save([])
                return []
            raw_data = self.path.read_text(encoding="utf-8")
            if not raw_data.strip():
                return []
            records = json.loads(raw_data)
        except FileNotFoundError as error:
            raise StorageError(f"Data file is unavailable: {self.path}") from error
        except PermissionError as error:
            raise StorageError(f"Permission denied reading {self.path}.") from error
        except json.JSONDecodeError as error:
            raise StorageError(f"Invalid JSON in {self.path}: {error.msg} (line {error.lineno}).") from error
        except OSError as error:
            raise StorageError(f"Could not read {self.path}: {error}") from error
        if not isinstance(records, list) or any(not isinstance(item, dict) for item in records):
            raise StorageError(f"Expected a JSON array of records in {self.path}.")
        return records

    def save(self, records: list) -> None:
        temporary_path = None
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile(
                mode="w",
                encoding="utf-8",
                dir=self.path.parent,
                prefix=f".{self.path.name}.",
                suffix=".tmp",
                delete=False,
            ) as temporary_file:
                temporary_path = Path(temporary_file.name)
                json.dump(records, temporary_file, indent=2, ensure_ascii=False)
                temporary_file.write("\n")
                temporary_file.flush()
                os.fsync(temporary_file.fileno())
            os.replace(temporary_path, self.path)
        except PermissionError as error:
            raise StorageError(f"Permission denied writing {self.path}.") from error
        except (OSError, TypeError, ValueError) as error:
            raise StorageError(f"Could not safely save {self.path}: {error}") from error
        finally:
            if temporary_path is not None and temporary_path.exists():
                try:
                    temporary_path.unlink()
                except OSError as error:
                    raise StorageError(
                        f"Could not remove temporary file {temporary_path}: {error}"
                    ) from error
