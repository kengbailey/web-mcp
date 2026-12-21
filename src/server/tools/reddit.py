"""search_reddit, fetch_subreddit, fetch_subreddit_info, fetch_reddit_post, fetch_reddit_comments."""

from __future__ import annotations

from typing import Literal

from fastmcp import FastMCP

from .common import owner, result, svc, tool

Period = Literal["hour", "day", "week", "month", "year", "all"]


def _reddit():
    from ...core.reddit import Reddit

    return svc().component("reddit", Reddit)


def register(mcp: FastMCP) -> None:
    @tool(mcp)
    async def search_reddit(
        query: str,
        subreddit: str = "",
        limit: int = 5,
        match: Literal["all", "title"] = "all",
        sort: Literal["relevance", "hot", "top", "new", "comments"] = "relevance",
        time_filter: Period = "all",
    ):
        """Find Reddit posts, optionally within one subreddit. Rows show id, score, comments, age, title. Pass more: cursor to read_content."""
        return result(await _reddit().search(owner(), query, subreddit, limit, "", match, sort, time_filter))

    @tool(mcp)
    async def fetch_subreddit(
        subreddit: str,
        sort: Literal["hot", "new", "top", "rising", "controversial"] = "hot",
        time_filter: Period = "day",
        limit: int = 5,
    ):
        """List a subreddit's posts. time_filter applies to top/controversial. Pass more: cursor to read_content."""
        return result(await _reddit().subreddit(owner(), subreddit, sort, time_filter, limit, ""))

    @tool(mcp)
    async def fetch_subreddit_info(subreddit: str):
        """Subreddit description, subscribers and activity."""
        return result(await _reddit().info(owner(), subreddit))

    @tool(mcp)
    async def fetch_reddit_post(reference: str):
        """Read a Reddit post (URL or id): metadata and body, no comments."""
        return result(await _reddit().post(owner(), reference))

    @tool(mcp)
    async def fetch_reddit_comments(
        reference: str,
        limit: int = 10,
        sort: Literal["confidence", "top", "new", "controversial", "old", "qa"] = "top",
        parent_id: str = "",
    ):
        """Reddit comments as an indented tree (limit 1-25). parent_id focuses one thread. Pass more: cursor to read_content."""
        return result(await _reddit().comments(owner(), reference, limit, "", sort, parent_id))
