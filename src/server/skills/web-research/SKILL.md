---
name: web-research
description: >-
  Research the web, PDFs, forums, Reddit, and YouTube efficiently using Web MCP
  tools while keeping context lean. Use when conducting multi-step web research,
  reading long documents or forum threads, digging through Reddit discussions,
  or inspecting YouTube videos and transcripts.
---

# Web MCP Research Workflow

Web MCP returns compact plain text with short cursors for anything longer.
Follow these patterns to get high signal with minimal token spend and round trips.

## 1. Web Search, Pages, PDFs & Forums

1. **Discover with `search`:** Use `include_domains`, `exclude_domains`, and
   `start_published_date` / `end_published_date` (`YYYY-MM-DD` or full ISO-8601) to narrow
   noise. Each search caches 10 hits for 10 minutes; pass `more: <cursor>` to `read_content`
   before issuing a new query.
2. **Triage before reading whole pages:**
   - Call `fetch_content(url, mode="outline")` to inspect headings on long docs/PDFs.
   - Call `fetch_content(url, mode="excerpts", query="...")` to pull BM25-ranked paragraphs.
   - Switching between `content`, `outline`, and `excerpts` reuses the 60-minute cached
     extraction with zero refetch.
3. **Keep `links=false` by default:** Only set `links=true` when you specifically need
   outbound URLs to follow.
4. **Forums (XenForo / XDA):** Thread pages (`/t/...`), forum pages (`/f/...`), and
   category listings (`/c/...`) render compactly with inline thread/subforum URLs and
   collapsed quotes. Use `mode="excerpts"` on large category pages to jump straight to a
   device subforum, and follow `next:` or `next page:` with `read_content(cursor)`.

## 2. Reddit Research

1. **Find threads with `search_reddit` or `fetch_subreddit`:**
   - Scope with `subreddit` whenever you know the community.
   - Use `match="title"` for exact-phrase title matches, or keep `match="all"` with Reddit
     Lucene qualifiers like `title:(async timeout)`, `author:username`, `flair:Solved`, or
     `self:yes`.
   - Use `fetch_subreddit_info` when you need a community's rules, scope, or activity.
2. **Read the post before comments:** Call `fetch_reddit_post(reference)` first (accepts post
   IDs, `t3_` IDs, full URLs, `redd.it` links, and `/s/` share links). Crosspost bodies,
   galleries, videos, and flair are surfaced automatically.
3. **Navigate comments smartly (`fetch_reddit_comments`):**
   - Pick `sort` intentionally: `top` (consensus), `qa` (AMAs / Q&A), `new` (active outages
     or recent developments), `controversial` (dissenting takes).
   - Increase `limit` (up to `25`, default `10`) on active threads to reduce round trips.
   - Look for `[OP]` and `[mod]` badges to spot authoritative answers and follow-ups.
   - Expand any truncated comment (`[+N chars: <cursor>]`) with `read_content(cursor)` —
     this returns the full comment in clean markdown with intact code blocks and lists.
   - When you see `… more replies under <id>` or want to inspect a specific sub-thread,
     call `fetch_reddit_comments(reference=..., parent_id="<id>")` instead of paging linearly.

## 3. YouTube Research

1. **Check metadata first:** Call `fetch_youtube_content` before `fetch_youtube_transcript`
   to verify duration, live status, and whether chapters or links in the description already
   answer the question.
2. **Transcripts run locally via speech-to-text:** `fetch_youtube_transcript` downloads
   audio and transcribes it directly (never YouTube captions). Pass `timestamps=false` if
   you don't need `[m:ss]` markers.
3. **Filter comments:** Use `fetch_youtube_comments(reference, query="...")` to search
   within comments and `parent_id` to read replies to a specific comment.

## 4. Paging & Error Handling

- **Any cursor (`next:`, `next page:`, `more:`, `[+N chars: <cursor>]`):** Always pass to
  `read_content(cursor)` (optionally overriding `max_chars`, clamped to 500–20,000).
- **`ERROR CURSOR_EXPIRED`:** Cursors live 60 minutes (process-local); re-run the original call.
- **`ERROR NOT_CONFIGURED`:** That provider key isn't set; fall back to another tool (e.g.,
  `search` with `include_domains=["reddit.com"]` if Reddit OAuth is unavailable).
