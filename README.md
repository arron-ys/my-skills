# My Skills｜个人技能库

统一管理跨项目、跨 AI 工具可复用的工作方法。GitHub main 是唯一正式技能真源；客户端安装版和本地克隆是使用副本。

## 技能目录

| 技能编号 | 技能名称 | 领域 | 状态 |
| --- | --- | --- | --- |
| product-0001 | [专项问题文档编写](skills/product-development/special-issue-document/SKILL.md) | 产品研发 | 启用 |
| work-0001 | [企业差旅报销](skills/work-administration/business-travel-reimbursement/SKILL.md) | 工作行政 | 启用 |
| work-0002 | [正式文档表达审查](skills/work-administration/formal-document-language-review/SKILL.md) | 工作行政 | 启用 |
| work-0003 | [产品算法周会个人工作汇报](skills/work-administration/product-algorithm-weekly-report/SKILL.md) | 工作行政 | 启用 |
| work-0004 | [公司正式工作周报](skills/work-administration/formal-weekly-report/SKILL.md) | 工作行政 | 启用 |
| work-0005 | [企业对外付款申请](skills/work-administration/external-payment-application/SKILL.md) | 工作行政 | 启用 |
| work-0006 | [企业其他费用报销](skills/work-administration/other-expense-reimbursement/SKILL.md) | 工作行政 | 启用 |
| work-0007 | [向上汇报（殷实风格）](skills/work-administration/yinshi-upward-reporting/SKILL.md) | 工作行政 | 启用 |
| game-0001 | [三国志战略版同盟信件编写](skills/game/sgz-alliance-letter/SKILL.md) | 游戏 | 启用 |

机器可读索引：[agents.yaml](agents.yaml)。管理规则：[AGENTS.md](AGENTS.md)。

## 领域分类

| 领域 | 目录 | 编号前缀 |
| --- | --- | --- |
| 产品研发 | [product-development](skills/product-development/) | product |
| 工作行政 | [work-administration](skills/work-administration/) | work |
| 视频制作 | [video-production](skills/video-production/) | video |
| 图片创作 | [image-creation](skills/image-creation/) | image |
| 子女教育 | [child-education](skills/child-education/) | education |
| 游戏 | [game](skills/game/) | game |

## 调用

例如：“使用 Skill work-0001 帮我处理差旅报销”。AI 必须读取 main 最新 agents.yaml，解析 ID 或 aliases，读取相应 SKILL.md 和强制参考资料后执行。没有权限或未成功读取时须说明。仓库存在技能不代表任何客户端已自动安装。采用 [Agent Skills](https://agentskills.io/specification) 结构，agents.yaml 是自定义索引，不是客户端安装协议。

### 自然语言触发与个人全局调用约定

在支持读取 GitHub 的 AI 客户端中可配置：用户提出任务时，实际读取 arron-ys/my-skills 的 main/agents.yaml，按完整编号、旧别名、技能名称或 tags 匹配，明确匹配时主动加载 SKILL.md 及其强制参考；不得用历史摘要冒充加载。领域编号使用 product-0001、work-0001 等；旧编号 0001 保留兼容。

例如“帮我处理差旅报销”应匹配 work-0001；中安相关公司需先核对法人、制度及现有默认配置。此处是仓库中的调用约定，不代表已写入任何客户端的全局设置，也不保证未配置的独立新会话自动发现仓库。

### 财务审批技能区分

- 企业差旅报销（work-0001）：出差申请、交通住宿及差旅费用报销。
- 企业对外付款申请（work-0005）：公司对外支付、专家咨询费、付款申请字段和凭证、会议纪要与签到表自动整理；员工已经垫付的非差旅费用按实际适用模块分流至 work-0006 或其他专门流程。正式申请与公司模板须读取私有原件；仓库空白模板为脱敏模拟资源。

- 企业其他费用报销（work-0006）：员工已垫付且适用其他费用报销模块的非差旅费用，包含AI中转站专项的采购单号和链接、支付凭证与发票配对、额度及历史报销检查。公司直付或差旅业务另用相应技能；实际业务配置从授权私有资料读取。

### 汇报技能怎么选

- 向上汇报（殷实风格，work-0007）适合“我要汇报”“给领导汇报”“用殷实汇报这个 Skill”。围绕领导关心的事讲进展、风险、判断或需要的支持，按目的组织内容。“给老板讲讲这周的项目进展”也用它。
- 产品算法周会个人工作汇报（work-0003）用于飞书周会表格，固定【本周完成】【下周计划】两栏。
- 公司正式工作周报（work-0004）用于公司正式周报，固定五栏。

指定表格时保留相应栏目。只说“周报”且上下文无法区分时，先问用途。会议纪要和人员待办另行处理。

## 编号与维护

领域前缀＋四位独立流水号，完整 ID 全库唯一，分配后永久保留。英文 name 与目录 slug 一致，ID 与名称分离；迁移领域不改 ID。旧编号 0001 为 product-0001 的永久 alias；旧目录 skills/product-development/0001-special-issue-document/ 已迁移至 skills/product-development/special-issue-document/。本次 schema v2 迁移保留原业务正文，更新身份元数据。README、注册表、技能正文保持一致。

## 资料安全

仓库可见性以 GitHub 实际状态为准；公开时仅存获准公开的内容及明确标注的模拟资料，私有化也不能替代内部资料授权。真实票据、签名、账户、凭据及未经授权内部资料不提交。差旅技能附带模拟政策参考；真实任务必须确认报销主体及适用正式制度，不能把模拟制度冒充现实。原始文件与真实业务证据按权限从项目资料读取。
