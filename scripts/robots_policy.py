#!/usr/bin/env python3
"""robots.txt evaluation following RFC 9309, independent of the Python version.

urllib.robotparser changed behavior between Python releases and matches agent names by
substring, so a group for "Google" was applied to Googlebot. This module is deterministic.
"""
from __future__ import annotations

import re
import urllib.parse

_ESCAPE = re.compile(r"%([0-9a-fA-F]{2})")
_UNRESERVED = set("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-._~")


def _normalize(path: str) -> str:
    """Compare percent-encoded and raw forms of the same path as equal."""
    quoted = urllib.parse.quote(path, safe="/%*$?&=+,;:@!'()[]~#")

    def decode(match: re.Match[str]) -> str:
        char = chr(int(match[1], 16))
        return char if char in _UNRESERVED else "%" + match[1].upper()
    return _ESCAPE.sub(decode, quoted)


def parse(text: str) -> tuple[list[tuple[set[str], list[tuple[str, str]]]], list[str]]:
    """Return (groups, sitemaps). A group is (lowercase agents, [(directive, path)])."""
    groups: list[tuple[set[str], list[tuple[str, str]]]] = []
    sitemaps: list[str] = []
    agents: set[str] = set()
    rules: list[tuple[str, str]] = []
    collecting_agents = False
    for raw in text.lstrip("\ufeff").splitlines():
        key, separator, value = raw.split("#", 1)[0].partition(":")
        if not separator:
            continue
        key, value = key.strip().lower(), value.strip()
        if key == "sitemap":
            sitemaps.append(value)
        elif key == "user-agent":
            if not collecting_agents:
                agents, rules = set(), []
                groups.append((agents, rules))
                collecting_agents = True
            token = re.match(r"\*|[A-Za-z_-]+", value)
            if token:
                agents.add(token[0].lower())
        elif key in {"allow", "disallow"}:
            collecting_agents = False
            if value and groups:
                rules.append((key, _normalize(value)))
    return groups, sitemaps


def _matches(pattern: str, path: str) -> bool:
    """Linear wildcard match ('*' and a final '$'); no regular expression backtracking."""
    anchored = pattern.endswith("$")
    parts = (pattern[:-1] if anchored else pattern).split("*")
    if not path.startswith(parts[0]):
        return False
    if len(parts) == 1:
        return not anchored or path == parts[0]
    position = len(parts[0])
    for part in parts[1:-1]:
        found = path.find(part, position)
        if found < 0:
            return False
        position = found + len(part)
    last = parts[-1]
    if anchored:
        return len(path) - len(last) >= position and path.endswith(last)
    return path.find(last, position) >= 0


def evaluate(text: str, agent: str, url: str) -> dict[str, str]:
    """Longest matching rule wins; Allow wins a tie; no match means allowed."""
    groups, _ = parse(text)
    name = agent.lower()
    selected = [rules for agents, rules in groups if name in agents]
    group = agent
    if not selected:
        selected, group = [rules for agents, rules in groups if "*" in agents], "*"
    parts = urllib.parse.urlsplit(url)
    path = _normalize((parts.path or "/") + (f"?{parts.query}" if parts.query else ""))
    best: tuple[int, bool, str] | None = None
    for rules in selected:
        for directive, pattern in rules:
            if _matches(pattern, path):
                candidate = (len(pattern), directive == "allow", f"{directive}: {pattern}")
                best = max(best, candidate) if best else candidate
    return {
        "access": "allowed" if best is None or best[1] else "blocked",
        "group": group if selected else "none",
        "rule": best[2] if best else "no matching rule",
    }
