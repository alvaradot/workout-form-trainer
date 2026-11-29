import os
from typing import Dict, Any


class MultimediaManager:
    def __init__(self, static_root: str = "static/media"):
        self.static_root = static_root

    def getMedia(self, mediaID: str) -> Dict[str, Any]:
        """Resolves a media key to a web path and checks if the file exists yet."""
        clean_rel = mediaID.lstrip("/")
        disk_path = os.path.join(self.static_root, clean_rel)
        exists = os.path.isfile(disk_path)
        ext = os.path.splitext(clean_rel)[1].lower()
        media_type = "video" if ext in {".mp4", ".webm"} else "image"

        return {
            "media_id": mediaID,
            "url": f"/static/media/{clean_rel}",
            "exists": exists,
            "media_type": media_type,
            "placeholder_label": f"Media asset pending: static/media/{clean_rel}",
        }

    def formatComparisonView(self, correctMediaID: str, incorrectMediaID: str) -> Dict[str, Any]:
        return {
            "correct": self.getMedia(correctMediaID),
            "incorrect": self.getMedia(incorrectMediaID),
        }