---
name: builderpulse-daily
description: |
  BuilderPulse Daily — 独立开发者日报生成器。
  分析 Hacker News、GitHub Trending、Product Hunt、HuggingFace、Google Trends、Reddit 等6个平台数据，
  生成结构化的中文日报，提炼独立开发者应关注的机会与趋势。
  当用户要求"生成日报"、"今日资讯"、"独立开发者日报"、"BuilderPulse"、
  "daily brief"、"今日技术要闻"、"每日技术速报"时使用本 Skill。
---

# BuilderPulse Daily — 独立开发者日报

## 核心定位

这不是一份新闻罗列，而是一份**机会发现日报**。

从噪声中提取信号，告诉你：**今天有什么值得做的？**

---

## 📊 数据来源

| 平台 | 用途 | 更新频率 |
|------|------|---------|
| Hacker News | 开发者社区热点 | 实时 |
| GitHub Trending | 开源工具风向标 | 每日 |
| Product Hunt | 新产品发布风向 | 每日 |
| HuggingFace | AI 模型热点 | 每日 |
| Google Trends | 搜索趋势交叉验证 | 每日 |
| Reddit | 开发者痛点与讨论 | 实时 |

---

## ⚡ 执行流程（分两种模式）

### 模式 A：快速日报（手动触发）

适用于用户主动要求"生成今日日报"。

**Step 1：采集数据**
```bash
cd ~/.qclaw/skills/builderpulse-daily/scripts
python3 fetch_all.py --limit 15 --out ~/.qclaw/skills/builderpulse-daily/reports
```

**Step 2：生成报告**（需要设置 API Key）
```bash
# 首次使用需设置（只需设置一次）：
# OpenAI / 硅基流动 / DeepSeek 等 OpenAI 兼容 API：
export BP_LLM_API_KEY='your-key'
export BP_LLM_API_BASE='https://api.siliconflow.cn/v1'  # 使用硅基流动时
export BP_LLM_MODEL='gpt-4o'  # 或 'deepseek-chat'

# Anthropic Claude：
export BP_LLM_API_KEY='your-claude-key'
export BP_LLM_API_BASE='https://api.anthropic.com'

# 生成报告：
python3 generate_report.py --data-dir ~/.qclaw/skills/builderpulse-daily/reports
```

**Step 3：推送到腾讯文档（可选）**
使用 kdocs skill 将生成的 Markdown 发布到腾讯文档。

---

### 模式 B：定时自动化（推荐长期使用）

每日自动采集 + 生成 + 推送，零手动干预。

使用 `cron` Skill 创建定时任务（见下方"定时任务设置"）。

---

## 📋 报告结构（BuilderPulse 标准格式）

日报严格按以下结构输出，每条新闻必须包含**洞察**，禁止纯信息罗列：

```
# BuilderPulse Daily — YYYY 年 MM 月 DD 日

> **今日三大信号：**
> 1. [信号1]
> 2. [信号2]
> 3. [信号3]

---

## 一、发现机会

### 🔥 本周独立开发者产品发布
- [3-5条：产品名 + 一句话 + 链接 + 热度数据]

### 📈 搜索词异常飙升
- [Google Trends 飙升词 + 涨幅 + 含义]

### 🛠️ GitHub 快速增长但无商业化的项目
- [本周趋势中无付费层的开源项目 → 机会]

### 😤 开发者在抱怨什么？（痛点即机会）
- [Reddit/HN 上的工具痛点 → 具体需求]

---

## 二、技术选型

### 🏭 大公司本周关闭/降级了哪些产品？
- [闭源/停服/功能降级 → 替代机会]

### 📦 本周增长最快的开发者工具
- [GitHub/HN 最热工具 + 亮点数据]

### 🤖 HuggingFace 热门模型 → 可做什么产品？
- [热门模型 + 具体产品机会]

---

## 三、今日行动建议

### 💡 如果你有 2 小时
1. [具体可构建的小项目，基于今日数据]
2. [另一个方向]

---

## 定时任务设置

推荐每天早上 8:00 自动执行（isolated session）：

```bash
# 查看 cron skill 后创建任务
```

定时任务消息模板：
```
请生成今日 BuilderPulse Daily 日报。
Step 1: cd ~/.qclaw/skills/builderpulse-daily/scripts && python3 fetch_all.py --limit 15 --out ~/.qclaw/skills/builderpulse-daily/reports
Step 2: 设置 API Key（如果环境变量未设置）：export BP_LLM_API_KEY='...'（如果已设置则跳过）
Step 3: python3 generate_report.py --data-dir ~/.qclaw/skills/builderpulse-daily/reports --no-save > /tmp/bp_report.md
Step 4: 读取生成的报告内容，补充以下信息后输出最终日报：
- 数据获取成功/失败情况
- 每条内容的中文洞察（为什么对独立开发者重要？）
- 今日行动建议（2小时可做的具体小项目）
然后将报告 Markdown 内容写入 ~/.qclaw/skills/builderpulse-daily/reports/YYYY-MM-DD/report_HHMM.md
```

---

## 环境变量配置

```bash
# 必须设置
export BP_LLM_API_KEY='your-api-key'          # OpenAI / Claude / 硅基流动 API Key

# 可选（不设置则使用默认值）
export BP_LLM_API_BASE='https://api.openai.com/v1'   # API 地址
export BP_LLM_MODEL='gpt-4o'                             # 模型名
export BP_LLM_TEMP='0.4'                                 # 温度参数
```

### 推荐 API 配置

| 服务 | API_BASE | 模型 | 说明 |
|------|---------|------|------|
| 硅基流动 | `https://api.siliconflow.cn/v1` | `deepseek-ai/DeepSeek-V3` | 性价比高，支持微信支付 |
| OpenAI | `https://api.openai.com/v1` | `gpt-4o` | 官方，最稳定 |
| Anthropic | `https://api.anthropic.com` | `claude-sonnet-4-20250514` | Claude 系列 |
| DeepSeek | `https://api.deepseek.com` | `deepseek-chat` | 成本极低 |

---

## 文件结构

```
builderpulse-daily/
├── SKILL.md               # 本文件
├── scripts/
│   ├── fetcher.py         # 共享 HTTP 基础模块
│   ├── fetch_hackernews.py
│   ├── fetch_github_trending.py
│   ├── fetch_producthunt.py
│   ├── fetch_huggingface.py
│   ├── fetch_google_trends.py
│   ├── fetch_reddit.py
│   ├── fetch_all.py       # 并行采集所有源
│   └── generate_report.py # LLM 生成日报
├── reports/
│   └── YYYY-MM-DD/
│       ├── data_HHMM.json       # 原始数据
│       └── report_HHMM.md        # 生成报告
└── templates/
    └── analysis_framework.md     # 分析框架参考
```

---

## 注意事项

1. **数据新鲜度**：建议每天早上采集（HN/Reddit 是实时的），避免晚上采集导致数据过时
2. **API Key 安全**：不要在聊天中明文发送 API Key，使用环境变量
3. **Token 控制**：原始 JSON 限制在 8000 字符以内，避免超出 LLM context
4. **失败处理**：任一数据源失败不影响其他源，自动降级
5. **中英双语**（未来扩展）：BuilderPulse 原版支持中英双语，当前版本仅中文
