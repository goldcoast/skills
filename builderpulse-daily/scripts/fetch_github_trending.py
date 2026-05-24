#!/usr/bin/env python3
"""
fetch_github_trending.py — GitHub Trending 采集（国内可访问版）
数据源：api.github.com（已确认国内可访问）
"""
import json
import re
from fetcher import http_get_json


def fetch_github_trending(limit=20, language=None):
    """
    获取 GitHub 流行仓库（按 star 数排序）。
    language: 'python' | 'typescript' | 'go' | None（全语言）
    """
    lang_q = f'+language:{language}' if language else ''
    url = (
        f"https://api.github.com/search/repositories"
        f"?q=stars:>100+created:>2024-01-01{lang_q}"
        f"&sort=stars&order=desc&per_page={limit}"
    )
    
    data = http_get_json(url, timeout=20)
    if not data or 'items' not in data:
        return []
    
    results = []
    for repo in data['items'][:limit]:
        desc = repo.get('description') or ''
        lang = repo.get('language') or 'Unknown'
        results.append({
            'title': repo.get('name', ''),
            'url': repo.get('html_url', ''),
            'description': desc,
            'author': repo.get('owner', {}).get('login', ''),
            'language': lang,
            'stars': repo.get('stargazers_count', 0),
            'today_stars': 0,
            'forks': repo.get('forks_count', 0),
            'issues': repo.get('open_issues_count', 0),
            'source': 'GitHub',
            'section': 'github_trending',
        })
    return results


def fetch_github_daily_stars(limit=20):
    """获取近期高活跃仓库（按更新频率排序）"""
    url = (
        f"https://api.github.com/search/repositories"
        f"?q=stars:>500+pushed:>2026-04-13"
        f"&sort=updated&order=desc&per_page={limit}"
    )
    
    data = http_get_json(url, timeout=20)
    if not data or 'items' not in data:
        return []
    
    results = []
    for repo in data['items'][:limit]:
        results.append({
            'title': repo.get('name', ''),
            'url': repo.get('html_url', ''),
            'description': repo.get('description') or '',
            'author': repo.get('owner', {}).get('login', ''),
            'language': repo.get('language') or 'Unknown',
            'stars': repo.get('stargazers_count', 0),
            'today_stars': 0,
            'forks': repo.get('forks_count', 0),
            'source': 'GitHub',
            'section': 'github_trending',
        })
    return results


if __name__ == '__main__':
    items = fetch_github_trending(10)
    print(json.dumps(items, ensure_ascii=False, indent=2))
