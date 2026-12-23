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
| lesson-prep | https://github.com/834060350/lesson-prep | ✅ 已发布 |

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

## 个人主页仓库

- **834060350/834060350**：https://github.com/834060350/834060350 （GitHub Profile README：10 个 skill 表 + 其他作品）

## awesome-claude-skills

- Fork：https://github.com/834060350/awesome-claude-skills （master 已加 10 条推荐条目，commit 08c1eaf）
- 上游 `ComposioHQ/awesome-claude-skills` **限制仅协作者可开 PR**（compare 页面提示 "An owner of this repository has limited the ability to open a pull request to users that are collaborators"），所以 PR 未提交；fork 保留可供查看
- 以后若上游开放，或可给其他 awesome 列表投稿

## 完成状态

- 全部 10 个单仓 + 合集仓 + 个人主页仓库：已发布
- 待办：无（可选：给其他 awesome list 投稿 / 写一篇发布说明）
