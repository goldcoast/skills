#!/usr/bin/env python3
"""
fetch_chinese_news.py — 国内技术资讯采集
数据源：36氪 (36kr.com)、少数派 (sspai.com)
"""
import json
import re
import time
from fetcher import http_get_text, http_get_json


def fetch_36kr(limit=15):
    """获取 36氪 首页/科技热门文章"""
    # 36氪 RSS
    rss_url = "https://36kr.com/feed"
    text = http_get_text(rss_url, timeout=15)
    if not text:
        return []
    
    items = _parse_rss_items(text, limit)
    results = []
    for item in items[:limit]:
        title = item.get('title', '')
        link = item.get('link', '')
        pub_date = item.get('pubDate', '')[:10] if item.get('pubDate') else ''
        results.append({
            'title': title,
            'url': link,
            'description': item.get('description', '')[:200],
            'pub_date': pub_date,
            'source': '36氪',
            'section': '36kr',
        })
    return results


def fetch_sspai(limit=10):
    """获取少数派热门文章"""
    # 少数派 RSS
    rss_url = "https://sspai.com/feed"
    text = http_get_text(rss_url, timeout=15)
    if not text:
        return []
    
    items = _parse_rss_items(text, limit)
    results = []
    for item in items[:limit]:
        title = item.get('title', '')
        link = item.get('link', '')
        results.append({
            'title': title,
            'url': link,
            'description': item.get('description', '')[:200],
            'source': '少数派',
            'section': 'sspai',
        })
    return results


def fetch_douban_news(limit=10):
    """获取豆瓣资讯"""
    # 豆瓣科技日志 RSS
    rss_url = "https://www.douban.com/feed/channel/tech"
    text = http_get_text(rss_url, timeout=10)
    if not text:
        return []
    
    items = _parse_rss_items(text, limit)
    results = []
    for item in items[:limit]:
        results.append({
            'title': item.get('title', ''),
            'url': item.get('link', ''),
            'description': item.get('description', '')[:200],
            'source': '豆瓣',
            'section': 'douban',
        })
    return results


def fetch_ithome(limit=15):
    """获取 IT之家 热门资讯"""
    # IT之家 RSS
    rss_url = "https://www.ithome.com/rss/"
    text = http_get_text(rss_url, timeout=15)
    if not text:
        return []
    
    items = _parse_rss_items(text, limit)
    results = []
    for item in items[:limit]:
        title = item.get('title', '')
        link = item.get('link', '')
        # 过滤非技术内容
        results.append({
            'title': title,
            'url': link,
            'description': item.get('description', '')[:200],
            'source': 'IT之家',
            'section': 'ithome',
        })
    return results


def _parse_rss_items(xml_text, limit=None):
    """解析 RSS XML，提取 item 列表"""
    items = []
    item_blocks = re.findall(r'<item>(.*?)</item>', xml_text, re.DOTALL)
    for block in item_blocks:
        item = {}
        title_m = re.search(r'<title><!\[CDATA\[(.*?)\]\]></title>|<title>(.*?)</title>', block)
        link_m = re.search(r'<link>(.*?)</link>', block)
        desc_m = re.search(r'<description><!\[CDATA\[(.*?)\]\]></description>|<description>(.*?)</description>', block)
        date_m = re.search(r'<pubDate>(.*?)</pubDate>', block)
        
        if title_m:
            item['title'] = _unescape((title_m.group(1) or title_m.group(2) or '').strip())
        if link_m:
            item['link'] = link_m.group(1).strip()
        if desc_m:
            raw_desc = (desc_m.group(1) or desc_m.group(2) or '').strip()
            # 去除 HTML 标签
            item['description'] = re.sub(r'<[^>]+>', '', raw_desc)[:200]
        if date_m:
            item['pubDate'] = date_m.group(1).strip()
        if item.get('title'):
            items.append(item)
        if limit and len(items) >= limit:
            break
    return items


def _unescape(text):
    """HTML 实体解码"""
    text = text.replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>')
    text = text.replace('&quot;', '"').replace('&#39;', "'").replace('&nbsp;', ' ')
    text = re.sub(r'&#(\d+);', lambda m: chr(int(m.group(1))), text)
    return text


if __name__ == '__main__':
    kr = fetch_36kr(5)
    print(f"36kr: {len(kr)} items")
    for item in kr[:2]:
        print(f"  - {item['title'][:60]}")
