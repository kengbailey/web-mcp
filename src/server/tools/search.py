"""search, search_videos (Exa)."""

from __future__ import annotations

from fastmcp import FastMCP

from .common import owner, result, svc, tool


def _exa():
    from ...core.exa import Exa

    return svc().component("exa", Exa)


def register(mcp: FastMCP) -> None:
    @tool(mcp)
    async def search(
        query: str,
        limit: int = 5,
        include_domains: tuple[str, ...] = (),
        exclude_domains: tuple[str, ...] = (),
        start_published_date: str = "",
        end_published_date: str = "",
    ):
        """Web search: titles, URLs, query-relevant highlights. Read pages with fetch_content. Dates: YYYY-MM-DD or ISO-8601. Pass more: cursor to read_content."""
        return result(
            await _exa().search(
                owner(), query, limit, "", include_domains, exclude_domains,
                start_published_date, end_published_date,
            )
        )

    @tool(mcp)
    async def search_videos(query: str, limit: int = 5):
        """YouTube video search: titles, URLs, snippets. Use fetch_youtube_* for details or transcripts. Pass more: cursor to read_content."""
        return result(await _exa().videos(owner(), query, limit, ""))
