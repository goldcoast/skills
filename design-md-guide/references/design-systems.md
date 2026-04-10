# DESIGN.md 参考库

精选 12 个真实产品的设计系统，涵盖 AI 产品、开发者工具、数据库、 Fintech、设计工具等类别。

---

## 1. Linear — 超极简工程管理

**调性：** ultra-minimal, precise, purple accent
**适合场景：** 项目管理工具、开发者后台、SaaS 管理面板

```markdown
# Linear Design System

## 品牌定位
Linear 是工程团队的项目管理工具，设计哲学是"UI 是信息的管道，不是装饰"。

## 色彩系统
- Primary: #5E6AD2
- Primary Hover: #7585D4
- Background: #000000 (深黑)
- Surface: #0D0D0D / #181818
- Border: #2A2A2A
- Text Primary: #FFFFFF
- Text Secondary: #8B8B8B
- Text Muted: #525252
- Success: #3FB950
- Warning: #D29922
- Error: #F85149

## 字体
- 主字体: Inter
- 等宽字体: JetBrains Mono
- 字重: 300–500（偏轻）
- 字号: 11/12/13/14/16/20/24/32px
- 行高: 1.2–1.4

## 圆角
- 按钮/输入框: 4px
- 卡片: 0px（无圆角）
- Avatar: 9999px

## 阴影
无阴影。层级靠背景色区分。

## 间距
基础单位: 4px
间距: 4/8/12/16/20/24/32/40/48px

## 动效
- 时长: 100–150ms
- 缓动: ease-out
- 禁止花哨动效

## 组件
- 按钮: 高度 28–36px，无阴影，hover 轻微亮度变化
- 输入框: 1px 边框，focus 时边框变主色
- 列表项: 无卡片，纯文本 + 分割线
```

---

## 2. Vercel — 黑白精密

**调性：** precision, Geist font, black & white
**适合场景：** 前端部署平台、技术文档、营销页

```markdown
# Vercel Design System

## 品牌定位
工程即美学。像编译器一样精确，不浪费一个像素。

## 色彩系统
- Primary: #000000
- Background: #000000 / #FFFFFF
- Surface: #111111 / #F5F5F5
- Border: #E5E5E5 / #2A2A2A
- Text Primary: #000000 / #FFFFFF
- Text Secondary: #666666 / #888888
- Accent: #000000

## 字体
- 主字体: Geist（Vercel 自有字体）
- 等宽: Geist Mono
- 字重: 100–800（跨度极大）
- 字号: 12/14/16/20/24/32/48/72/96px
- 行高: 1.0–1.3（极紧凑）

## 圆角
- 按钮: 6px
- 卡片: 8px
- 输入框: 6px
- 图像: 0px

## 阴影
无阴影。纯色块 + 边框。

## 间距
基础单位: 8px
间距: 8/16/24/32/48/64/96px

## 动效
- 时长: 150ms
- 缓动: linear 或 sharp ease
- hover: 下划线动画或轻微 scale

## 组件
- 按钮: 黑色实心 + 白色字，或白色边框 + 黑色字
- 无渐变，无阴影
- 图标: 细线风格
```

---

## 3. Notion — 温暖编辑风

**调性：** warm minimalism, serif headings, soft surfaces
**适合场景：** 笔记、文档、协作工具、内容管理

```markdown
# Notion Design System

## 品牌定位
像一本精心设计的笔记本。温暖、有质感，适合长时间阅读和写作。

## 色彩系统
- Primary: #B4A590 (暖砂)
- Background: #FFFFFF / #F7F6F3 (米白纸色)
- Surface: #F7F6F3 / #EBECED
- Border: #E9E9E7
- Text Primary: #37352F (近黑炭)
- Text Secondary: #787774
- Text Muted: #B4B4B1
- Success: #22C55E
- Warning: #EAB308
- Error: #EF4444

## 字体
- 标题: Georgia / Noto Serif SC (衬线，中英双修)
- 正文: system-ui / -apple-system / Noto Sans SC
- 字重: 300–600
- 字号: 13/14/15/16/18/20/24/28/32/40px
- 行高: 1.5–1.7（宽松，阅读友好）

## 圆角
- 按钮: 4px
- 卡片: 8px
- 模态框: 12px
- Avatar: 4px（直角方形，非圆形）

## 阴影
- 软阴影: 0 1px 3px rgba(0,0,0,0.08)
- 弹窗: 0 4px 16px rgba(0,0,0,0.12)

## 间距
基础单位: 4px
间距: 4/8/12/16/24/32/48px
页面最大宽度: 900px（阅读最优宽度）

## 动效
- 时长: 200–300ms
- 缓动: ease-out
- hover: 背景色轻微加深

## 组件
- 按钮: 无边框 ghost 风格为主，hover 显示背景
- 灰色层次极丰富（5+ 级灰阶）
- 卡片: 米白背景 + 软阴影
```

