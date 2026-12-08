# Professional Writing Skill

面向政府部门、国有企业及大型企业数字化项目的专业材料生产技能包。覆盖行业研究、政企方案、系统架构、产品设计、企业产品创新、领导汇报、正式文档和专业审校。

## 核心能力
- 行业与政策研究
- 政企数字化解决方案
- 系统总体架构与 AI 架构
- 产品规划与功能规格
- **企业产品创新：政策要求解析、公司产品能力盘点、要求—能力映射、AI应用拓展、产品方案/界面设计、客户汇报PPT**
- 领导汇报与 PPT 内容设计
- 正式报告、公文、会议纪要
- 专业审校与事实核查
- 文档交付检查

## 企业产品创新工作流
`政策与要求解析 → 公司产品能力盘点 → 政策/要求与产品能力映射 → AI应用拓展 → 产品方案/功能/界面设计 → 客户汇报PPT`

核心要求：产品能力必须有公司资料证据；区分已交付、可配置、可集成、需改造、需新建和待确认；每个 AI 场景明确业务输入、模型/知识/工具、输出、人工确认、权限审计、失败兜底和效果指标。

## 仓库结构
- `SKILL.md`：总控入口
- `skills/`：专业子 Skill
- `skills/enterprise-product-innovation/`：企业产品创新设计 Skill、参考规范和模板
- `shared/`：写作规则、风格、术语、质量与来源核验
- `templates/`：通用材料模板
- `tests/`：测试用例和评测标准
- `adapters/chatgpt/`：ChatGPT 项目适配说明和提示词
- `scripts/`：Codex 安装和仓库结构校验脚本

## Codex 安装
Windows 用户在仓库根目录运行：

```powershell
.\scripts\install_codex.ps1 -Scope user
```

默认安装到用户级 `.agents/skills/professional-writing/`。重载 Codex 后测试总控和所需子 Skill。

## ChatGPT 使用
ChatGPT 与 Codex 的加载机制不同。参考 `adapters/chatgpt/CHATGPT_SETUP.md`，将总控指令放入专用 Project instructions，并上传所需的共享规则和子 Skill 文件。GitHub 更新不会自动同步到 ChatGPT Project。

## 验证
```bash
python scripts/validate_skill_repo.py
```

## 版本
- v0.1.0：首版专业材料写作总控及八个专业子 Skill。
- v0.2.0：增加 Enterprise Product Innovation 企业产品创新设计 Skill。

## 许可证
原创文本采用 MIT License。第三方参考资源说明见 `THIRD_PARTY_NOTICES.md`。