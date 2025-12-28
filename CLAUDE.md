# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

YouTube transcript downloader CLI that provides download, list, and translate commands for YouTube video transcripts with multiple output formats (text, JSON, SRT, WebVTT).

## Development Commands

```bash
# Install dependencies
make install

# Run tool locally
uv run youtube-transcript-tool [args]

# Lint and format
make lint                  # Run ruff check
make format                # Run ruff format

# Type checking
make typecheck             # Run mypy

# Testing
make test                  # Run all tests
uv run pytest tests/test_utils.py -v              # Run single test file
uv run pytest tests/test_utils.py::test_name -v   # Run single test

# Security scanning
make security              # Run all security checks (bandit, pip-audit, gitleaks)

# Full checks
make check                 # lint + typecheck + test + security
make pipeline              # format + check + build + install-global

# Build and install globally
make build                 # Build package
make install-global        # Install globally with uv tool
```

## Architecture

```
youtube_transcript_tool/
├── cli.py            # Click CLI entry point with all commands (download, list, translate, formats, completion)
├── transcript.py     # Core transcript download/translate functionality using youtube-transcript-api
├── completion.py     # Shell completion command (bash, zsh, fish)
├── logging_config.py # Multi-level verbosity logging (setup_logging, get_logger)
└── utils.py          # Utility functions
```

**Key patterns:**
- CLI uses Click's `@click.group()` for subcommands
- Verbose logging via count flag (`-v`, `-vv`, `-vvv`) - call `setup_logging(verbose)` first in each command
- All transcript operations go through `YouTubeTranscriptApi` from `youtube-transcript-api`

## Code Style

- Python 3.14+
- Type hints required for all functions
- 100 char line length
- Strict mypy checking enabled
- Ruff for linting/formatting

## Adding New Commands

1. Create function with `@main.command("name")` decorator in `cli.py`
2. Add `-v/--verbose` option and call `setup_logging(verbose)` first
3. Use `get_logger(__name__)` for logging
4. Shell completion works automatically for new commands
