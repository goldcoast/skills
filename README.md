# skills

## design-md-guide

> 来源： https://github.com/VoltAgent/awesome-design-md

完整的对话示例。

### 第一轮：启动设计

你说：

我要做一个股价预测的 APP，面向散户投资者，风格参考 Bloomberg / Fintech 方向。请基于 design-md-guide 技能帮我设计这个项目的 DESIGN.md。

AI 会做的事：

加载 design-md-guide skill
在 references/design-systems.md 里找参考 → Bloomberg 不在库里，但 Fintech → Stripe / Revolut / Coinbase 是
选 Stripe 做基准（金融精度感 + 紫色）+ Revolut 的深色卡片风格
生成初稿 DESIGN.md

### 第二轮：调整主色调

你说：

主色改成深绿色（金融感），背景保持深色，图表用绿色/红色表示涨跌。

AI 会做的事：
读取初稿，修改：
code 复制 Primary: #10B981 (绿)
Success (涨): #22C55E
Error (跌): #EF4444
Chart Gradient Up: #10B981 → #34D399
Chart Gradient Down: #EF4444 → #F87171

### 第三轮：细化组件

你说：

添加 K 线图组件和涨跌提醒卡片的样式规范。

AI 会做的事：
在 DESIGN.md 里追加：
markdown 复制## K 线图组件

- 背景: #0D0D0D
- 涨 K 线: #22C55E（实心）
- 跌 K 线: #EF4444（实心）
- 均线: #888888，1px dashed
- 十字光标: #635BFF
- 工具提示: 背景 #1A1A1A，边框 #2A2A2A，圆角 8px

**涨跌提醒卡片**

```css
/* 涨 */
background: rgba(34, 197, 94, 0.1);
border-left: 3px solid #22C55E;
icon: ↑ (绿色)

/* 跌 */
background: rgba(239, 68, 68, 0.1);
border-left: 3px solid #EF4444;
icon: ↓ (红色)
code复制
```

---

### 第四轮：让 AI 按 DESIGN.md 写代码

**你说：**

> 按当前 DESIGN.md 构建一个股票详情页面，包含 K 线图、今日涨跌卡片、关键数据指标。输出 React 组件。

**AI 会做的事：**
读取 DESIGN.md → 按里面定义的色彩、圆角、字体、间距生成代码。

---

### 总结：常用触发句

| 场景             | 怎么说                                                            |
| ---------------- | ----------------------------------------------------------------- |
| **启动设计**     | "帮我基于 design-md-guide 设计一个新项目的 DESIGN.md，类型是 XXX" |
| **选风格基准**   | "参考 Notion/Linear/Stripe 的风格来设计"                          |
| **调整配色**     | "主色换成深绿/紫色，背景保持深色"                                 |
| **加组件规范**   | "在 DESIGN.md 里补充按钮/卡片/表单的样式规范"                     |
| **让 AI 执行**   | "按当前 DESIGN.md 写一个股票详情页面"                             |
| **生成文件**     | "把当前设计系统保存为 DESIGN.md"                                  |
| **评估现有代码** | "检查这个页面的样式是否符合 DESIGN.md"                            |

---

一句话概括：**你告诉 AI 要做什么产品 + 参考什么风格 + 让它写进 DESIGN.md，之后所有代码生成都以这个文件为准。**

## 柴可夫斯基写作框架(短篇)

> 来源：[How to Write Absurdly Well — Adrian Tchaikovsky](https://www.youtube.com/watch?v=LO0qHnhpkDs) 和 某乎短篇小说教程

**name**: tchaikovsky-writing

**description**: 融合柴可夫斯基世界观构建与短篇小说创作的写作框架。适用于创作科幻/奇幻小说、构建完整世界、设计人物弧光、撰写四段式故事（起承转合）、设计悬念冲突、现言故事创作、悬疑推理写作、脑洞故事构思，以及教学写作技巧。使用场景包括：从"如果-怎样"设定出发构建世界、角色从环境中涌现、设计既必然又惊喜的结局、短篇故事结构设计、人物立体化塑造、悬念冲突多层设置。

## 微信小程序开发

> 这个就纯自己瞎琢磨的

**name**: wechat-miniprogram

## **description**: 微信小程序开发 Skill（Taro 框架）。当用户需要开发微信小程序、分析需求可行性、审查代码、设计 UI、评估商业模式时触发。核心价值：(1) 提供平台能力边界思考框架，让模型自主识别不兼容功能并寻找替代方案；(2) 提供硬技术事实（API 限制、版本要求、平台规则）作为推理原料；(3) 提供小程序可行的审美体系，生成好看且能实现的 UI 代码；(4) 提供商业可行性计算框架。触发关键词：微信小程序、Taro、miniprogram、小程序开发、小程序变现、小程序 UI 设计。
