#!/usr/bin/env python3
"""
fetcher.py — 共享 HTTP 请求基础模块（纯 stdlib）
所有采集脚本共用此模块。
"""
import json
import urllib.request
import urllib.error
import time


DEFAULT_HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36',
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
}


def http_get_json(url, headers=None, timeout=15):
    """GET JSON，自动处理 UTF-8 编码。返回 dict 或 None。"""
    h = dict(DEFAULT_HEADERS)
    if headers:
        h.update(headers)
    try:
        req = urllib.request.Request(url, headers=h)
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read()
            # 尝试 UTF-8，失败则忽略错误
            try:
                text = raw.decode('utf-8')
            except UnicodeDecodeError:
                text = raw.decode('utf-8', errors='replace')
            return json.loads(text)
    except Exception as e:
        print(f"[fetcher] GET {url} → {e}", file=__import__('sys').stderr)
        return None


def http_get_text(url, headers=None, timeout=15):
    """GET 纯文本，返回 str 或 None。"""
    h = dict(DEFAULT_HEADERS)
    if headers:
        h.update(headers)
    try:
        req = urllib.request.Request(url, headers=h)
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read()
            try:
                return raw.decode('utf-8')
            except UnicodeDecodeError:
                return raw.decode('utf-8', errors='replace')
    except Exception as e:
        print(f"[fetcher] GET {url} → {e}", file=__import__('sys').stderr)
        return None


def rate_limit(calls_per_second=3):
    """简单速率限制装饰器工厂。"""
    min_interval = 1.0 / calls_per_second
    _last_call = [0.0]
    def decorator(func):
        def wrapper(*args, **kwargs):
            elapsed = time.time() - _last_call[0]
            if elapsed < min_interval:
                time.sleep(min_interval - elapsed)
            _last_call[0] = time.time()
            return func(*args, **kwargs)
        return wrapper
    return decorator
