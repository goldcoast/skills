#!/usr/bin/env python3
"""
generate_report.py — 生成 BuilderPulse 风格日报
接收原始 JSON 数据，通过 LLM 分析生成结构化日报。
优先使用本地 QClaw 代理（http://127.0.0.1:19000/proxy/llm）。
"""
import json
import sys
import os
import argparse
import urllib.request
import urllib.error
from datetime import datetime

DEFAULT_MODEL = "qclaw/modelroute"
DEFAULT_TEMP = 0.4


SYSTEM_PROMPT = """你是一位资深独立开发者日报《BuilderPulse Daily》的编辑记者。
你的任务是分析当天的多源数据，生成一份面向中国独立开发者的中文日报。

## 报告结构（严格按此格式输出 Markdown）

```markdown
# BuilderPulse Daily — {date}

> **今日三大信号：**
> 1. [信号1：一句话概括最重要的事件]
> 2. [信号2：第二重要的事件]
> 3. [信号3：第三重要的事件]

---

## 一、发现机会

### 🔥 本周独立开发者产品发布

[3-5条。按格式：产品名 + 一句话描述 + 链接 + 热度数据]
- **[产品名](URL)** — 简述这是什么，为什么值得关注。（HN X👍 / GitHub ⭐X）

### 📊 GitHub 热门开源项目

[本周 GitHub 趋势中值得关注的开源项目，每个注明 Star 数和语言]
- [**owner/repo**](URL) — 描述。（⭐X颗 star，Lang）

### 💡 科技圈/开发者圈热点

[来自 36氪 等中文科技媒体的重要新闻，每条加一行洞察]
- **[标题](URL)** — [一句话摘要] [Insight: 为什么重要/对独立开发者意味着什么]

### 😤 开发者社区热议（痛点即机会）

[来自 Hacker News / 社区的讨论，识别开发者痛点]
- [话题描述]（HN X👍）

### 📱 App Store 独立开发者机会

[从独立开发者赛道 App 数据中，分析哪些赛道竞争少、评分高、有真实用户]
重点分析：
- 高评分（4.5星以上）+ 中等评论数（1000-50000）= 需求真实但竞争不激烈
- 低评分高评论 = 现有方案不够好 = 改进机会
- 独立 App vs 大厂 App 对比 = 找到大厂真空地带
- AI App 热门 = 当前需求最旺的 AI 应用形态
- 各类别独立开发者占比 = 哪些类别还是独立开发者的蓝海

格式：
- **[App名](URL)** — 开发者: X | 分类: Y | ⭐X星 | X评价 | ¥价格
- 💡 **洞察**：为什么这个数据值得关注/借鉴/警惕

---

## 二、技术选型

### 🏭 本周闭源/降级事件（替代机会）

[本周闭源、关闭服务、取消功能的公司和产品 → 替代机会]
- **[产品名](URL)** — [发生了什么，替代方案或机会是什么]（HN X👍）

### 📦 本周增长最快的开发者工具

[GitHub 趋势中最热门的开发者工具，注明 Star 数]
- [**工具名**](URL) — [描述]（⭐X颗 star）

---

## 三、今日行动建议

### 💡 如果你有 2 小时：今天可以做什么？

[从今日数据中提炼出1-2个"2小时可完成"的小项目想法]
1. **[项目方向]**：基于[某数据/痛点/趋势]，[具体做什么]
2. **[项目方向]**：基于[某数据/趋势]，[具体做什么]
```

## 要求

1. **语言**：全程中文（简体中文）
2. **深度分析**：每条新闻除了描述，必须包含你的洞察（为什么重要？对独立开发者意味着什么？）
3. **选择精华**：每个模块最多3-5条，选择真正有价值的，不要罗列所有数据
4. **三思而后写**：
   - 这个信息能帮开发者做什么？
   - 有什么具体的"2小时可构建"的机会？
   - 有什么被忽视的趋势或痛点？
5. **真实数据**：所有数字必须来自原始数据，不要捏造
6. **格式**：Markdown，严格按上述结构输出
7. **中文标点**：使用中文标点（，。：；？！""）
"""

