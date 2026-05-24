#!/usr/bin/env python3
"""
fetch_app_analytics.py — App Store / Google Play 数据分析
数据源：iTunes Search API（免费、JSON、国内可访问）
用途：App Store 趋势分析、独立开发者机会发现

主要函数：
- fetch_app_charts()         分类榜单 Top
- fetch_indie_apps()         独立开发者 App（真实小团队）
- fetch_new_ai_apps()        最新 AI 应用
- fetch_app_opportunities()  App 机会分析
"""
import json
import urllib.request
import urllib.parse
import time
from datetime import datetime


ITUNES_HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
    'Accept': 'application/json',
    'Accept-Language': 'zh-CN,zh;q=0.9',
}

BIG_DEV_PATTERNS = [
    'apple', 'google', 'microsoft', 'tencent', 'alibaba', 'bytedance',
    'baidu', 'netease', 'meituan', 'didi', 'xiaomi', 'huawei', 'oppo',
    'vivo', 'samsung', 'facebook', 'meta', 'amazon', 'twitter', 'x corp',
    'wps', 'kingsoft', 'sina', 'bilibili', 'douyin', 'kuaishou',
    'shenzhen', 'beijing', 'shanghai', 'hangzhou',  # 公司名含城市名的可能是大厂
]


def _get(url, timeout=15):
    try:
        req = urllib.request.Request(url, headers=ITUNES_HEADERS)
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode('utf-8'))
    except Exception:
        return None


def search_apps(term, country='cn', limit=20):
    """搜索 App"""
    q = urllib.parse.quote(term)
    url = f"https://itunes.apple.com/search?term={q}&entity=software&country={country}&limit={limit}"
    data = _get(url)
    if not data:
        return []
    results = []
    for app in data.get('results', []):
        results.append({
            'name': app.get('trackName', ''),
            'developer': app.get('artistName', ''),
            'bundle_id': app.get('bundleId', ''),
            'url': app.get('trackViewUrl', ''),
            'rating': round(app.get('averageUserRating', 0), 2),
            'rating_count': app.get('userRatingCount', 0),
            'price': app.get('price', 0),
            'currency': app.get('currency', ''),
            'category': app.get('primaryGenreName', ''),
            'version': app.get('version', ''),
            'release_date': app.get('releaseDate', '')[:10] if app.get('releaseDate') else '',
            'description': app.get('description', '')[:200],
            'source': 'App Store',
            'country': country.upper(),
            'section': 'appstore',
        })
    return results


def _is_indie(developer_name):
    """判断是否为疑似大厂开发者"""
    if not developer_name:
        return True  # 未知默认当作独立
    dev_lower = developer_name.lower()
    return not any(p in dev_lower for p in BIG_DEV_PATTERNS)


def fetch_app_charts(country='cn', limit=30):
    """获取多个分类榜单"""
    # 重点关注独立开发者可切入的分类
    categories = {
        'productivity': '6001',
        'utilities': '6002',
        'finance': '6015',
        'health': '6013',
        'education': '6017',
        'entertainment': '6018',
        'photo': '6008',
        'social': '6005',
        'shopping': '6024',
        'news': '6009',
    }
    
    results = []
    for cat_name, cat_id in categories.items():
        url = f"https://itunes.apple.com/{country}/rss/topfreeapplications/limit={limit}/genre={cat_id}/json"
        data = _get(url)
        if not data:
            continue
        entries = data.get('feed', {}).get('entry', [])
        if isinstance(entries, dict):
            entries = [entries]
        for rank, e in enumerate(entries[:10], 1):
            name = _get_label(e.get('im:name'))
            artist = _get_label(e.get('im:artist'))
            link = e.get('link', {}).get('attributes', {}).get('href', '') if isinstance(e.get('link'), dict) else ''
            price_attrs = e.get('im:price', {}).get('attributes', {}) if isinstance(e.get('im:price'), dict) else {}
            price = float(price_attrs.get('amount', 0))
            cat = e.get('category', {}).get('attributes', {}).get('label', '') if isinstance(e.get('category'), dict) else cat_name
            
            results.append({
                'name': name,
                'developer': artist,
                'url': link,
                'rank': rank,
                'category': cat,
                'price': price,
                'is_indie': _is_indie(artist),
                'source': 'App Store Top',
                'country': country.upper(),
                'section': 'appstore_charts',
            })
        time.sleep(0.3)
    return results


def _get_label(field):
    return field.get('label', '') if isinstance(field, dict) else str(field) if field else ''


