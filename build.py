from pathlib import Path
import csv, json, html
p=Path(__file__).parent
raw='''发现|定义客群|写出目标用户、当前问题、可排除对象|产品负责人|一页任务书
发现|访谈邀请|邀请明确同意的目标用户，说明研究用途|研究官|访谈名单与同意记录
发现|访谈与记录|询问现有方案、时间成本、历史购买行为|研究官|匿名需求证据
发现|需求门槛|整理重复需求与拒绝理由，确定是否继续|产品负责人|继续或停止决定
验证|最小产品|明确交付物、周期与验收边界|产品负责人|最小产品说明
验证|成本与产能|核算工时、变动成本、交付上限|运营负责人|成本与产能表
验证|试点报价|向自愿意向者展示真实报价与退款条款|销售负责人|付费信号记录
验证|门槛复核|以真实订单或拒绝理由决定修改或继续|项目负责人|试点结果
预热|问题内容|原创内容说明目标问题和免费解决方法|内容负责人|发布草稿及来源
预热|操作演示|展示真实输入、输出、失败条件|内容负责人|可复现演示
预热|体验邀请|公开主题、时间、免费范围、自愿报名|运营负责人|报名页与说明
预热|数据审核|检查证据、授权、营销频次与名单同意|审核负责人|审批记录
体验|开营说明|讲清活动安排、退出方式与资料|运营负责人|开营材料
体验|实操一|展示一个可实际完成的操作|交付负责人|练习与结果
体验|答疑|收集真实问题并修订 FAQ|交付负责人|问题记录
体验|实操二|让参与者独立试用或完成练习|交付负责人|完成率与反馈
体验|适配沟通|仅回答主动咨询，记录产品适配与限制|销售负责人|合格咨询数
体验|产品评审|核对价款、容量、条款、交付准备|项目负责人|开售或停止审批
成交|正式报价|公布完整报价、交付范围与真实期限|销售负责人|报价页
成交|开放答疑|解答适配、合同、退款等实际问题|销售负责人|FAQ 与咨询记录
成交|收款核对|按真实截止结束本批；停止超容量接单|运营负责人|订单与收款对账
履约|启动交付|分配每个订单的责任人、日期和验收项|交付负责人|履约台账
履约|交付一|提供首个承诺的可用交付物|交付负责人|验收证据
履约|回访|确认用户是否可以实际使用交付物|交付负责人|问题与改进项
履约|处理异常|处理交付故障与退款申请|售后负责人|异常记录
履约|交付二|完成下一个承诺里程碑|交付负责人|验收记录
履约|售后安排|公布支持期限与后续联系渠道|售后负责人|售后安排
履约|核验剩余工作|确认未履约义务和后续时间表|项目负责人|剩余工作台账
复盘|财务对账|核对流水、退款、成本、渠道归因和工时|数据负责人|真实净收款和贡献
复盘|决策|复盘用户结果，选择一个主要变量实验|项目负责人|继续、修改或停止'''
plan=[dict(day=i+1,phase=a,task=b,action=c,owner=d,proof=e) for i,(a,b,c,d,e) in enumerate(line.split('|') for line in raw.splitlines())]
with (p/'templates/calendar.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(plan[0]));w.writeheader();w.writerows(plan)
models=[('种子验证','未验证产品','10 次访谈 → 小批付费试点 → 真实验收'),('共学发售','书籍 / 社区 / 教程','免费资料 → 自愿共学 → 可选进阶'),('演示发售','软件 / AI 工具','真实 Demo → 试用 → 透明报价'),('专题直播','个人 IP / 实物产品','主题报名 → 演示答疑 → 自愿购买'),('存量再激活','老客户 / 已有产品','同意回访 → 新价值说明 → 续费选项'),('单层推荐','真实满意客户','披露佣金 → 真实成交 → 结算'),('透明预售','新产品 / 书籍','规格与状态 → 交付计划 → 小批预售'),('企业试点','企业服务 / FDE','诊断 → 付费试点 → 验收 → 扩展')]
checks=['证据真实、取得必要授权、适用行业规则','完整价格、范围、退款和支持期限明确','真实名额与截止日期，不虚构成交','仅接触自愿咨询/订阅用户，尊重退出','已验证支付方式和交付容量','预售明确状态、交付与退款安排','AI 草稿人工审核，不自动群发或收款','订单有责任人、验收标准与售后路径']
# Embed full original markdown docs as readable plain text for offline mode, without raw HTML injection.
docs=[('研究报告','docs/research.md'),('操作手册','docs/playbook.md'),('AI Prompt','docs/prompts.md'),('审核清单','docs/compliance.md'),('醒觉社示例','examples/andy.md')]
sections=''.join(f'<details><summary>{html.escape(title)}</summary><pre class="document">{html.escape((p/f).read_text())}</pre></details>' for title,f in docs)
template=(p/'site.template.html').read_text()
for k,v in {'__CORE__':(p/'core.js').read_text(),'__PLAN__':json.dumps(plan,ensure_ascii=False),'__MODELS__':json.dumps(models,ensure_ascii=False),'__CHECKS__':json.dumps(checks,ensure_ascii=False),'__DOCS__':sections}.items():template=template.replace(k,v)
(p/'index.html').write_text(template,encoding='utf-8')
