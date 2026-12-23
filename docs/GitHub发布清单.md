# GitHub 发布清单（2026-12-23）

账号：`834060350`

## 合集仓库

- **ai-studio-skills**：https://github.com/834060350/ai-studio-skills
  - 10 个技能 + 工作台 + demos + docs（需求调研/映射/10 个待解决需求）+ tests/verify_skills.py
  - topics：ai-skills、agent-skills、chinese、skills、productivity

## 单独仓库（每个 skill 一个）

| 技能 | 仓库 | 状态 |
|---|---|---|
| text-polish | https://github.com/834060350/text-polish | ✅ 已发布 |
| summary-maker | https://github.com/834060350/summary-maker | ✅ 已发布 |
| book-distill | https://github.com/834060350/book-distill | ✅ 已发布 |
| teacher-feedback | https://github.com/834060350/teacher-feedback | ✅ 已发布 |
| portfolio-review | https://github.com/834060350/portfolio-review | ✅ 已发布 |
| resume-review | https://github.com/834060350/resume-review | ✅ 已发布 |
| freelance-kit | https://github.com/834060350/freelance-kit | ✅ 已发布 |
| design-critique | https://github.com/834060350/design-critique | ✅ 已发布 |
| collection-db | https://github.com/834060350/collection-db | ✅ 已发布 |
| lesson-prep | https://github.com/834060350/lesson-prep | ⏳ 待创建（GitHub 限制：新建仓库过多过快，约 1 小时后重试） |

## 每个单仓包含

```
SKILL.md            主文件（frontmatter name/description + 五段式）
references/         评分锚点/词表/模板等
examples/           before/after 示例
README.md           它解决什么 / 什么时候用 / 特性 / 安装 / 示例 / 结构 / 边界
LICENSE             MIT
.gitignore
```

## 借鉴的发布方式（参考）

- [anthropics/skills](https://github.com/anthropics/skills)：SKILL.md 标准结构、合集仓库、`spec`/`template`
- [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills)：索引条目格式 `- [name](repo) - 一句话`
- 单技能仓库（如 Markdown-to-EPUB skill）：README 讲清 Overview / Features / Structure / Installation / Usage + 示例

## 待办

- 等 GitHub 仓库创建限流解除后，创建并推送 `lesson-prep`（本地已就绪：`D:\开发与咨询\skill-repos\lesson-prep`）
- 给 `lesson-prep` 补 topics（ai-skills / agent-skills / chinese / skills）
- 可选：把 awesome-claude-skills 的 PR 提上去（需要 fork + PR）
