from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []
warnings = []

def check_skill(path: Path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        errors.append(f"{path.relative_to(ROOT)}: missing YAML frontmatter")
        return
    parts = text.split("---", 2)
    if len(parts) < 3:
        errors.append(f"{path.relative_to(ROOT)}: malformed frontmatter")
        return
    fm = parts[1]
    if not re.search(r"(?m)^name:\s*[a-z0-9-]+\s*$", fm):
        errors.append(f"{path.relative_to(ROOT)}: invalid/missing name")
    if not re.search(r"(?m)^description:\s*>?", fm):
        errors.append(f"{path.relative_to(ROOT)}: missing description")
    if len(text.strip()) < 250:
        warnings.append(f"{path.relative_to(ROOT)}: unusually short skill")

def main():
    root_skill = ROOT / "SKILL.md"
    if not root_skill.exists():
        errors.append("missing root SKILL.md")
    else:
        check_skill(root_skill)

    skill_files = sorted((ROOT / "skills").glob("*/SKILL.md"))
    if len(skill_files) < 9:
        errors.append(f"expected at least 9 child skills, found {len(skill_files)}")
    for p in skill_files:
        check_skill(p)

    required = [
        "README.md", "CHANGELOG.md", "LICENSE", "THIRD_PARTY_NOTICES.md",
        "shared/writing-rules.md", "shared/style-profiles.md",
        "shared/quality-standard.md", "shared/source-verification.md",
        "templates/solution-template.md", "templates/architecture-template.md",
        "templates/functional-spec-template.md", "templates/ppt-outline-template.md",
        "tests/test-cases.md", "tests/evaluation-rubric.md",
        "tests/enterprise-product-innovation-cases.md",
        "adapters/chatgpt/CHATGPT_SETUP.md",
        "adapters/chatgpt/PROFESSIONAL_WRITING_ORCHESTRATOR.md",
        "skills/enterprise-product-innovation/references/policy-requirements-analysis.md",
        "skills/enterprise-product-innovation/references/product-capability-inventory.md",
        "skills/enterprise-product-innovation/references/capability-mapping.md",
        "skills/enterprise-product-innovation/references/ai-application-design.md",
        "skills/enterprise-product-innovation/references/product-solution-and-ui.md",
        "skills/enterprise-product-innovation/references/customer-presentation.md",
        "skills/enterprise-product-innovation/references/acceptance-checklist.md",
    ]
    for item in required:
        if not (ROOT / item).exists():
            errors.append(f"missing required file: {item}")

    content = root_skill.read_text(encoding="utf-8") if root_skill.exists() else ""
    for slug in [
        "industry-research", "government-solution", "system-architecture",
        "product-design", "enterprise-product-innovation", "leadership-report",
        "formal-document", "professional-review", "document-delivery"
    ]:
        if slug not in content:
            errors.append(f"root router missing route: {slug}")

    epi = ROOT / "skills/enterprise-product-innovation/SKILL.md"
    if epi.exists():
        epi_text = epi.read_text(encoding="utf-8")
        for phrase in ["政策与要求解析", "公司现有产品能力盘点", "AI 应用拓展设计", "客户汇报PPT"]:
            if phrase not in epi_text:
                errors.append(f"Enterprise Product Innovation missing workflow stage: {phrase}")

    print(f"Child skills found: {len(skill_files)}")
    print(f"Required files checked: {len(required)}")
    print(f"Errors: {len(errors)}")
    print(f"Warnings: {len(warnings)}")
    for w in warnings:
        print("WARNING:", w)
    for e in errors:
        print("ERROR:", e)
    if errors:
        sys.exit(1)
    print("PASS: repository structure and Skill metadata checks passed.")

if __name__ == "__main__":
    main()