def fetch_indie_apps(country='cn', limit=30):
    """
    搜索独立开发者可切入赛道的高质量 App。
    策略：搜索特定关键词，过滤大厂，按评分质量排序。
    """
    keywords = [
        'pomodoro', 'focus timer', 'habit tracker', 'todo list',
        'expense tracker', 'budget', 'money manager',
        'password', '2fa', 'vpn', 'security',
        'pdf reader', 'scanner', 'text recognition',
        'ai chat', 'ai assistant', 'chatbot',
        'code editor', 'ssh', 'developer',
        'whiteboard', 'mind map', 'note',
        'translator', 'language learning',
        'sleep tracker', 'meditation',
        'recipe', 'food diary', 'workout',
        'mood tracker', 'journal', 'diary',
    ]
    
    results = []
    for kw in keywords:
        apps = search_apps(kw, country=country, limit=15)
        results.extend(apps)
        time.sleep(0.3)
    
    # 过滤：必须是独立开发者，评论数 500-50000（太少了没验证，太多了红海）
    indie = [a for a in results
             if a.get('rating_count', 0) >= 200
             and a.get('rating_count', 0) <= 100000
             and _is_indie(a.get('developer', ''))]
    
    # 去重
    seen = set()
    deduped = []
    for a in indie:
        bid = a.get('bundle_id', '')
        if bid and bid not in seen:
            seen.add(bid)
            deduped.append(a)
    
    # 综合评分 = 评分 * log(评论数)，平衡质量和知名度
    scored = []
    for a in deduped:
        import math
        score = a.get('rating', 0) * (math.log1p(a.get('rating_count', 0)) + 1)
        scored.append((score, a))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [a for _, a in scored[:limit]]


def fetch_new_ai_apps(country='cn', limit=25):
    """搜索最新/最热 AI 应用"""
    keywords = [
        'deepseek', 'claude', 'chatgpt', 'gemini',
        'AI agent', 'AI workflow', 'AI automation',
        'AI video', 'AI voice', 'AI music generator',
        'local LLM', 'private AI', 'offline AI',
        'AI image generator', 'AI photo editor',
        'AI writing', 'AI translator',
    ]
    
    results = []
    for kw in keywords:
        apps = search_apps(kw, country=country, limit=8)
        results.extend(apps)
        time.sleep(0.3)
    
    # 去重
    seen = set()
    deduped = []
    for a in results:
        bid = a.get('bundle_id', '')
        if bid and bid not in seen:
            seen.add(bid)
            deduped.append(a)
    
    # 按评论数排序
    deduped.sort(key=lambda x: x.get('rating_count', 0), reverse=True)
    return deduped[:limit]


def fetch_app_opportunities(country='cn', limit=20):
    """
    分析 App Store 独立开发者机会。
    通过对比榜单霸榜应用和独立 App 差距，找到需求未被满足的地方。
    """
    # 搜索"竞品缺德"类关键词
    pain_keywords = [
        'replacement for', 'alternative to', 'better than',
        'too expensive', 'no android', 'no sync', 'no widgets',
        'clipboard manager', 'text expander', 'auto fill',
        'git client', 'sqlite viewer', 'json viewer',
        'markdown editor', 'latex editor',
        'habit building', 'mood journal', 'sleep analysis',
        'expense split', 'invoice', 'receipt scan',
        'plant identification', 'pet care', 'fitness plan',
    ]
    
    results = []
    for kw in pain_keywords:
        apps = search_apps(kw, country=country, limit=8)
        results.extend(apps)
        time.sleep(0.3)
    
    # 过滤独立开发者且评分不太高（评分太高说明现有方案已经很好）
    opp = [a for a in results
           if a.get('rating_count', 0) >= 100
           and a.get('rating', 0) < 4.6  # 评分不太高 = 有改进空间 = 机会
           and _is_indie(a.get('developer', ''))]
    
    seen = set()
    deduped = []
    for a in opp:
        bid = a.get('bundle_id', '')
        if bid and bid not in seen:
            seen.add(bid)
            deduped.append(a)
    deduped.sort(key=lambda x: x.get('rating_count', 0), reverse=True)
    return deduped[:limit]


if __name__ == '__main__':
    import math
    
    print("=== 独立开发者赛道 App 分析 ===")
    apps = fetch_indie_apps('cn', 15)
    print(f"找到 {len(apps)} 个独立开发者 App（过滤大厂后）\n")
    for a in apps[:8]:
        print(f"[{a['rating']}Star | {a['rating_count']}评价] {a['name']}")
        print(f"  开发者: {a['developer']} | 分类: {a['category']}")
        price_str = '免费' if a['price'] == 0 else f'Price{a["price"]}'
        print(f"  价格: {price_str} | 版本: {a['version']}")
        desc = a.get('description', '')[:80]
        if desc:
            print(f"  描述: {desc}")
        print()
    
    print("=== AI App 热门 ===")
    ai = fetch_new_ai_apps('cn', 10)
    for a in ai[:5]:
        is_indie = '独立' if _is_indie(a['developer']) else '大厂'
        print(f"[{a['rating']}Star | {a['rating_count']}评价 | {is_indie}] {a['name']}")
        print(f"  开发者: {a['developer']} | 分类: {a['category']}")
