#!/usr/bin/env python3
"""
fetch_google_trends.py — 搜索趋势采集（国内可访问版）
数据源：微博热搜（API）、知乎热榜（RSS）
"""
import json
import re
from fetcher import http_get_text, http_get_json


def fetch_weibo_hot(limit=20):
    """获取微博实时热搜榜"""
    # 微博热搜 API（部分公开）
    api_urls = [
        "https://weibo.com/ajax/side/hotSearch",
        "https://top.baidu.com/api?type=json",
    ]
    
    results = []
    for url in api_urls:
        data = http_get_json(url, timeout=10)
        if data:
            # 微博格式
            if 'data' in data and 'realtime' in data.get('data', {}):
                for item in data['data']['realtime'][:limit]:
                    results.append({
                        'title': item.get('word', ''),
                        'url': f"https://s.weibo.com/weibo?q={item.get('word', '')}",
                        'hot_value': item.get('raw_hot', 0),
                        'source': '微博热搜',
                        'section': 'weibo_trends',
                    })
                break
            # 百度格式
            elif 'data' in data and 'hotList' in data.get('data', {}):
                for item in data['data']['hotList'][:limit]:
                    results.append({
                        'title': item.get('query', ''),
                        'url': item.get('url', ''),
                        'hot_value': item.get('Score', 0),
                        'source': '百度热搜',
                        'section': 'baidu_trends',
                    })
                break
    
    return results


def fetch_zhihu_hot(limit=15):
    """获取知乎热榜（RSS 格式）"""
    # 知乎热榜 RSS
    rss_url = "https://www.zhihu.com/rss"
    text = http_get_text(rss_url, timeout=15)
    if not text:
        return []
    
    results = []
    item_blocks = re.findall(r'<item>(.*?)</item>', text, re.DOTALL)
    for block in item_blocks[:limit]:
        title_m = re.search(r'<title>(.*?)</title>', block)
        link_m = re.search(r'<link>(.*?)</link>', block)
        if title_m:
            title = title_m.group(1).replace('<![CDATA[', '').replace(']]>', '').strip()
            if title in ('知乎首页', '知乎日报', ''):
                continue
            results.append({
                'title': title,
                'url': link_m.group(1) if link_m else '',
                'description': '',
                'source': '知乎热榜',
                'section': 'zhihu_hot',
            })
    return results


def fetch_baidu_trends(limit=15):
    """获取百度热搜榜"""
    # 百度热搜 JSON API
    url = "https://top.baidu.com/api?type=json"
    data = http_get_json(url, timeout=10)
    
    results = []
    if data and 'data' in data:
        for item in data['data'].get('hotList', [])[:limit]:
            query = item.get('query', '')
            results.append({
                'title': query,
                'url': f"https://www.baidu.com/s?wd={query}",
                'hot_value': item.get('index', 0),
                'source': '百度热搜',
                'section': 'baidu_trends',
            })
    return results


if __name__ == '__main__':
    zh = fetch_zhihu_hot(5)
    print(f"知乎: {len(zh)} items")
    for item in zh[:3]:
        print(f"  - {item['title'][:60]}")
    
    bd = fetch_baidu_trends(5)
    print(f"百度: {len(bd)} items")
    for item in bd[:3]:
        print(f"  - {item['title'][:60]}")
