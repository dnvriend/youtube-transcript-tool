"""Filename generation utilities.

Provides functions for generating kebab-case filenames from video titles.
"""

from slugify import slugify

from youtube_transcript_tool.logging_config import get_logger

logger = get_logger(__name__)


def to_kebab_filename(title: str, extension: str = ".md") -> str:
    """Convert a video title to a kebab-case filename.

    Args:
        title: The video title to convert
        extension: File extension (default: .md)

    Returns:
        Kebab-case filename with extension (e.g., "my-video-title.md")
    """
    # Convert to kebab-case using slugify
    kebab_name = slugify(title, separator="-")

    # Ensure extension starts with a dot
    if not extension.startswith("."):
        extension = f".{extension}"

    filename = f"{kebab_name}{extension}"
    logger.debug("Generated filename: %s from title: %s", filename, title)

    return filename


def to_apa7_filename(
    channel: str, upload_date: str | None, title: str, extension: str = ".md"
) -> str:
    """Generate APA7-style filename: {author}-{year}-{title}.{ext}

    Args:
        channel: YouTube channel name (author)
        upload_date: Upload date in YYYYMMDD format
        title: Video title
        extension: File extension (default: .md)

    Returns:
        APA7-style filename (e.g., "zstatistics-2018-teach-me-statistics.md")
    """
    # Convert components to kebab-case
    author_slug = slugify(channel, separator="-")
    title_slug = slugify(title, separator="-")

    # Extract year from upload_date (YYYYMMDD format)
    year = upload_date[:4] if upload_date and len(upload_date) >= 4 else "unknown"

    # Ensure extension starts with a dot
    if not extension.startswith("."):
        extension = f".{extension}"

    filename = f"{author_slug}-{year}-{title_slug}{extension}"
    logger.debug("Generated APA7 filename: %s", filename)

    return filename
