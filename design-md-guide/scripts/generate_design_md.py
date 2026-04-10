#!/usr/bin/env python3
"""
generate_design_md.py
根据产品描述自动生成 DESIGN.md 文件

用法:
  python3 generate_design_md.py "你的产品描述" [--output DESIGN.md]

示例:
  python3 generate_design_md.py "一个面向设计师的协作白板工具，深色主题" --output my-project/DESIGN.md
  python3 generate_design_md.py "团队知识库，温暖简约风格" --output DESIGN.md
"""

import sys
import re
import argparse
from pathlib import Path

# ── 关键词匹配规则 ──────────────────────────────────────────────────────────

STYLE_PATTERNS = {
    "dark": {
        "background": "#0D0D0D",
        "surface": "#1A1A1A",
        "text_primary": "#FFFFFF",
        "text_secondary": "#888888",
        "border": "#2A2A2A",
    },
    "light": {
        "background": "#FFFFFF",
        "surface": "#F7F8FA",
        "text_primary": "#111827",
        "text_secondary": "#6B7280",
        "border": "#E5E7EB",
    },
    "warm": {
        "background": "#F7F6F3",
        "surface": "#EFECE6",
        "text_primary": "#37352F",
        "border": "#E9E9E7",
    },
    "minimal": {
        "radius": "0–4px",
        "shadow": "none",
        "radius_badge": "4px",
    },
    "soft": {
        "radius": "6–12px",
        "shadow": "0 2px 8px rgba(0,0,0,0.08)",
        "radius_badge": "8px",
    },
    "rounded": {
        "radius": "12–16px",
        "shadow": "0 4px 16px rgba(0,0,0,0.12)",
        "radius_badge": "9999px",
    },
}

ACCENT_PATTERNS = {
    "purple": ("#635BFF", "Linear/Vercel"),
    "blue": ("#1D4AFF", "PostHog"),
    "green": ("#3ECF8E", "Supabase"),
    "orange": ("#FF4A00", "Zapier"),
    "red": ("#E44D26", "ElevenLabs"),
    "teal": ("#14B8A6", "Miro"),
    "yellow": ("#F9BD2B", "PostHog"),
    "pink": ("#EC4899", "Figma"),
}

SCENE_PATTERNS = {
    "笔记|文档|知识库|wiki": "Notion",
    "项目管理|看板|task|issue": "Linear",
    "支付|金融|财务|银行": "Stripe",
    "开发者|api|terminal|code": "Supabase/Resend",
    "ai|llm|gpt|chatbot": "Cursor/ElevenLabs",
    "数据分析|仪表盘|analytics": "PostHog",
    "设计|figma|白板|miro": "Figma",
    "文档|api.*doc|技术文档": "Mintlify",
    "前端|部署|vercel|hosting": "Vercel",
    "自动化|zapier|workflow": "Zapier",
    "邮件|email|resend": "Resend",
    "视频|media|runway": "ElevenLabs",
}

# ── 检测逻辑 ────────────────────────────────────────────────────────────────

def detect_style(text: str) -> dict:
    """从描述中检测配色方案"""
    text_lower = text.lower()
    result = {}

    # 背景风格
    if any(k in text_lower for k in ["dark", "暗黑", "深色", "夜间"]):
        result.update(STYLE_PATTERNS["dark"])
    elif any(k in text_lower for k in ["warm", "温暖", "暖色"]):
        result.update(STYLE_PATTERNS["light"])
        result.update(STYLE_PATTERNS["warm"])
    else:
        result.update(STYLE_PATTERNS["light"])

    # 圆角/阴影
    if any(k in text_lower for k in ["minimal", "极简", "工程", "精密"]):
        result.update(STYLE_PATTERNS["minimal"])
    elif any(k in text_lower for k in ["rounded", "友好", "亲切", "playful"]):
        result.update(STYLE_PATTERNS["rounded"])
    else:
        result.update(STYLE_PATTERNS["soft"])

    return result


def detect_accent(text: str) -> tuple:
    """从描述中检测主色调"""
    text_lower = text.lower()
    for keyword, (color, ref) in ACCENT_PATTERNS.items():
        if keyword in text_lower:
            return color, ref
    return "#635BFF", "default (Stripe-like purple)"


def detect_scene(text: str) -> str:
    """从描述中检测适用场景"""
    text_lower = text.lower()
    for pattern, ref in SCENE_PATTERNS.items():
        if re.search(pattern, text_lower):
            return ref
    return "general SaaS"


def detect_font(text: str) -> dict:
    """从描述中检测字体偏好"""
    text_lower = text.lower()
    if "等宽" in text_lower or "terminal" in text_lower or "开发者" in text_lower:
        return {
            "primary": "Inter / system-ui",
            "mono": "JetBrains Mono / Fira Code",
        }
    elif "衬线" in text_lower or "编辑" in text_lower or "笔记" in text_lower:
        return {
            "primary": "Georgia / Noto Serif SC / system-ui",
            "mono": "JetBrains Mono",
        }
    else:
        return {
            "primary": "Inter / -apple-system / Noto Sans SC",
            "mono": "JetBrains Mono / Fira Code",
        }


