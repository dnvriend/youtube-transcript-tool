"""YouTube video metadata fetching via yt-dlp.

Provides functions to fetch video title, description, and other metadata
without requiring a YouTube Data API key.
"""

from dataclasses import dataclass
from typing import Any

import yt_dlp  # type: ignore[import-untyped]

from youtube_transcript_tool.logging_config import get_logger

logger = get_logger(__name__)


# Month names for APA date formatting
_MONTH_NAMES = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
]


@dataclass
class VideoMetadata:
    """YouTube video metadata."""

    title: str
    description: str
    channel: str
    upload_date: str | None
    duration: int | None
    view_count: int | None
    url: str


def format_apa_date(upload_date: str | None) -> str:
    """Format upload date as APA7 style (Month Day).

    Args:
        upload_date: Date in YYYYMMDD format (e.g., "20181115")

    Returns:
        Formatted date string (e.g., "November 15")
    """
    if not upload_date or len(upload_date) != 8:
        return ""

    try:
        month_idx = int(upload_date[4:6]) - 1
        day = int(upload_date[6:8])
        month_name = _MONTH_NAMES[month_idx]
        return f"{month_name} {day}"
    except (ValueError, IndexError):
        return ""


def format_apa_citation(metadata: VideoMetadata) -> str:
    """Format video metadata as APA7 citation.

    APA7 format for YouTube videos:
    Channel. (Year, Month Day). Title of video [Video]. YouTube. URL

    Args:
        metadata: VideoMetadata object

    Returns:
        Formatted APA7 citation string
    """
    year = metadata.upload_date[:4] if metadata.upload_date else "n.d."
    date_str = format_apa_date(metadata.upload_date)

    if date_str:
        date_part = f"{year}, {date_str}"
    else:
        date_part = year

    return f"{metadata.channel}. ({date_part}). {metadata.title} [Video]. YouTube. {metadata.url}"


def fetch_video_metadata(url: str) -> VideoMetadata:
    """Fetch video metadata from YouTube using yt-dlp.

    Args:
        url: YouTube video URL

    Returns:
        VideoMetadata object with title, description, etc.

    Raises:
        ValueError: If metadata cannot be fetched
    """
    logger.info("Fetching video metadata from: %s", url)

    ydl_opts: dict[str, Any] = {
        "quiet": True,
        "no_warnings": True,
        "skip_download": True,
        "extract_flat": False,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)

            if info is None:
                raise ValueError("Could not extract video information")

            title = info.get("title", "Unknown Title")
            description = info.get("description", "")
            channel = info.get("channel", info.get("uploader", "Unknown"))
            upload_date = info.get("upload_date")
            duration = info.get("duration")
            view_count = info.get("view_count")

            logger.debug("Fetched metadata - Title: %s, Channel: %s", title, channel)

            return VideoMetadata(
                title=title,
                description=description or "",
                channel=channel,
                upload_date=upload_date,
                duration=duration,
                view_count=view_count,
                url=url,
            )

    except Exception as e:
        logger.error("Failed to fetch video metadata: %s", str(e))
        logger.debug("Full traceback:", exc_info=True)
        raise ValueError(f"Could not fetch video metadata: {e}") from e
