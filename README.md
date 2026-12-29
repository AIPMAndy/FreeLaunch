# FreeLaunch · 人人都能掌握的 AI 发售系统

> 把流量转化为真实需求，把需求转化为可交付的订单。

FreeLaunch 是一个独立原创的免费产品发售手册与离线工具箱，面向个人 IP、知识创作者、独立开发者、小微企业和 B2B 服务商。它不是任何付费课程的电子版，也不声称复刻未获得的正文。

**English:** FreeLaunch is a free launch-planning handbook and offline toolkit for creators, independent developers and small businesses. Model demand, unit economics and delivery capacity before taking orders.

## 可复核示例 · Reproducible example

[English](https://aipmandy.github.io/FreeLaunch/en/) · [中文](https://aipmandy.github.io/FreeLaunch/) · [Agent JSON](agent.json) · [AI 导读](llms.txt)

最多只能交付一单，还能保本吗？ 按演示参数把交付上限改为 1 单，预计需求为 12 单，计划交付 1 单，预计净收款 380 元，贡献利润为 −220 元。至少交付 2 单才保本。这些都是假设，未发生交易。

Can a launch break even with room for one order? With the demo assumptions and capacity set to 1, demand is 12 orders. One planned order yields ¥380 after expected refunds and −¥220 contribution. Break-even takes 2 orders. These are estimates with no sales recorded. [Try the example](https://aipmandy.github.io/FreeLaunch/en/#calc).

## 5 分钟上手

1. [在线试用 FreeLaunch](https://aipmandy.github.io/FreeLaunch/)，或下载仓库后双击 `index.html` 离线使用。两种方式均无需注册或 API Key。
2. 选择发售模型，填写目标客群、产品、售价、线索漏斗、成本、最大交付数量。
3. 查看净收款、贡献利润、产能缺口；导出发售日历与 AI 任务指令。
4. 使用 [CSV 模板](templates/) 登记访谈、线索、订单和实验。只使用获得授权的联系信息，不把个人信息提交到公共仓库。
5. 先小规模交付，达成验收标准再扩大。每周复盘而不是追逐流水。

## 项目内容

- [研究报告：智多星、PLF 与方法论边界](docs/research.md)
- [完整操作手册：七阶段、八模型及渠道 SOP](docs/playbook.md)
- [30 天执行日历](templates/calendar.csv)
- [线索表（空表）](templates/leads.csv) · [订单表](templates/orders.csv) · [实验表](templates/experiments.csv)
- [AI 发售官 Skill](skills/freelaunch/SKILL.md) · [Prompt 工具箱](docs/prompts.md)
- [首期示例：AI 醒觉社与陪跑](examples/andy.md)（规划情景，不是真实成交）
- [合规与交付检查](docs/compliance.md)

## 发售原则

有真实需求才生产、有交付能力才收款、有可核验证据才宣称、有真实截止日期才提醒。免费内容可以独立使用，不要求关注、加微信或购买；不构造虚假稀缺、假订单、虚假学员反馈，不以招募下线为报酬条件。

## 本地验证

`node tests/core.test.cjs`（Node.js 18+，无依赖）。`index.html` 可双击运行。发布到 GitHub Pages 时在 Settings → Pages 选择 `main` 分支根目录。

## 关于项目

AI酋长Andy · 星觉科技 · AI 醒觉社
个人官网：https://metaver.vip/ · 公司官网：https://www.a6no1.cn/ · 微信：AIPMAndy · GitHub：https://github.com/AIPMAndy

需要个人 AI + IP 陪跑或企业 AI + IP 获客支持，可在[公司官网](https://www.a6no1.cn/)查看服务与交付边界。手册和离线工具可独立使用。

原创代码 [MIT License](LICENSE)；原创文档 [CC BY 4.0](docs/LICENSE.md)；第三方文献及标识不在授权范围内。本项目不保证销售额、收入或投资回报。