---

## 4. Stripe — 精致商务

**调性：** signature purple gradients, weight-300 elegance
**适合场景：** 支付、金融、API 文档、企业级 SaaS

```markdown
# Stripe Design System

## 品牌定位
信任感来自精致。每个细节都在说"我们很专业"。

## 色彩系统
- Primary: #635BFF (Stripe 标志性紫)
- Primary Hover: #5046E5
- Gradient: linear-gradient(135deg, #635BFF, #008CDD)
- Background: #FFFFFF / #F6F9FC (极淡蓝灰)
- Surface: #F6F9FC / #F4F5F6
- Border: #E6E8EB
- Text Primary: #0A2540 (深蓝黑)
- Text Secondary: #425466
- Text Muted: #8898AA

## 字体
- 主字体: Stripe 的 custom font (基于SF Pro变体)
- 字重: 300–600（偏轻，极致优雅）
- 字号: 14/16/18/20/24/32/40/56px
- 行高: 1.4–1.6

## 圆角
- 按钮: 8px
- 卡片: 12px
- 模态框: 16px
- Input: 6px

## 阴影
- 卡片: 0 2px 8px rgba(0,0,0,0.08)
- 悬浮: 0 4px 16px rgba(0,0,0,0.12)

## 间距
基础单位: 4px
间距: 4/8/12/16/24/32/48/64/96px

## 动效
- 时长: 200–400ms
- 缓动: ease-out
- 数字变化: count-up 动画
- 页面切换: fade + slight slide

## 组件
- 按钮: 8px 圆角，渐变背景，悬停加深
- 大量留白，信息密度低
- 数字和金额用等宽字体
- 图标: 细线，2px 描边
```

---

## 5. Supabase — 开发者数据库

**调性：** dark emerald, code-first, open-source
**适合场景：** BaaS 数据库、开发者工具、开源项目

```markdown
# Supabase Design System

## 品牌定位
为开发者而生。代码优先，开放透明。

## 色彩系统
- Primary: #3ECF8E (Supabase 绿)
- Primary Hover: #2EA876
- Background: #000000 / #0B0B0B (纯黑)
- Surface: #111111 / #1A1A1A / #222222
- Border: #2A2A2A / #333333
- Text Primary: #FFFFFF
- Text Secondary: #888888
- Text Muted: #555555
- Success: #3ECF8E
- Warning: #FBBF24
- Error: #EF4444

## 字体
- 主字体: Satoshi / Inter
- 等宽: JetBrains Mono / Fira Code
- 字重: 400–700
- 字号: 12/13/14/16/18/24/32/48px
- 行高: 1.3–1.5

## 圆角
- 按钮: 6px
- 卡片: 8px
- 输入框: 6px
- Code block: 8px

## 阴影
轻阴影，主要靠背景色区分层级。

## 间距
基础单位: 4px
间距: 4/8/12/16/24/32/48px

## 动效
- 时长: 150–200ms
- 缓动: ease-out
- hover: 绿色光晕效果

## 组件
- 按钮: 绿色主色 + 深色背景
- Terminal/Code 风格贯穿全局
- 代码块: 深色背景 + 语法高亮
```

---

## 6. Cursor — AI 代码编辑器

**调性：** sleek dark, gradient accents, AI-first
**适合场景：** AI 代码编辑器、开发工具、开发者平台

```markdown
# Cursor Design System

## 品牌定位
AI 原生代码编辑器。暗黑 + 渐变，代码与 AI 融合的视觉语言。

## 色彩系统
- Primary: #7C5CFF (紫)
- Gradient: linear-gradient(135deg, #7C5CFF, #5C8FFF)
- Background: #1E1E1E (VS Code 深灰)
- Surface: #252526 / #2D2D2D / #333333
- Border: #3C3C3C / #404040
- Text Primary: #E0E0E0
- Text Secondary: #9D9D9D
- Text Muted: #6B6B6B
- Success: #4EC9B0
- Warning: #DCDCAA
- Error: #F14C4C

## 字体
- 主字体: Inter
- 等宽: JetBrains Mono / Cascadia Code
- 字重: 400–600
- 字号: 13/14/15/16/18/20/24/32px
- 行高: 1.4

## 圆角
- 按钮: 6px
- 卡片: 8px
- 下拉菜单: 8px
- 代码编辑器内: 0px

## 阴影
- 下拉菜单: 0 8px 24px rgba(0,0,0,0.4)
- 模态框: 0 16px 48px rgba(0,0,0,0.5)

## 动效
- 时长: 150ms
- 缓动: ease-out
- hover: 渐变光晕 + 轻微 scale

## 组件
- 按钮: 渐变背景或边框按钮
- Tab 栏: 底部高亮条
- 侧边栏: 紧凑图标 + 文字
```