USER_PROMPT_TEMPLATE = """## 原始数据（仅供分析，不要原文照抄）

以下是今日从各平台采集的原始数据。请分析这些数据，按报告结构生成日报。

### Hacker News Top Stories
```json
{hackernews_json}
```

### GitHub Trending
```json
{github_json}
```

### 中文科技资讯（36氪、IT之家）
```json
{chinese_json}
```

### App Store 独立开发者赛道 App（评论数200-10万，评分4星以上，过滤大厂）
```json
{appstore_indie_json}
```

### App Store AI 应用热门（DeepSeek/Claude/ChatGPT/Gemini 相关）
```json
{appstore_ai_json}
```

## 要求

1. 从 Hacker News 找出开发者最关注的热点（关注 AI、工具、开源、隐私相关）
2. 从 GitHub 找出有具体 Star 数的新兴开源项目
3. 从中文资讯找出对中国开发者有价值的机会
4. 每个模块后必须有 1 行 Insight
5. 最后提炼出 1-2 个"2小时可做"的具体项目建议
6. 所有数字必须来自上方数据，不要捏造
7. 全程中文 Markdown 输出
"""


def generate_report(raw_data, model=None, temperature=None):
    """
    调用 LLM API 生成日报。
    优先使用本地 QClaw 代理，其次使用环境变量 BP_LLM_* 配置。
    """
    import urllib.request, urllib.error

    model = model or os.environ.get('BP_LLM_MODEL', DEFAULT_MODEL)
    temperature = temperature or float(os.environ.get('BP_LLM_TEMP', DEFAULT_TEMP))

    # 优先：QClaw 本地代理（无需单独 API Key）
    qclaw_base = os.environ.get('QCLAW_LLM_BASE_URL', 'http://127.0.0.1:19000/proxy/llm')
    qclaw_key = os.environ.get('QCLAW_LLM_API_KEY', '')

    # 其次：用户显式配置
    user_base = os.environ.get('BP_LLM_API_BASE', '')
    user_key = os.environ.get('BP_LLM_API_KEY', '')

    if user_base and user_key:
        api_base, api_key = user_base, user_key
    else:
        api_base, api_key = qclaw_base, qclaw_key

    # 获取各源数据
    data = raw_data.get('data', {})
    def safe_json(d):
        if not d:
            return '[]'
        return json.dumps(d, ensure_ascii=False)[:6000]

    # 构建 User Prompt
    user_prompt = USER_PROMPT_TEMPLATE.format(
        hackernews_json=safe_json(data.get('hackernews', [])),
        github_json=safe_json(data.get('github', [])),
        chinese_json=safe_json(data.get('chinese_news', [])),
        appstore_indie_json=safe_json(data.get('appstore_indie', [])),
        appstore_ai_json=safe_json(data.get('appstore_ai', [])),
    )

    system_prompt = SYSTEM_PROMPT.replace('{date}', datetime.now().strftime('%Y 年 %m 月 %d 日'))

    # 检测 API 类型
    if 'claude' in model.lower() or 'anthropic' in api_base.lower():
        return _call_anthropic(model, api_base, api_key, system_prompt, user_prompt, temperature)
    else:
        return _call_openai_compat(model, api_base, api_key, system_prompt, user_prompt, temperature)


def _call_openai_compat(model, api_base, api_key, system_prompt, user_prompt, temperature):
    """调用 OpenAI 兼容 API"""
    if not api_base:
        return None, "错误：未设置 LLM API 地址（QCLAW_LLM_BASE_URL 或 BP_LLM_API_BASE）"

    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": temperature,
        "max_tokens": 4000,
    }

    req = urllib.request.Request(
        f"{api_base.rstrip('/')}/chat/completions",
        data=json.dumps(payload).encode('utf-8'),
        headers={
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {api_key}',
        },
        method='POST',
    )

    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            result = json.loads(resp.read().decode('utf-8'))
        content = result['choices'][0]['message']['content']
        return content, None
    except urllib.error.HTTPError as e:
        error_body = e.read().decode('utf-8', errors='replace')
        return None, f"API 错误 ({e.code})：{error_body[:500]}"
    except Exception as e:
        return None, f"请求失败：{e}"


