#!/usr/bin/env python3
"""
fetch_reddit.py — Reddit 社区热帖采集
数据源：Reddit JSON API (非登录)
"""
import json
from fetcher import http_get_json


REDDIT_HEADERS = {
    'User-Agent': 'BuilderPulse/1.0 (script; like PRAW-compatible)',
    'Accept': 'application/json',
}


# Indie/Side Project 相关 subreddits
TARGET_SUBREDDITS = [
    'SideProject',      # 独立项目分享
    'indiehackers',     # 独立开发者商业化
    'Entrepreneur',     # 创业
    'programming',      # 编程讨论
    '.BuildIt',         # 工具和项目构建
    'startups',         # 创业公司
]


def fetch_reddit_hot(subreddit, limit=10):
    """获取指定 subreddit 的 Hot 帖子"""
    url = f"https://www.reddit.com/r/{subreddit}/hot.json?limit={limit}"
    data = http_get_json(url, headers=REDDIT_HEADERS)
    if not data or 'data' not in data:
        return []
    
    results = []
    for post in data['data']['children']:
        p = post['data']
        results.append({
            'title': p.get('title', ''),
            'url': p.get('url', ''),
            'reddit_url': f"https://reddit.com{r['permalink']}" if (r := p) and p.get('permalink') else '',
            'subreddit': p.get('subreddit', ''),
            'score': p.get('score', 0),
            'comments': p.get('num_comments', 0),
            'author': p.get('author', 'unknown'),
            'flair': p.get('link_flair_text', ''),
            'created': p.get('created_utc', 0),
            'source': 'Reddit',
            'section': 'reddit',
        })
    return results


def fetch_reddit_multi(limit=10):
    """同时抓取多个目标 subreddit"""
    all_results = []
    for sr in TARGET_SUBREDDITS:
        items = fetch_reddit_hot(sr, limit)
        all_results.extend(items)
    # 按热度排序
    all_results.sort(key=lambda x: x['score'], reverse=True)
    return all_results[:limit]


def fetch_reddit_search(query, limit=10):
    """搜索 Reddit 帖子"""
    import urllib.parse
    encoded_q = urllib.parse.quote(query)
    url = f"https://www.reddit.com/search.json?q={encoded_q}&sort=hot&limit={limit}"
    data = http_get_json(url, headers=REDDIT_HEADERS)
    if not data or 'data' not in data:
        return []
    
    results = []
    for post in data['data']['children']:
        p = post['data']
        results.append({
            'title': p.get('title', ''),
            'url': p.get('url', ''),
            'reddit_url': f"https://reddit.com{p.get('permalink', '')}",
            'subreddit': p.get('subreddit', ''),
            'score': p.get('score', 0),
            'comments': p.get('num_comments', 0),
            'author': p.get('author', 'unknown'),
            'source': 'Reddit',
            'section': 'reddit_search',
        })
    return results


def fetch_reddit_pain_points(limit=15):
    """
    专门抓取开发者/创业者抱怨工具的帖子。
    通过搜索 "I hate", "frustrated", "why does", "worst" 等关键词。
    """
    pain_keywords = [
        'too expensive', 'paying for', 'hate using',
        'annoying', 'frustrating', 'why is there no',
        'replaced by AI', 'paid and useless', 'no good option',
    ]
    results = []
    for kw in pain_keywords:
        items = fetch_reddit_search(kw, limit=5)
        results.extend(items)
    
    # 去重并按评论数排序
    seen = set()
    deduped = []
    for item in results:
        key = item['title']
        if key not in seen:
            seen.add(key)
            deduped.append(item)
    
    deduped.sort(key=lambda x: x['comments'], reverse=True)
    return deduped[:limit]


if __name__ == '__main__':
    items = fetch_reddit_multi(10)
    print(json.dumps(items, ensure_ascii=False, indent=2))
