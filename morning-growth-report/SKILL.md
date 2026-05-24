---
name: morning-growth-report
description: 生成进攻端晨报，分析电子、计算机、机械设备、电力设备、国防军工五大成长板块的行情、催化事件和机构观点
tags: [A股, 成长板块, 晨报, 板块分析]
---

# 技能：进攻端晨报生成 (morning-growth-report)

## 触发条件

当收到指令"生成进攻端晨报"或"执行 morning-growth-report"时，执行此技能。

## 工作流程

### 1. 获取板块行情数据

**【实践验证通过 ✅】**

- **首选方案**: 使用 **东方财富公开 API**（问财 API 免费版不返回行情数值）
- **API 调用**:
  ```
  URL: https://push2.eastmoney.com/api/qt/clist/get?pn={page}&pz=100&po=1&np=1&fltt=2&invt=2&fid=f12&fs=m:90+t:2&fields=f2,f3,f4,f6,f12,f14
  ```
- **输入指令**: "查询昨日（T-1 日）同花顺行业指数 指数简称包含电子、计算机、机械设备、电力设备及新能源、国防军工 这五个中信一级行业板块的行情数据，数据字段包括：板块名称、涨跌幅、成交额"

- **关键要点**:

  - 必须分页获取（pn=1~6，每页 100 条），共约 496 个行业板块，单页 pz=500 可能返回 null
  - 一级行业代码为 BK12xx，精确匹配名称即可
  - 目标板块代码: 电子=BK1201, 计算机=BK1207, 机械设备=BK1205, 电力设备=BK1200, 国防军工=BK1204
  - 成交额单位转换: f6 返回值为元，需除以 1e8 得到亿元

- **Python 实现**:

  ```python
  import json, urllib.request

  all_items = []
  for pn in range(1, 6):
      url = f"https://push2.eastmoney.com/api/qt/clist/get?pn={pn}&pz=100&po=1&np=1&fltt=2&invt=2&fid=f12&fs=m:90+t:2&fields=f2,f3,f4,f6,f12,f14"
      req = urllib.request.Request(url, headers={
          "User-Agent": "Mozilla/5.0",
          "Referer": "https://data.eastmoney.com/"
      })
      resp = urllib.request.urlopen(req, timeout=15)
      data = json.loads(resp.read().decode("utf-8"))
      diffs = data.get("data", {}).get("diff", []) if data.get("data") else []
      if not diffs: break
      all_items.extend(diffs)

  targets = ["电子", "计算机", "机械设备", "电力设备", "国防军工"]
  results = []
  for item in all_items:
      if item.get("f14", "") in targets:
          results.append({
              "板块名称": item.get("f14"),
              "代码": item.get("f12"),
              "涨跌幅(%)": round(item.get("f3", 0), 2),
              "成交额(亿元)": round((item.get("f6", 0) or 0) / 100000000, 2)
          })
  ```

- **数据验证**: 获取到数据后，检查五大板块是否全部匹配（应匹配到 5 个），按涨跌幅降序排列输出

### 2. 搜索关键催化事件

**【实践验证通过 ✅】**

- **调用技能**: 调用问财 **`news-search`** API
- **API 调用**:

  ```
  URL: https://openapi.iwencai.com/v1/comprehensive/search
  Method: POST
  ```

- **输入指令**: 针对每个板块，输入具体查询词（示例）：

  - 电子: "电子行业 半导体 芯片 消费电子 最新利好消息"
  - 计算机: "计算机 人工智能 AI 算力 大模型 行业动态"
  - 机械设备: "机械设备 机器人 工业母机 自动化 最新消息"
  - 电力设备: "电力设备 新能源 光伏 储能 锂电池 行业新闻"
  - 国防军工: "国防军工 军工 航空航天 订单 最新消息"

- **Python 实现**:

  ```python
  import json, urllib.request, secrets

  def call_news_search(query, api_key):
      url = "https://openapi.iwencai.com/v1/comprehensive/search"
      trace_id = secrets.token_hex(32)

      headers = {
          "Content-Type": "application/json",
          "Authorization": f"Bearer {api_key}",
          "X-Claw-Call-Type": "normal",
          "X-Claw-Skill-Id": "news-search",
          "X-Claw-Skill-Version": "1.0.0",
          "X-Claw-Plugin-Id": "none",
          "X-Claw-Plugin-Version": "none",
          "X-Claw-Trace-Id": trace_id
      }

      payload = {
          "channels": ["news"],
          "app_id": "AIME_SKILL",
          "query": query
      }

      req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers=headers)
      resp = urllib.request.urlopen(req, timeout=30)
      return json.loads(resp.read().decode("utf-8"))
  ```

- **输出字段**: 每个板块取前 2-3 条新闻标题，存入结构化数据

### 3. 提取机构观点

**【实践验证通过 ✅】**

- **调用技能**: 调用问财 **`report-search`** API
- **API 调用**: 同 news-search，仅更改 channel 和 skill-id

- **输入指令**: 针对每个板块，输入具体查询词（示例）：

  - 电子: "电子行业 研报 券商观点 评级"
  - 计算机: "计算机行业 研报 券商观点 AI"
  - 机械设备: "机械设备行业 研报 券商观点"
  - 电力设备: "电力设备 新能源 研报 券商观点"
  - 国防军工: "国防军工 研报 券商观点"

