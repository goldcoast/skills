#!/usr/bin/env python3
"""
fetch_producthunt.py — Product Hunt 采集（国内可访问版）
数据源：Product Hunt 官方 + RSS 备用方案
"""
import json
import re
from fetcher import http_get_text, http_get_json


def fetch_producthunt_top(limit=15):
    """获取 Product Hunt 今日热门"""
    # 方案1: 官方 GraphQL API (需要 API Key，但部分数据公开)
    url = "https://api.producthunt.com/v1/posts"
    data = http_get_json(url, headers={
        'Authorization': '',
        'Accept': 'application/json',
    })
    if data and 'posts' in data:
        results = []
        for post in data['posts'][:limit]:
            results.append({
                'title': post.get('name', ''),
                'url': post.get('website', ''),
                'description': post.get('tagline', ''),
                'votes': post.get('votes_count', 0),
                'comments': post.get('comments_count', 0),
                'source': 'Product Hunt',
                'section': 'producthunt',
            })
        if results:
            return results
    
    # 方案2: 晨羽 PH 日报 GitHub 归档（RSS 格式，国内可访问）
    return _fetch_ph_archive(limit)


def _fetch_ph_archive(limit=15):
    """通过 GitHub 上的 PH 日报归档获取"""
    import datetime
    today = datetime.date.today()
    
    # 尝试最近3天
    for days_ago in range(3):
        date = today - datetime.timedelta(days=days_ago)
        date_str = date.strftime('%Y-%m-%d')
        url = f"https://raw.githubusercontent.com/nowccp/ph-daily/main/{date_str}.md"
        text = http_get_text(url, timeout=15)
        if text:
            results = _parse_ph_archive(text, limit)
            if results:
                return results
    return []


def _parse_ph_archive(text, limit=15):
    """解析 PH 日报 Markdown"""
    results = []
    lines = text.split('\n')
    for line in lines:
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        # 匹配产品链接行: - [产品名](URL)
        m = re.match(r'-\s*\[(.+?)\]\((https?://[^\)]+)\)', line)
        if m:
            title = m.group(1).strip()
            url = m.group(2).strip()
            results.append({
                'title': title,
                'url': url,
                'description': '',
                'votes': 0,
                'source': 'Product Hunt',
                'section': 'producthunt',
            })
            if len(results) >= limit:
                break
    return results


if __name__ == '__main__':
    items = fetch_producthunt_top(5)
    print(json.dumps(items, ensure_ascii=False, indent=2))