def _call_anthropic(model, api_base, api_key, system_prompt, user_prompt, temperature):
    """调用 Anthropic Claude API"""
    if not api_key:
        return None, "错误：未设置 BP_LLM_API_KEY 环境变量"
    
    api_base = api_base or 'https://api.anthropic.com'

    payload = {
        "model": model,
        "system": system_prompt,
        "messages": [{"role": "user", "content": user_prompt}],
        "temperature": temperature,
        "max_tokens": 4000,
    }

    req = urllib.request.Request(
        f"{api_base.rstrip('/')}/v1/messages",
        data=json.dumps(payload).encode('utf-8'),
        headers={
            'Content-Type': 'application/json',
            'x-api-key': api_key,
            'anthropic-version': '2023-06-01',
        },
        method='POST',
    )

    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            result = json.loads(resp.read().decode('utf-8'))
        content = result['content'][0]['text']
        return content, None
    except urllib.error.HTTPError as e:
        error_body = e.read().decode('utf-8', errors='replace')
        return None, f"Claude API 错误 ({e.code})：{error_body[:500]}"
    except Exception as e:
        return None, f"请求失败：{e}"


def build_report_markdown(content, raw_data):
    """将 LLM 输出包装成完整 Markdown 格式"""
    date_str = datetime.now().strftime('%Y 年 %m 月 %d 日')
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M')

    errors = raw_data.get('errors', [])
    sources = raw_data.get('sources', {})
    fetched_at = raw_data.get('fetched_at', timestamp)

    errors_block = ""
    if errors:
        errors_block = "\n\n---\n\n**⚠️ 部分数据源获取失败：**\n" + "\n".join(f"- {e}" for e in errors)

    return f"""---
title: "BuilderPulse Daily — {date_str}"
date: {timestamp}
sources: {json.dumps(sources, ensure_ascii=False)}
fetched_at: "{fetched_at}"
---

# BuilderPulse Daily — {date_str}

> **收录数据源**：{', '.join(f'{k}({v}条)' for k, v in sources.items() if v > 0)}
> **数据获取时间**：{fetched_at}

{content}

---

*本报告由 BuilderPulse Daily Skill 自动生成。*
*数据来源：Hacker News · GitHub · 36氪 · IT之家 · 微博热搜 · 百度热搜 · 知乎*{errors_block}
"""


def main():
    parser = argparse.ArgumentParser(description='BuilderPulse — Generate Daily Report')
    parser.add_argument('json_file', nargs='?', help='Raw data JSON file (from fetch_all.py)')
    parser.add_argument('--data-dir', default='reports', help='reports directory')
    parser.add_argument('--out', '-o', help='Output Markdown file')
    parser.add_argument('--model', help='LLM model')
    parser.add_argument('--no-save', action='store_true', help='Print to stdout only')
    args = parser.parse_args()

    # 加载数据
    if args.json_file:
        json_path = args.json_file
    else:
        import glob
        today = datetime.now().strftime('%Y-%m-%d')
        pattern = os.path.join(args.data_dir, today, 'data_*.json')
        files = sorted(glob.glob(pattern), reverse=True)
        if not files:
            print("错误：未找到今日数据文件，请先运行 python3 fetch_all.py", file=sys.stderr)
            sys.exit(1)
        json_path = files[0]

    with open(json_path, encoding='utf-8') as f:
        raw_data = json.load(f)

    print(f"📊 数据加载完成：{json_path}")
    print(f"   来源：{raw_data.get('sources', {})}")

    # 生成报告
    print("\n🤖 正在生成日报（LLM 分析中，请稍候...）...")
    content, error = generate_report(raw_data, model=args.model)

    if error:
        print(f"\n❌ 生成失败：{error}", file=sys.stderr)
        print("\n💡 解决方案：")
        print("   1. QClaw LLM 代理可能未启动，请检查 QClaw Gateway 状态")
        print("   2. 或设置外部 API：")
        print("      export BP_LLM_API_BASE='https://api.siliconflow.cn/v1'")
        print("      export BP_LLM_API_KEY='your-key'")
        sys.exit(1)

    # 包装 Markdown
    report_md = build_report_markdown(content, raw_data)

    if args.no_save:
        print(report_md)
        return

    # 保存
    today_str = datetime.now().strftime('%Y-%m-%d')
    time_str = datetime.now().strftime('%H%M')

    if args.out:
        out_path = args.out
    else:
        out_dir = os.path.join(args.data_dir, today_str)
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, f'report_{time_str}.md')

    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(report_md)

    print(f"\n✅ 日报已生成：{out_path}")
    print("\n" + "="*60)
    print(report_md)


if __name__ == '__main__':
    main()
