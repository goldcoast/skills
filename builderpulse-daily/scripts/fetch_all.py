#!/usr/bin/env python3
"""
fetch_all.py — 并行采集所有数据源
用法: python3 fetch_all.py [--limit N] [--out DIR]
"""
import json
import sys
import os
import argparse
import concurrent.futures
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def fetch_all_sources(limit=15, timeout_per_source=30):
    """并行抓取所有数据源。返回 {source_name: [items]}"""
    sources = {
        'hackernews': _fetch_hackernews,
        'github': _fetch_github,
        'producthunt': _fetch_producthunt,
        'chinese_news': _fetch_chinese,
        'weibo_baidu': _fetch_weibo,
        'zhihu': _fetch_zhihu,
        'appstore_indie': _fetch_appstore_indie,
        'appstore_ai': _fetch_appstore_ai,
    }
    
    results = {}
    errors = []
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as executor:
        future_to_name = {
            executor.submit(source_fn, limit): name
            for name, source_fn in sources.items()
        }
        for future in concurrent.futures.as_completed(future_to_name, timeout=timeout_per_source * len(sources)):
            name = future_to_name[future]
            try:
                data = future.result()
                results[name] = data
                print(f"[✓] {name}: {len(data)} items")
            except Exception as e:
                results[name] = []
                errors.append(f"{name}: {e}")
                print(f"[✗] {name}: {e}", file=sys.stderr)
    
    return results, errors


def _fetch_hackernews(limit):
    import fetch_hackernews as m
    return m.fetch_hn_all(limit)


def _fetch_github(limit):
    import fetch_github_trending as m
    trending = m.fetch_github_trending(limit)
    recent = m.fetch_github_daily_stars(limit // 2)
    return trending + recent


def _fetch_producthunt(limit):
    import fetch_producthunt as m
    return m.fetch_producthunt_top(limit)


def _fetch_chinese(limit):
    import fetch_chinese_news as m
    kr = m.fetch_36kr(limit // 2)
    ithome = m.fetch_ithome(limit // 2)
    return kr + ithome


def _fetch_weibo(limit):
    import fetch_google_trends as m
    weibo = m.fetch_weibo_hot(limit // 2)
    baidu = m.fetch_baidu_trends(limit // 2)
    return weibo + baidu


def _fetch_zhihu(limit):
    import fetch_google_trends as m
    return m.fetch_zhihu_hot(limit)


def _fetch_appstore_indie(limit):
    import fetch_app_analytics as m
    return m.fetch_indie_apps('cn', limit)


def _fetch_appstore_ai(limit):
    import fetch_app_analytics as m
    return m.fetch_new_ai_apps('cn', limit)


def save_results(results, errors, outdir='reports'):
    """保存采集结果到 JSON"""
    today = datetime.now().strftime('%Y-%m-%d')
    os.makedirs(os.path.join(outdir, today), exist_ok=True)
    timestamp = datetime.now().strftime('%H%M')
    json_path = os.path.join(outdir, today, f'data_{timestamp}.json')
    
    payload = {
        'fetched_at': datetime.now().isoformat(),
        'errors': errors,
        'sources': {k: len(v) for k, v in results.items()},
        'data': results,
    }
    
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
    
    print(f"\n[✓] Raw data saved: {json_path}")
    return json_path


def main():
    parser = argparse.ArgumentParser(description='BuilderPulse Daily — Fetch All Sources')
    parser.add_argument('--limit', type=int, default=15, help='Items per source (default: 15)')
    parser.add_argument('--out', default='reports', help='Output directory')
    args = parser.parse_args()
    
    print(f"=== BuilderPulse Daily Fetch @ {datetime.now().strftime('%Y-%m-%d %H:%M')} ===\n")
    
    results, errors = fetch_all_sources(limit=args.limit)
    json_path = save_results(results, errors, outdir=args.out)
    
    total = sum(len(v) for v in results.values())
    print(f"\nTotal: {total} items from {len(results)} sources")
    return json_path


if __name__ == '__main__':
    main()
