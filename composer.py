"""把同一订阅的文章组装成待发送消息。

规则：
- 单条消息最多 3950 个 Unicode 字符；
- 同一订阅的文章之间空一行；
- 超出上限时截断，并在末尾加省略号。
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from .config import Config, ContentFormat
from .models import Article

MAX_MESSAGE_CHARS = 3950
ELLIPSIS = "…"


@dataclass(frozen=True, slots=True)
class MessageBundle:
    """一条待发送消息及其包含的文章。"""

    text: str
    articles: tuple[Article, ...]


def source_intro(source_name: str) -> str:
    """新闻消息的统一来源开头。"""

    return f"我从{source_name}看到这样的文章："


def render_article(article: Article, content_format: ContentFormat) -> str:
    title = article.display_title
    link = article.link.strip()
    lead = article.summary.strip()
    body = article.body.strip()
    if content_format == "title":
        return title
    if content_format == "title_link":
        return f"{title}\n{link}" if link else title
    if content_format == "title_lead":
        return f"{title}\n{lead}" if lead else title
    if content_format == "title_body":
        return f"{title}\n{body}" if body else title
    parts = [title]
    if link:
        parts.append(link)
    if lead:
        parts.append(lead)
    return "\n".join(parts)


def pack_messages(
    articles: Sequence[Article],
    content_format: ContentFormat,
    *,
    limit: int = MAX_MESSAGE_CHARS,
    prefix: str = "",
) -> list[MessageBundle]:
    """按文章顺序合并为一条消息，超过 limit 时截断。

    ``prefix`` 会加在消息最前面（例如“我从源名称看到这样的文章：\n”），
    并占用该条消息的 3950 字额度。截断时保留 ``prefix`` 在内的前
    ``limit - 1`` 个字符，并追加省略号。
    """

    if limit <= 0:
        return []
    header = prefix.strip()
    header_line = f"{header}\n" if header else ""
    rendered: list[tuple[Article, str]] = []
    for article in articles:
        text = render_article(article, content_format)
        if text:
            rendered.append((article, text))
    if not rendered:
        return []
    full_text = header_line + "\n\n".join(text for _, text in rendered)
    if len(full_text) <= limit:
        return [
            MessageBundle(full_text, tuple(article for article, _ in rendered))
        ]

    visible_content = max(0, limit - 1 - len(header_line))
    included: list[Article] = []
    position = 0
    for article, text in rendered:
        if position >= visible_content:
            break
        included.append(article)
        position += len(text) + 2
    return [
        MessageBundle(
            full_text[: limit - 1] + ELLIPSIS,
            tuple(included),
        )
    ]


def starvation_warning(config: Config, subscription_count: int) -> str | None:
    """订阅数 × 每订阅上限超过用户接收总数时，提示饿死风险。"""

    capacity = subscription_count * config.per_source_limit
    if subscription_count <= 0 or capacity <= config.per_destination_limit:
        return None
    return (
        f"当前 {subscription_count} 个订阅 × 每订阅 {config.per_source_limit} 篇 = "
        f"{capacity} 篇，超过单次请求最多接收 {config.per_destination_limit} 篇的上限；"
        "排在后面的订阅可能长期发不出文章。建议提高“用户接收文章最大数量”或降低“每订阅发送文章数”。"
    )


__all__ = [
    "ELLIPSIS",
    "MAX_MESSAGE_CHARS",
    "MessageBundle",
    "pack_messages",
    "render_article",
    "source_intro",
    "starvation_warning",
]