# ── 模板渲染 ────────────────────────────────────────────────────────────────

def generate(text: str) -> str:
    style = detect_style(text)
    accent, accent_ref = detect_accent(text)
    scene = detect_scene(text)

    # hover 颜色：主色加深 10%
    accent_hover = adjust_color(accent, -20)
    bg = style.get("background", "#FFFFFF")
    is_dark = bg.startswith("#0") or bg == "#000000" or "#111" in bg or "#1A1" in bg

    font = detect_font(text)

    return f"""# [产品名] Design System

> 基于描述自动生成的设计系统: "{text}"
> 参考风格: {scene} · 主色参考: {accent_ref}

## 品牌定位

[简要描述产品调性和目标用户，1-2句话]

## 色彩系统

```yaml
Primary:        {accent}
Primary Hover:   {accent_hover}

Background:     {style.get('background', '#...')}
Surface:        {style.get('surface', '#...')}
Border:         {style.get('border', '#...')}

Text Primary:   {style.get('text_primary', '#...')}
Text Secondary: {style.get('text_secondary', '#...')}
Text Muted:     {style.get('text_muted', '#...')}

Success:        #22C55E
Warning:        #FBBF24
Error:          #EF4444
```

{'## 暗色模式\n如产品需要暗色模式：\n- Background → #0D0D0D\n- Surface → #111111\n- Text Primary → #FFFFFF' if not is_dark else ''}

## 字体系统

- 主字体: {font['primary']}
- 等宽字体: {font['mono']}
- 字重: 400–600
- 字号层级: 12/14/16/18/20/24/32/48px
- 行高: 1.4–1.6（正文）/ 1.2–1.3（标题）

## 间距系统

基础单位: 4px
间距: 4 / 8 / 12 / 16 / 24 / 32 / 48 / 64px

## 圆角

- 小组件（按钮/输入框）: {style.get('radius', '6px')}
- 卡片: {style.get('radius', '8px')}
- 模态框: 12px
- Avatar/Pill: {style.get('radius_badge', '9999px')}

## 阴影

{style.get('shadow', '0 2px 8px rgba(0,0,0,0.08)')}

## 动效

- 过渡时长: 150–200ms
- 缓动函数: ease-out
- Hover: transform / opacity / color 组合
- 禁止过长动画 (>400ms) 和花哨弹跳

## 图标

- 推荐库: Lucide（默认）/ Heroicons
- 尺寸: 16 / 20 / 24px
- 描边: 1.5–2px
- 颜色: 继承文字色

## 组件规范

### 按钮

```css
/* Primary */
background: {accent};
color: #FFFFFF;
height: 36px;
padding: 0 16px;
border-radius: {style.get('radius', '6px')};
border: none;
transition: all 150ms ease-out;

/* Hover */
background: {accent_hover};

/* Secondary */
background: transparent;
color: {accent};
border: 1px solid {accent};

/* Ghost */
background: transparent;
color: inherit;
border: none;
/* hover: background rgba(0,0,0,0.05) */
```

### 输入框

```css
height: 36–40px;
border: 1px solid {style.get('border', '#...')};
border-radius: {style.get('radius', '6px')};
padding: 0 12px;
transition: border-color 150ms ease-out;

/* Focus */
border-color: {accent};
box-shadow: 0 0 0 2px {accent}33; /* 20% opacity */
```

### 卡片

```css
background: {style.get('surface', '#...')};
border: 1px solid {style.get('border', '#...')};
border-radius: {style.get('radius', '8px')};
padding: 16–24px;
box-shadow: {style.get('shadow', 'none')};
```

## 布局

- 桌面 Grid: 12列，gap 24px
- 移动端: 单列，边距 16px
- 最大内容宽度: 1200px

---

*此文件由 design-md-guide skill 自动生成，参考 {accent_ref} 风格。*
*根据实际产品需求调整参数。*
"""


def adjust_color(hex_color: str, percent: int) -> str:
    """将 HEX 颜色加深或变淡"""
    hex_color = hex_color.lstrip('#')
    if len(hex_color) != 6:
        return hex_color
    r = max(0, min(255, int(hex_color[0:2], 16) + percent))
    g = max(0, min(255, int(hex_color[2:4], 16) + percent))
    b = max(0, min(255, int(hex_color[4:6], 16) + percent))
    return f"#{r:02X}{g:02X}{b:02X}"


# ── CLI 入口 ────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="从产品描述生成 DESIGN.md"
    )
    parser.add_argument(
        "description",
        nargs="?",
        default="",
        help="产品描述，如：'一个 AI 代码助手的深色主题界面'"
    )
    parser.add_argument(
        "--output", "-o",
        default="DESIGN.md",
        help="输出文件路径（默认: DESIGN.md）"
    )

    args = parser.parse_args()

    if not args.description:
        print("请提供产品描述，例如：")
        print("  python3 generate_design_md.py '一个 AI 代码助手的深色主题界面'")
        sys.exit(1)

    result = generate(args.description)

    Path(args.output).write_text(result, encoding="utf-8")
    print(f"✅ DESIGN.md 已生成: {args.output}")


if __name__ == "__main__":
    main()