---

## 7. PostHog — 数据分析

**调性：** playful hedgehog branding, developer-friendly dark UI
**适合场景：** 产品分析、数据仪表盘、开发者工具

```markdown
# PostHog Design System

## 品牌定位
数据驱动的产品团队工具。有点个性，但不过度。

## 色彩系统
- Primary: #1D4AFF (深蓝)
- Accent: #F9BD2B (黄，品牌色)
- Background: #111111 (深黑)
- Surface: #1A1A1A / #222222
- Border: #2A2A2A
- Text Primary: #FFFFFF
- Text Secondary: #A3A3A3
- Text Muted: #666666
- Chart colors: #1D4AFF / #F9BD2B / #FF9066 / #9D4EDD / #2EC4B6

## 字体
- 主字体: Instrument Sans
- 等宽: JetBrains Mono
- 字重: 400–700
- 字号: 12/14/16/18/20/24/32/48px
- 行高: 1.4

## 圆角
- 按钮: 6px
- 卡片: 8px
- 图表: 4px（柱状）/ 50%（饼图）
- 模态框: 12px

## 阴影
- 卡片: 0 1px 3px rgba(0,0,0,0.3)
- 悬浮: 0 4px 12px rgba(0,0,0,0.4)

## 动效
- 时长: 200ms
- 缓动: ease-out
- 图表: 从底部生长动画

## 组件
- 按钮: 高度 36px，hover 有色背景
- 图表: 深色背景 + 高对比度颜色
- Badge/标签: 小圆角 pill 形
```

---

## 8. Resend — 开发者邮件 API

**调性：** minimal dark, monospace accents, developer-focused
**适合场景：** 开发者工具、API 文档、技术产品

```markdown
# Resend Design System

## 品牌定位
给开发者用的邮件 API。极简暗黑，等宽字体点缀技术感。

## 色彩系统
- Primary: #FFFFFF (白，文字即强调)
- Background: #000000 (纯黑)
- Surface: #0A0A0A / #111111
- Border: #222222 / #333333
- Text Primary: #FFFFFF
- Text Secondary: #888888
- Text Muted: #555555
- Accent: #FFFFFF (极少用色，用留白代替)

## 字体
- 主字体: Inter
- 等宽: Fira Code / JetBrains Mono（用于代码、技术术语）
- 字重: 300–500（偏轻）
- 字号: 13/14/16/18/20/24/32/48px
- 行高: 1.4–1.6

## 圆角
- 按钮: 4px
- 卡片: 0px（直角）
- 输入框: 4px
- Logo区域: 9999px

## 阴影
无阴影。层级靠背景色差。

## 动效
- 时长: 100–150ms
- 缓动: ease-out
- hover: 白色边框出现

## 组件
- 按钮: 白色边框 + 白色文字（暗底上）
- 极少装饰，大量黑色留白
- 代码片段: 深色背景，语法高亮
```

---

## 9. Mintlify — 文档平台

**调性：** clean, green-accented, reading-optimized
**适合场景：** API 文档、产品文档、技术文档

```markdown
# Mintlify Design System

## 品牌定位
让文档像阅读体验一样愉悦。清晰、绿色点缀、优化阅读。

## 色彩系统
- Primary: #10B981 (绿色)
- Primary Hover: #059669
- Background: #FFFFFF
- Sidebar: #F7F8F9 (极淡灰)
- Border: #E5E7EB
- Text Primary: #111827
- Text Secondary: #4B5563
- Text Muted: #9CA3AF
- Code Background: #1E1E1E

## 字体
- 主字体: Inter
- 等宽: Fira Code / JetBrains Mono
- 字重: 400–600
- 字号: 13/14/16/18/20/24px
- 行高: 1.6–1.8（宽松，阅读友好）

## 圆角
- 按钮: 6px
- 卡片: 8px
- 代码块: 8px
- Callout框: 8px

## 阴影
- 卡片: 0 1px 3px rgba(0,0,0,0.06)
- 悬浮: 0 4px 12px rgba(0,0,0,0.1)

## 间距
页面最大宽度: 800px（正文最优阅读宽度）
侧边栏宽度: 260px

## 动效
- 时长: 150ms
- 缓动: ease-out
- 侧边栏: 折叠/展开动画

## 组件
- 代码块: 深色主题，顶部工具栏（复制按钮）
- Callout框: 绿色左边框（提示/警告/成功/错误四种）
- 导航: 左侧固定侧边栏
```

---

## 10. ElevenLabs — AI 语音平台

**调性：** dark cinematic, audio-waveform aesthetics
**适合场景：** AI 语音、媒体创作、音视频产品