- **Python 实现**:

  ```python
  def call_report_search(query, api_key):
      url = "https://openapi.iwencai.com/v1/comprehensive/search"
      trace_id = secrets.token_hex(32)

      headers = {
          "Content-Type": "application/json",
          "Authorization": f"Bearer {api_key}",
          "X-Claw-Call-Type": "normal",
          "X-Claw-Skill-Id": "report-search",
          "X-Claw-Skill-Version": "2.0.0",
          "X-Claw-Plugin-Id": "none",
          "X-Claw-Plugin-Version": "none",
          "X-Claw-Trace-Id": trace_id
      }

      payload = {
          "channels": ["report"],  # 注意：使用 report channel
          "app_id": "AIME_SKILL",
          "query": query
      }

      req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers=headers)
      resp = urllib.request.urlopen(req, timeout=30)
      return json.loads(resp.read().decode("utf-8"))
  ```

- **输出字段**: 每个板块取前 1-2 条研报标题，存入结构化数据

### 4. 生成报告

- 使用 `write_file` 工具，将分析结果写入文件
- 文件路径: `~/finance/growth/morning_report_YYYYMMDD.md`
- 报告格式：

---

## 进攻端晨报 - {当前日期}

### 1. 板块行情概览

| 板块   | 昨日涨跌幅 | 成交额(亿) | 关键催化事件 | 机构观点摘要 |
| :----- | :--------- | :--------- | :----------- | :----------- |
| 电子   | {数据}     | {数据}     | {新闻标题}   | {观点}       |
| 计算机 | {数据}     | {数据}     | {新闻标题}   | {观点}       |
| 机械   | {数据}     | {数据}     | {新闻标题}   | {观点}       |
| 电新   | {数据}     | {数据}     | {新闻标题}   | {观点}       |
| 军工   | {数据}     | {数据}     | {新闻标题}   | {观点}       |

### 2. 综合研判

- **最强板块**：{涨跌幅最高的板块}，原因：{结合催化事件和机构观点简要分析}
- **风险提示**：{提示交易拥挤度、政策风险等}
- **今日关注**：{提示今日可能影响板块的重要事件}

---

## 陷阱与解决

### 1. iWencai API 免费版限制

- **问题**: `hithink-sector-selector` 查询板块行情时，只返回板块代码和名称，不返回涨跌幅、成交额等数值数据
- **解决**: 立即切换到东方财富公开 API 获取完整行情数据
- **经验**: 东方财富 API 分页获取时，pz 参数设为 100，pn 从 1 开始循环获取，单页 pz=500 可能返回 null 导致匹配失败

### 2. 问财 API 认证参数

- **问题**: 直接调用 `/v1/comprehensive/search` 返回 HTTP 401 或 HTTP 500 验证失败
- **解决**: 必须添加完整的请求参数：
  - `channels`: ["news"] 或 ["report"]
  - `app_id`: "AIME_SKILL"
  - 以及 X-Claw-\* 系列 HTTP 头（Trace ID 等）
- **经验**: 参考 `~/.iwencai-skillhub/skills/*/scripts/*.py` 中的实现

### 3. CLI 调用限制

- **问题**: `aime_skillhub_cli.py` 只支持 `install` 命令，不支持 `call` 直接调用
- **解决**: 直接使用 Python + urllib 调用问财 API

### 4. 分页数据获取

- **问题**: 东方财富 API 单页 pz=500 时可能返回 null
- **解决**: 使用分页方式（pn=1~6, pz=100）获取完整数据

## 约束条件

- **信源优先级**: 优先使用专业技能获取数据；如果 API 返回数据不完整，立即切换备用方案
- **真实性**: 所有数据必须来源于真实 API 调用，严禁使用模拟数据。调用失败时明确标注"数据获取失败：原因"
- **格式要求**: 报告语言为中文，保持客观冷静风格

## 实践记录

### 2026-05-04 测试验证

| 步骤         | 状态    | 说明                                                                  |
| ------------ | ------- | --------------------------------------------------------------------- |
| 获取板块行情 | ✅ 通过 | 使用东方财富 API 成功获取五大板块涨跌幅、成交额                       |
| 搜索催化事件 | ✅ 通过 | 使用问财 news-search API 成功获取各板块新闻                           |
| 提取机构观点 | ✅ 通过 | 使用问财 report-search API 成功获取研报标题                           |
| 生成报告     | ✅ 通过 | 使用 write_file 工具生成完整 Markdown 报告，写入~/finance/growth/目录 |

### 已验证的查询词

**新闻搜索**:

- 电子: "电子行业 半导体 芯片 消费电子 最新利好消息"
- 计算机: "计算机 人工智能 AI 算力 大模型 行业动态"
- 机械设备: "机械设备 机器人 工业母机 自动化 最新消息"
- 电力设备: "电力设备 新能源 光伏 储能 锂电池 行业新闻"
- 国防军工: "国防军工 军工 航空航天 订单 最新消息"

**研报搜索**:

- 电子: "电子行业 研报 券商观点 评级"
- 计算机: "计算机行业 研报 券商观点 AI"
- 机械设备: "机械设备行业 研报 券商观点"
- 电力设备: "电力设备 新能源 研报 券商观点"
- 国防军工: "国防军工 研报 券商观点"
