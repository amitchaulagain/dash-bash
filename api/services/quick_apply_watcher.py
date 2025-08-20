import json
import time
from pathlib import Path
from typing import Optional

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

from api.utils.logging import logger


class QuickApplyJobsHandler(FileSystemEventHandler):
    """File system event handler for quick apply jobs file"""

    def __init__(self):
        self.last_modified: float = 0
        self.cached_data: Optional[dict] = None
        self.load_initial_data()

    def load_initial_data(self) -> None:
        try:
            file_path = Path("data/seek_quick_apply_jobs.json")
            if file_path.exists():
                with open(file_path, "r", encoding="utf-8") as f:
                    self.cached_data = json.load(f)
                self.last_modified = file_path.stat().st_mtime
            else:
                self.cached_data = {
                    "extracted_jobs": [],
                    "total_jobs_processed": 0,
                    "applications_attempted": 0,
                    "extraction_timestamp": None,
                }
        except Exception as e:
            logger.error(f"Failed to load initial quick apply jobs data: {e}")
            self.cached_data = {
                "extracted_jobs": [],
                "total_jobs_processed": 0,
                "applications_attempted": 0,
                "extraction_timestamp": None,
            }

    def on_modified(self, event):
        if not event.is_directory and event.src_path.endswith("seek_quick_apply_jobs.json"):
            try:
                file_path = Path(event.src_path)
                current_mtime = file_path.stat().st_mtime
                if current_mtime > self.last_modified:
                    self.last_modified = current_mtime
                    with open(file_path, "r", encoding="utf-8") as f:
                        self.cached_data = json.load(f)
                    logger.info("Quick apply jobs data updated in real-time")
            except Exception as e:
                logger.error(f"Failed to reload quick apply jobs data: {e}")

    def get_data(self) -> Optional[dict]:
        return self.cached_data


# Start a singleton observer on import
_quick_apply_handler = QuickApplyJobsHandler()
_observer = Observer()
_observer.schedule(_quick_apply_handler, path="data", recursive=False)
_observer.start()


def get_quick_apply_handler() -> QuickApplyJobsHandler:
    return _quick_apply_handler 