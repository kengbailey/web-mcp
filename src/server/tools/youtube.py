"""fetch_youtube_content, fetch_youtube_transcript, fetch_youtube_comments."""

from __future__ import annotations

from typing import Literal

from fastmcp import Context, FastMCP

from .common import owner, result, svc, tool
from .web import DEFAULT_MAX_CHARS


def _youtube():
    from ...core.youtube import YouTube

    return svc().component("youtube", YouTube)


def register(mcp: FastMCP) -> None:
    @tool(mcp)
    async def fetch_youtube_content(reference: str):
        """YouTube video metadata and description (video id or URL). No transcript or comments."""
        return result(await _youtube().video(owner(), reference))

    @tool(mcp, deadline=300)
    async def fetch_youtube_transcript(
        ctx: Context,
        reference: str,
        language: str = "",
        max_chars: int = DEFAULT_MAX_CHARS,
        timestamps: bool = True,
    ):
        """Transcribe a YouTube video via speech-to-text (up to 5 min). language: ISO code, default original. Pass next: cursor to read_content."""
        return result(
            await _youtube().transcript(
                owner(), reference, language, max_chars, timestamps,
                progress=ctx.report_progress,
            )
        )

    @tool(mcp)
    async def fetch_youtube_comments(
        reference: str,
        limit: int = 10,
        order: Literal["relevance", "time"] = "relevance",
        parent_id: str = "",
        query: str = "",
    ):
        """YouTube comments (needs YOUTUBE_API_KEY). parent_id lists replies; query filters. Pass more: cursor to read_content."""
        return result(await _youtube().comments(owner(), reference, limit, "", order, parent_id, query))