```markdown
# ElevenLabs Design System

## 品牌定位
电影级暗色调 + 音频波形视觉语言。AI 语音的专业感。

## 色彩系统
- Primary: #E44D26 (品牌橙红)
- Accent: #FF6B35 (亮橙)
- Background: #0A0A0A (接近纯黑)
- Surface: #141414 / #1E1E1E
- Border: #2A2A2A
- Text Primary: #FFFFFF
- Text Secondary: #888888
- Waveform: #E44D26 / #FF6B35 (波形颜色)

## 字体
- 主字体: Space Grotesk
- 等宽: Space Mono
- 字重: 400–700
- 字号: 14/16/18/20/24/32/48px
- 行高: 1.3–1.5

## 圆角
- 按钮: 8px
- 卡片: 12px
- 播放器: 12px
- Avatar: 9999px

## 阴影
- 播放器: 0 0 40px rgba(228,77,38,0.15)（橙色光晕）
- 卡片: 0 4px 20px rgba(0,0,0,0.4)

## 动效
- 时长: 200–400ms
- 缓动: ease-out
- 波形: 实时动态动画
- 按钮: 橙色光晕 hover

## 组件
- 音频播放器: 波形可视化 + 进度条
- 按钮: 橙色主色或边框按钮
- 卡片: 深色 + 橙色光晕边框
- 进度条: 橙色填充 + 波形样式
```

---

## 11. Figma — 设计协作工具

**调性：** vibrant multi-color, playful yet professional
**适合场景：** 设计工具、创意平台、C端产品

```markdown
# Figma Design System

## 品牌定位
设计工具的多彩宇宙。活力但不浮夸，专业但有趣味。

## 色彩系统
- Primary: #1ABCFE (Figma 蓝)
- Accent 1: #0ACF83 (绿)
- Accent 2: #FF7262 (珊瑚红)
- Accent 3: #F24E1E (橙红)
- Accent 4: #A259FF (紫)
- Background: #0D0D0D (深黑)
- Surface: #1E1E1E / #2C2C2C
- Border: #333333
- Text Primary: #FFFFFF
- Text Secondary: #A3A3A3

## 字体
- 主字体: Inter
- 等宽: JetBrains Mono
- 字重: 400–600
- 字号: 12/13/14/16/18/20/24px
- 行高: 1.3–1.5

## 圆角
- 工具栏按钮: 6px
- 卡片: 8px
- 弹窗: 12px

## 动效
- 时长: 100–150ms
- 缓动: ease-out
- 拖拽: 实时反馈

## 组件
- 侧边栏图标: 彩色高亮
- 工具栏: 紧凑图标排列
- 画布: 网格背景
```

---

## 12. Zapier — 自动化平台

**调性：** warm orange, friendly illustration-driven
**适合场景：** 自动化、效率工具、SaaS 平台

```markdown
# Zapier Design System

## 品牌定位
让自动化变得平易近人。温暖的橙色 + 插画，没有冰冷的科技感。

## 色彩系统
- Primary: #FF4A00 (Zapier 橙)
- Primary Hover: #E64400
- Background: #FFFFFF / #F7F7F7
- Surface: #FFFFFF / #F4F5F7
- Border: #E5E7EB
- Text Primary: #18171C
- Text Secondary: #4A4458
- Text Muted: #8C869A
- Success: #34D399
- Warning: #FBBF24
- Error: #EF4444

## 字体
- 主字体: Plus Jakarta Sans
- 等宽: Fira Code
- 字重: 400–700
- 字号: 14/16/18/20/24/28/36/48px
- 行高: 1.4–1.6

## 圆角
- 按钮: 8px
- 卡片: 12px
- 输入框: 8px
- 模态框: 16px
- Avatar: 9999px

## 阴影
- 卡片: 0 2px 8px rgba(0,0,0,0.08)
- 悬浮: 0 8px 24px rgba(0,0,0,0.12)
- Zapier logo: 橙色阴影

## 动效
- 时长: 200ms
- 缓动: ease-out
- hover: 轻微上移 + 阴影加深
- 成功状态: 绿色 checkmark 弹出

## 组件
- 按钮: 橙色实心主按钮，hover 颜色加深
- 工作流可视化: 卡片 + 连接线 + 箭头
- 插画: 圆润插画风格，橙色点缀
```

---

## 按场景快速选型

| 你在做... | 推荐基准 | 调整重点 |
|---------|---------|---------|
| 项目管理/看板 | Linear | 去掉圆角，加深紫色 |
| 前端部署/技术文档 | Vercel | 改主色，保留字体 |
| 笔记/知识库 | Notion | 换暖色调，加衬线字 |
| 支付/金融/SaaS | Stripe | 调紫色，改品牌色 |
| 开发者工具/API | Supabase | 保持绿色，改字体 |
| AI 产品 | Cursor/ElevenLabs | 加渐变，加暗色调 |
| 数据分析仪表盘 | PostHog | 加图表色系 |
| 技术文档/API 文档 | Mintlify | 固定侧边栏宽度 |
