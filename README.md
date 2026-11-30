# My Skills｜个人技能库

Personal reusable skills and AI collaboration workflows.

统一管理可跨项目、跨 AI 工具复用的工作方法。GitHub main 是唯一正式真源；本地克隆及各客户端安装目录是使用副本。

## 技能目录

| 全局编号 | 技能名称 | 领域 | 状态 |
| --- | --- | --- | --- |
| 0001 | [专项问题文档编写](skills/product-development/0001-special-issue-document/SKILL.md) | 产品研发 | 启用 |

机器可读索引：[agents.yaml](agents.yaml)。技能库管理规则：[AGENTS.md](AGENTS.md)。

## 领域分类

| 领域 | 目录 |
| --- | --- |
| 产品研发 | [product-development](skills/product-development/) |
| 视频制作 | [video-production](skills/video-production/) |
| 图片创作 | [image-creation](skills/image-creation/) |
| 子女教育 | [child-education](skills/child-education/) |

采用“领域 → Skill”两级结构，领域内部通过标签进一步分类。空领域仅保留占位文件，不代表存在可调用技能。

## 如何使用

直接向支持读取 GitHub 文件的 AI 提出：

> 读取 GitHub 仓库 arron-ys/my-skills 的 agents.yaml，定位 Skill 0001，实际读取 main 上对应的 SKILL.md，并按照它完成本次专项问题文档。

已建立技能库调用约定的 AI，可以进一步简化为“使用 Skill 0001”。

AI 应先确认可读取最新真源，再结合任务及项目规则执行。加载失败应明确说明，不凭记忆冒充加载成功。

各技能采用 [Agent Skills](https://agentskills.io/specification) 的 SKILL.md 组织方式。agents.yaml 是本仓库自定义注册表，不是客户端自动安装协议。普通 Chat 可按需读取；Cursor、Codex、Claude Code 等需按各自支持的方式安装或引用。仓库中存在技能不代表客户端已自动安装。

## 编号与维护

四位全局编号从 0001 递增，不因领域、名称、版本改变而变更。废弃技能保留编号，不重新分配。

新增、修改、移动及归档技能应遵守 AGENTS.md，保持注册表、目录和技能头部信息一致。README 的目录是供人阅读的索引，agents.yaml 是编号和路径的权威注册表；具体工作规则与版本以各 SKILL.md 为准。

本仓库当前公开。只存放可公开的通用方法，不提交个人隐私、凭据、公司内部资料、客户数据或未获授权的项目内容。
