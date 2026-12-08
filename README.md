# Professional Writing Skill

面向政府部门、国有企业及大型企业数字化项目的专业材料生产技能包。采用 Agent Skills 目录约定，Codex 可按原生 Skill 方式调用；同时提供 ChatGPT 侧的总控提示词与知识文件导入包。

## 能力范围

- 行业与政策研究
- 政企数字化解决方案
- 系统总体架构与 AI 架构
- 产品规划与功能规格
- 领导汇报与 PPT 内容设计
- 正式报告、公文、会议纪要
- 专业审校与事实核查
- 文档交付检查

## 设计原则

1. 业务先于技术，事实先于结论，逻辑先于修辞。
2. 区分已知事实、合理推断、待验证假设和建议。
3. 不编造政策、数据、案例、客户现状或系统能力。
4. 现有系统升级项目必须识别保留、改造、新建、集成边界。
5. 材料必须面向目标读者和决策场景，不以堆砌术语代替专业深度。
6. 复杂任务先给出可执行工作计划，再持续完成交付；不能以大纲代替成稿。
7. 每次交付执行质量检查；发现 P0/P1 问题必须修订。

## 目录

- `SKILL.md`：总控入口
- `skills/`：8 个专业子 Skill
- `shared/`：统一写作、风格、术语、来源与评分规范
- `templates/`：常用材料模板
- `tests/`：结构检查、任务测试和回归用例
- `adapters/chatgpt/`：ChatGPT 对话侧使用说明与总控提示词
- `scripts/`：本地结构校验脚本

## Codex 安装

将仓库目录放入项目级 `.agents/skills/professional-writing/`，或用户级 `$HOME/.agents/skills/professional-writing/`。Windows 用户可在仓库根目录运行：

```powershell
.\scripts\install_codex.ps1 -Scope user
```

## ChatGPT 使用

ChatGPT 与 Codex 的技能加载机制并不等同。本仓库提供可移植的 ChatGPT 适配包；仓库更新不会自动同步到 ChatGPT Project。

1. 打开 `adapters/chatgpt/CHATGPT_SETUP.md`。
2. 将 `adapters/chatgpt/PROFESSIONAL_WRITING_ORCHESTRATOR.md` 作为项目指令。
3. 上传 `shared/` 和所需 `skills/` 文件作为项目知识文件。
4. 使用 `adapters/chatgpt/STARTER_PROMPTS.md` 发起任务。

## 运行测试

```bash
python scripts/validate_skill_repo.py
```

## 版本与许可

当前版本：`0.1.0`。原创内容采用 MIT License；第三方参考资源说明见 `THIRD_PARTY_NOTICES.md`。
