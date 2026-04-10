---
name: design-md-guide
description: AI 软件设计指南技能。当用户需要为项目创建 DESIGN.md、为 AI 编程工具制定设计规范、参考真实产品设计系统（Linear/Vercel/Notion/Stripe 等）、或让 AI 生成匹配特定风格 UI 时使用。触发词：设计系统、DESIGN.md、设计规范、设计语言、参考 XX 的风格、像 XX 那样设计。
---

# Design MD Guide

AI 软件设计指南。将真实产品的设计系统知识注入 AI，让 AI 生成的 UI 精准匹配目标风格。

## 核心概念

**DESIGN.md** 是 Google Stitch 提出的设计系统文档格式——用纯文本 Markdown 描述设计规范，AI 编程工具可直接读取并生成匹配 UI。

两张文件各司其职：

| 文件 | 谁读它 | 定义什么 |
|------|--------|---------|
| **AGENTS.md** | 写代码的 AI | 怎么构建这个项目 |
| **DESIGN.md** | 做设计的 AI | 项目看起来什么样 |

AI 读取 DESIGN.md 后，可生成"像素级匹配"的 UI，不再需要反复调样式。

## DESIGN.md 标准结构

每个 DESIGN.md 应包含以下章节，按需增删：

```markdown
# [产品名] Design System

## 品牌定位
1-2 句话描述产品调性和目标用户。

## 色彩系统
### 主色
- Primary: #XXXXXX
- Primary Hover: #XXXXXX
### 强调色
- Accent: #XXXXXX
### 中性色
- Background: #XXXXXX / #XXXXXX (亮/暗)
- Surface: #XXXXXX
- Border: #XXXXXX
- Text Primary: #XXXXXX
- Text Secondary: #XXXXXX
- Text Muted: #XXXXXX

## 字体系统
- 主字体: [Font Name]
- 等宽字体: [Monospace Font]
- 字重范围: 300–700
- 字号层级: 12/14/16/20/24/32/48/64px
- 行高: 1.2–1.6（按场景）

## 间距系统
- 基础单位: 4px
- 间距层级: 4/8/12/16/24/32/48/64/96px
- 页面边距: 24/48/64px（响应式）

## 圆角
- 小组件: 4–6px
- 卡片/按钮: 8–12px
- 模态框/大面板: 12–16px
- 纯圆: 9999px（头像、pill）

## 阴影
- sm: 0 1px 2px rgba(0,0,0,0.05)
- md: 0 4px 6px rgba(0,0,0,0.07)
- lg: 0 10px 15px rgba(0,0,0,0.1)
- 无阴影（Linear/Vercel 风格）: 仅用边框或背景色区分

## 动效
- 过渡时长: 150ms / 200ms / 300ms
- 缓动函数: ease-out / ease-in-out / linear
- Hover: transform / opacity / color 组合
- 禁止: 过长的动画 (>500ms)、花哨的弹跳

## 图标
- 库: Lucide / Heroicons / Feather
- 尺寸: 16/20/24px
- 描边: 1.5–2px
- 颜色: 继承文字色或 accent

## 组件规范
### 按钮
- Primary: 实心主色背景，白色文字
- Secondary: 边框样式，主色描边
- Ghost: 无边框，仅 hover 背景
- 禁用态: opacity 0.5，cursor not-allowed
- 高度: 32/36/40px（按尺寸）

### 输入框
- 高度: 36–40px
- 边框: 1px solid border color
- Focus: 2px primary 外边框
- 圆角: 6–8px

### 卡片
- 背景: surface 色或白色
- 边框: 1px solid border 或无边框（用阴影区分）
- 圆角: 8–12px
- 内边距: 16–24px

## 布局
- 桌面 Grid: 12 列，gap 24px
- 移动端: 单列，边距 16px
- 最大内容宽度: 1200–1440px

## 暗色模式（如适用）
- Background: #0D0D0D / #111111
- Surface: #1A1A1A / #222222
- 文字色反转: Text Primary → #FFFFFF
```

## 快速上手：为一个项目写 DESIGN.md

**步骤 1：定调性**
先问自己：这个产品的核心感觉是什么？
- 专业、冷静 → 参考 Linear、Vercel
- 温暖、友好 → 参考 Notion、Zapier
- 科技感、前沿 → 参考 ElevenLabs、RunwayML
- 商务、可信 → 参考 Stripe、 Coinbase

**步骤 2：选基准**
在 references/design-systems.md 中找一个最像目标产品的参考。

**步骤 3：调整参数**
以基准为基础，调整：主色、字体、圆角大小、阴影强度。

**步骤 4：写进项目根目录**
文件命名为 `DESIGN.md`，放在项目根目录，AI 编程工具启动时自动读取。

## 常见风格速查

| 产品 | 主色调 | 背景 | 圆角 | 阴影 | 字重 | 适合场景 |
|------|--------|------|------|------|------|---------|
| Linear | #5E6AD2 紫 | 纯黑 | 无/极小 | 无 | 轻(300-500) | 工程管理 |
| Vercel | 黑白 | 纯黑 | 无 | 无 | 极端(100-800) | 前端部署 |
| Notion | 暖砂 #B4A590 | 米白 #F7F6F3 | 4-8px | 软 | 轻 | 笔记/协作 |
| Stripe | #635BFF 紫渐变 | 纯白 | 8-12px | 轻 | 极轻(300) | 支付/金融 |
| Supabase | #3ECF8E 绿 | 深黑 | 8px | 轻 | 轻 | BaaS 数据库 |
| Cursor | 渐变紫蓝 | 深灰 | 8px | 轻 | 中(400-600) | AI 代码编辑器 |
| PostHog | #1D4AFF 蓝 | 深黑 | 8px | 中 | 中 | 数据分析 |
| Resend | #FFFFFE 白 | 深黑 | 4px | 无 | 轻 | 开发者邮件 |

## 触发词参考

对 AI 说这些话，AI 会按 DESIGN.md 生成匹配 UI：

- "按 DESIGN.md 构建这个页面"
- "参考当前项目的 DESIGN.md"
- "用 Linear 风格重写这个组件"
- "帮我写一个 DESIGN.md，参考 Notion 的调性"
- "这个页面需要匹配 DESIGN.md 中的按钮规范"

## Bundled Resources

### references/
- **design-systems.md** — 精选 DESIGN.md 参考库（12+ 真实产品，按类别整理）

### scripts/
- **generate_design_md.py** — 从描述生成 DESIGN.md 的辅助脚本
- **extract_colors.py** — 从图片/截图提取配色方案

---

> 设计不是装饰，是决策。每个选择背后都有理由。
