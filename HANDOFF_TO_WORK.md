# Professional Writing Skill 项目交接

- 仓库：https://github.com/dashu88089-cpu/professional-writing-skill
- 默认分支：main
- 最新代码版本：v0.2.0（新增 Enterprise Product Innovation）
- 当前状态：新 Skill 文件和总控路由已提交；仍需执行远端结构检查、Codex/ChatGPT实际加载验证和真实项目回归。

## 用户目标
建设双端可用的专业材料 Skill 仓库，服务政府、国企及大型企业数字化项目。表达正式、专业、准确、凝练；现有系统升级区分保留/优化/新建/集成；复杂任务推进到完整交付；领导汇报适度使用四六句；用户要求界面图时按文生图要求逐页独立生成，不用HTML/CSS冒充真实UI。

## 新增模块：Enterprise Product Innovation
路径：`skills/enterprise-product-innovation/`

六阶段工作流：
1. 政策与业务要求解析；
2. 公司现有产品能力盘点；
3. 政策/业务要求与产品能力映射；
4. AI应用拓展设计；
5. 产品方案、功能和界面设计；
6. 客户汇报PPT。

关键文件：
- `SKILL.md`：总控流程与路由；
- `references/policy-requirements-analysis.md`：政策条款拆解；
- `references/product-capability-inventory.md`：产品能力台账与成熟度；
- `references/capability-mapping.md`：要求—能力映射；
- `references/ai-application-design.md`：AI场景设计；
- `references/product-solution-and-ui.md`：产品功能及界面规格；
- `references/customer-presentation.md`：客户汇报PPT；
- `references/acceptance-checklist.md`：质量验收；
- `templates/`：映射表、能力台账、AI场景卡；
- `tests/enterprise-product-innovation-cases.md`：五组回归测试。

## 重要规则
公司产品能力必须有用户提供的产品资料或正式产品证据。成熟度分为已交付、可配置、可集成、需改造、需新建、待确认。未有证据不能宣称已具备。AI场景必须说明业务问题、角色、触发、输入、模型/知识/工具、处理、输出、人工确认、权限、兜底、指标和前置条件。

## 已完成
- 新增企业产品创新 Skill 主文件及六阶段参考规范。
- 新增政策—产品映射、AI场景卡、产品能力盘点模板。
- 新增五组回归测试。
- 更新根目录总控路由、README、CHANGELOG、交接文档。

## 待完成
- [ ] 重新核验 GitHub main 分支文件树和全部文件。
- [ ] 运行/修复结构校验脚本，确保新 Skill 被校验器覆盖。
- [ ] 更新 v0.2.0 版本发布说明并创建 GitHub Release。
- [ ] 在 Codex 客户端安装并验证总控和新子 Skill。
- [ ] 在 ChatGPT Project 导入适配文件并验证。
- [ ] 使用真实政策文件和公司产品资料执行 EPI-01 至 EPI-05。
- [ ] 依据100分量表评分，85分以上且无P0/P1后验收。

## Work 接手指令
直接检查此仓库 main 分支和新模块，不要重新设计或只输出建议。运行结构校验，修复校验脚本以覆盖新模块；验证文件树；创建 v0.2.0 GitHub Release；随后按 EPI-01 到 EPI-05 执行真实项目回归。若没有公司产品资料，不得编造能力，应列出最低成本的补充资料清单。