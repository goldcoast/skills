#!/usr/bin/env python3
"""
小程序 API 兼容性检查工具

能力：扫描代码，识别使用了小程序不支持或受限的 API

用法：
    python check_compat.py ./src
    python check_compat.py ./src --json

输出：
    - 每个问题包含：文件、位置、问题代码、边界类型、事实说明
    - 不提供"建议做法"，只提供事实，让模型自主推理
"""

import os
import re
import json
import argparse
from pathlib import Path
from dataclasses import dataclass
from enum import Enum


class Boundary(Enum):
    RUNTIME = "运行环境边界"
    NETWORK = "网络通信边界"
    STORAGE = "存储边界"
    UI = "UI与渲染边界"
    DEVICE = "设备能力边界"
    INTEGRATION = "第三方集成边界"


@dataclass
class Issue:
    file: str
    line: int
    code: str
    boundary: str
    fact: str  # 硬技术事实，不含建议


# ============================================
# 规则：代码模式 → 边界 → 事实
# ============================================

RULES = [
    # 运行环境
    (r'\bdocument\.', Boundary.RUNTIME, 'document 对象不存在，小程序无 DOM'),
    (r'\bwindow\.', Boundary.RUNTIME, 'window 对象不存在，使用 Taro.getSystemInfoSync'),
    (r'\blocalStorage\b', Boundary.STORAGE, 'localStorage 不支持，单个 key 最大 1MB，总上限 10MB'),
    (r'\bsessionStorage\b', Boundary.STORAGE, 'sessionStorage 不支持，使用 Taro.setStorage'),
    (r'\binnerHTML\b', Boundary.UI, 'innerHTML 不支持，使用 RichText 组件'),
    (r'\bouterHTML\b', Boundary.UI, 'outerHTML 不支持'),
    (r'\bcreateElement\(', Boundary.RUNTIME, 'document.createElement 不支持，使用组件'),
    (r'\bgetElementById\(', Boundary.UI, 'getElementById 不支持，使用 Taro.createSelectorQuery'),
    (r'\bquerySelector', Boundary.UI, 'querySelector 不支持，使用 Taro.createSelectorQuery'),
    (r'\baddEventListener\b', Boundary.RUNTIME, 'addEventListener 不支持，使用组件事件绑定'),
    (r'\bremoveEventListener\b', Boundary.RUNTIME, 'removeEventListener 不支持'),
    (r'\bsetInterval\b', Boundary.RUNTIME, 'setInterval 切后台会被挂起（约5分钟）'),
    (r'\bfetch\(', Boundary.NETWORK, 'fetch 不支持，使用 Taro.request'),
    (r'\bXMLHttpRequest\b', Boundary.NETWORK, 'XMLHttpRequest 不支持，使用 Taro.request'),
    (r'\bWebSocket\b', Boundary.NETWORK, 'WebSocket 最多 5 个并发连接，切后台会断开'),
    (r'\bhistory\.', Boundary.RUNTIME, 'history API 不支持，使用 Taro.navigateTo'),
    (r'\blocation\.href\b', Boundary.RUNTIME, 'location.href 不支持，使用 Taro.navigateTo'),
    (r'\bindexedDB\b', Boundary.STORAGE, 'IndexedDB 不支持，使用云数据库或 Taro.setStorage'),
    (r'\bService\w*Worker\b', Boundary.RUNTIME, 'Service Worker 不支持'),
    (r'\bnew Worker\(', Boundary.RUNTIME, 'Web Worker 支持有限，无 SharedArrayBuffer'),
    
    # Taro 特有
    (r'\bwx\.', Boundary.INTEGRATION, '直接使用 wx API，跨端时需改为 Taro API'),
    (r'\bthis\.data\.\w+\s*=(?!=)', Boundary.RUNTIME, '直接修改 this.data 不会触发视图更新'),
    (r'dangerouslySetInnerHTML', Boundary.UI, 'dangerouslySetInnerHTML 不支持，使用 RichText'),
    
    # 第三方集成
    (r'支付宝支付|alipay', Boundary.INTEGRATION, '小程序只能使用微信支付'),
    (r'stripe', Boundary.INTEGRATION, '小程序不能集成 Stripe，只能使用微信支付'),
]


def scan_file(file_path: Path) -> list[Issue]:
    """扫描单个文件"""
    issues = []
    
    if file_path.suffix not in ('.js', '.jsx', '.ts', '.tsx'):
        return issues
    
    try:
        content = file_path.read_text(encoding='utf-8')
    except Exception:
        return issues
    
    for pattern, boundary, fact in RULES:
        for match in re.finditer(pattern, content, re.IGNORECASE):
            line = content[:match.start()].count('\n') + 1
            issues.append(Issue(
                file=str(file_path),
                line=line,
                code=match.group(0),
                boundary=boundary.value,
                fact=fact,
            ))
    
    return issues


def scan_directory(directory: Path) -> list[Issue]:
    """扫描目录"""
    issues = []
    exclude = {'node_modules', 'dist', '.git', '__tests__', 'coverage'}
    
    for root, dirs, files in os.walk(directory):
        dirs[:] = [d for d in dirs if d not in exclude]
        for file in files:
            issues.extend(scan_file(Path(root) / file))
    
    return issues


def main():
    parser = argparse.ArgumentParser(description='小程序 API 兼容性检查')
    parser.add_argument('path', help='扫描路径')
    parser.add_argument('--json', action='store_true', help='JSON 输出')
    args = parser.parse_args()
    
    path = Path(args.path)
    if not path.exists():
        print(f"路径不存在: {path}")
        return 1
    
    issues = scan_file(path) if path.is_file() else scan_directory(path)
    
    if args.json:
        print(json.dumps([vars(i) for i in issues], ensure_ascii=False, indent=2))
    else:
        if not issues:
            print("✅ 未发现兼容性问题")
            return 0
        
        # 按边界分组
        by_boundary = {}
        for i in issues:
            by_boundary.setdefault(i.boundary, []).append(i)
        
        print(f"发现 {len(issues)} 个潜在问题\n")
        for boundary, items in by_boundary.items():
            print(f"【{boundary}】{len(items)} 个")
            for i in items[:5]:  # 每类最多显示 5 个
                print(f"  {i.file}:{i.line} - {i.code}")
                print(f"    事实：{i.fact}")
            if len(items) > 5:
                print(f"  ... 还有 {len(items) - 5} 个")
            print()
    
    return 0


if __name__ == '__main__':
    exit(main())
