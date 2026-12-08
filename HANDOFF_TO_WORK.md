# Professional Writing Skill 项目交接文档

- 项目版本：v0.1.0
- 当前仓库：https://github.com/dashu88089-cpu/professional-writing-skill
- 仓库可见性：Public
- 默认分支：main
- 状态：首版 36 个文件已发布到 GitHub；自动结构检查已通过。Codex 本机安装、ChatGPT Project 导入及五个真实项目端到端回归仍待验证。

## 一、项目目标与范围
建设面向政府部门、国有企业及大型企业数字化项目的专业材料生产 Skill。目标部署为 ChatGPT 与 Codex 双端使用。本期只建设专业材料写作；即梦/Seedance 视频创作留作后续独立 Skill。

## 二、用户已确认的关键要求
- 项目名称：Professional Writing Skill；独立 GitHub 仓库。
- 组织形式：Agent Skills 技能包，包含总控与专业子 Skill。
- 写作风格：正式、专业、准确、凝练，避免口语化、空洞套话和术语堆砌。
- 现有系统升级必须区分保留、优化、新建、集成。
- 方案须形成现状问题、建设目标、业务能力、功能设计、架构支撑、实施路径、预期价值的闭环。
- 领导汇报适度使用四字/六字凝练表达（四六句），不堆砌口号。
- 复杂任务应持续推进到可用成果，不能只给大纲。
- 区分事实、推断、假设和建议；不得编造政策、数据、案例或系统现状。

## 三、仓库结构
- `SKILL.md`：总控入口与任务路由。
- `skills/`：行业研究、政企方案、系统架构、产品设计、领导汇报、正式材料、专业审校、文档交付八个子 Skill。
- `shared/`：统一写作规则、风格配置、术语、质量标准、来源核验。
- `templates/`：建设方案、架构、功能规格、PPT、正式报告模板。
- `tests/`：五个项目回归场景、评测量表、回归检查、构建报告。
- `scripts/`：Codex PowerShell/Bash 安装脚本和结构校验脚本。
- `adapters/chatgpt/`：ChatGPT 项目配置说明、总控指令、启动提示词。
- `HANDOFF_TO_WORK.md`：本交接文档。

## 四、质量标准
总分 100：业务理解 20、专业深度 20、逻辑完整 20、事实准确 15、表达质量 15、交付质量 10。85 分合格。P0/P1 未关闭不得通过；关键事实造假、核心需求遗漏、重大业务/架构矛盾一票否决。

## 五、已完成与发布状态
- [x] 总控 Skill 与 8 个专业子 Skill。
- [x] 共享规则、风格配置、术语和来源核验规范。
- [x] 5 套材料模板。
- [x] ChatGPT 适配说明和提示词。
- [x] Codex 安装脚本。
- [x] 结构检查脚本和五组真实项目回归测试定义。
- [x] MIT License 与第三方资源声明。
- [x] GitHub 公共仓库创建并填充首版文件。
- [x] README、SKILL、LICENSE、共享规范、模板、脚本、测试及八个子 Skill 已发布。
- [ ] Codex 用户本机安装和真实调用验证。
- [ ] ChatGPT Project 实际导入与调用验证。
- [ ] 惠州交通运输局、港口防台风、中远海运汽车船、公路安全监测、领导汇报五组真实项目端到端回归评分。
- [ ] GitHub Release v0.1.0 创建（本次发布先完成分支文件提交，Release 尚未验证创建）。

注意：仓库内容已推送，但未完成真实客户端测试；不能把结构检查通过说成专业能力验收通过。

## 六、Codex 安装
Windows 用户下载仓库 ZIP 后解压，在仓库目录打开 PowerShell，执行：

```powershell
.\scripts\install_codex.ps1 -Scope user
```

默认安装到 `%USERPROFILE%\\.agents\\skills\\professional-writing\\`。如提示已有安装，先备份旧目录再升级。重新加载 Codex 后输入：

```text
请调用 Professional Writing Skill，介绍八个专业子技能，并使用政企解决方案技能设计一份交通运输行业 AI 升级方案。
```

## 七、ChatGPT 配置
ChatGPT 与 Codex 加载机制不同，GitHub 更新不会自动同步到 ChatGPT。请参照 `adapters/chatgpt/CHATGPT_SETUP.md`：在专用 Project 中配置 `PROFESSIONAL_WRITING_ORCHESTRATOR.md`，上传 `shared/` 规则及所需子 Skill 和模板。

## 八、后续执行顺序
1. 运行 `python scripts/validate_skill_repo.py`，核对 GitHub 文件树完整性。
2. 完成 Codex 本机安装和调用测试，记录版本、安装路径、提示词、输出和问题。
3. 完成 ChatGPT Project 配置与同题测试。
4. 优先用惠州交通运输局 AI 升级项目做端到端回归，基于真实会议纪要和现有系统功能资料；再测试其他四个场景。
5. 按评分表评分，修复 P0/P1，目标 85 分以上。
6. 创建 GitHub Release `v0.1.0`，并验证 Release 页面与 Source code ZIP。
7. 根据测试结果迭代 v0.2.0。即梦/Seedance 视频 Skill 作为独立后续项目。

## 九、交接给 Work 的执行指令
请直接接管本 GitHub 仓库，先检查 main 分支文件树和结构测试，再完成 Codex 实际安装验证、ChatGPT Project 适配验证、五个真实项目回归测试和 v0.1.0 Release。不要重新设计一套新方案，也不要重复输出规划。每项工作必须实际操作并记录证据；无法访问用户本机时明确权限边界，不得声称安装成功。
