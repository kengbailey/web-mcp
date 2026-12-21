"""fetch_content, read_content."""

from __future__ import annotations

from typing import Literal

from fastmcp import FastMCP

from ...core.config import Settings
from ...core.services import Services
from .common import owner, result, svc, tool

DEFAULT_MAX_CHARS = Settings.from_env().default_max_chars


def _web(services: Services | None = None):
    from ...core.web import Web

    return (services or svc()).component("web", Web)


async def prewarm(services: Services) -> None:
    await _web(services).prewarm()


def register(mcp: FastMCP) -> None:
    @tool(mcp)
    async def fetch_content(
        url: str,
        max_chars: int = DEFAULT_MAX_CHARS,
        mode: Literal["content", "outline", "excerpts"] = "content",
        query: str = "",
        links: bool = False,
    ):
        """Read a web page, PDF or forum thread/listing as compact markdown. outline: headings only; excerpts: paragraphs matching query. links=true appends page links."""
        return result(await _web().fetch(owner(), url, max_chars, mode, query, links))

    @tool(mcp)
    async def read_content(cursor: str, max_chars: int = DEFAULT_MAX_CHARS):
        """Continue any long text, forum page, search listing or comment thread from its next: or more: cursor."""
        who = owner()
        kind = svc().cursors.kind(who, cursor)
        if kind in ("web_search", "video_search"):
            from .search import _exa

            return result(_exa().next_page(who, cursor, kind))
        if kind in ("reddit_search", "reddit_subreddit", "reddit_comments"):
            from .reddit import _reddit

            return result(await _reddit().next_page(who, cursor, kind))
        if kind == "youtube_comments":
            from .youtube import _youtube

            return result(await _youtube().next_page(who, cursor))
        return result(await _web().read(who, cursor, max_chars))
