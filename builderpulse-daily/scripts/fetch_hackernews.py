#!/usr/bin/env python3
"""
fetch_hackernews.py — Hacker News 采集
数据源：Algolia HN API (hn.algolia.com)
"""
import json
import time
import urllib.request
import urllib.error
from datetime import datetime


def _get(url, timeout=15):
    try:
        req = urllib.request.Request(url, headers={
            'User-Agent': 'BuilderPulse/1.0',
            'Accept': 'application/json',
        })
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read()
            try:
                return json.loads(raw.decode('utf-8'))
            except json.JSONDecodeError:
                return json.loads(raw.decode('utf-8', errors='replace'))
    except Exception as e:
        print(f"[HN] GET {url} → {e}", file=__import__('sys').stderr)
        return None


def fetch_hn_top(limit=15):
    """HN Top Stories（按 points 过滤和排序）"""
    # 旧版 Algolia 不支持 sortBy=points，改用 points>0 过滤
    url = f"https://hn.algolia.com/api/v1/search?tags=front_page&hitsPerPage={limit}&numericFilters=points>20"
    data = _get(url)
    if not data:
        # 降级：不加过滤
        url2 = f"https://hn.algolia.com/api/v1/search?tags=front_page&hitsPerPage={limit}"
        data = _get(url2)
    if not data:
        return []
    
    results = []
    for hit in data.get('hits', []):
        obj_id = hit.get('objectID', '')
        story_url = hit.get('url') or f"https://news.ycombinator.com/item?id={obj_id}"
        created = hit.get('created_at', '')
        ts = created[:16] if created else ''
        results.append({
            'title': hit.get('title', ''),
            'url': story_url,
            'hn_url': f"https://news.ycombinator.com/item?id={obj_id}",
            'points': hit.get('points', 0),
            'comments': hit.get('num_comments', 0),
            'author': hit.get('author', 'unknown'),
            'time': ts,
            'source': 'Hacker News',
            'section': 'hn_top',
        })
    return results


def fetch_hn_ask_show(limit=10):
    """HN Ask / Show HN（创新想法来源）"""
    results = []
    for tag in ('ask_hn', 'show_hn'):
        url = f"https://hn.algolia.com/api/v1/search?tags={tag}&hitsPerPage={limit}"
        data = _get(url)
        if not data:
            continue
        for hit in data.get('hits', []):
            obj_id = hit.get('objectID', '')
            results.append({
                'title': hit.get('title', ''),
                'url': hit.get('url') or f"https://news.ycombinator.com/item?id={obj_id}",
                'hn_url': f"https://news.ycombinator.com/item?id={obj_id}",
                'points': hit.get('points', 0),
                'comments': hit.get('num_comments', 0),
                'author': hit.get('author', 'unknown'),
                'time': hit.get('created_at', '')[:16] if hit.get('created_at') else '',
                'source': 'Hacker News',
                'section': f'hn_{tag}',
            })
    return results


def fetch_hn_all(limit=20):
    """合并 HN Top + Ask/Show"""
    top = fetch_hn_top(limit)
    ask_show = fetch_hn_ask_show(limit // 2)
    return top + ask_show


if __name__ == '__main__':
    items = fetch_hn_all(15)
    print(json.dumps(items, ensure_ascii=False, indent=2))
