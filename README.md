# AI Studio Skills · 工作室实践成果

> 把重复的事，做成 AI 技能。
> 10 个可安装、可演示、可复用的中文 AI skill + 1 个离线文本工作台。每一个都按「需求 → 技能 → 示例 → 验证」来做，不是提示词合集。

- **技能**：text-polish / summary-maker / book-distill / teacher-feedback / portfolio-review / resume-review / freelance-kit / design-critique / collection-db / lesson-prep
- **工作台**：`workbench/index.html`（文本体检 / 结构化总结 / 难沟通话术，单文件离线可用）
- **演示**：`demos/text-polish-demo.html`、`demos/summary-maker-demo.html`
- **需求调研**：`docs/需求调研-2026-12.md`、`docs/待解决需求-10个-2026-12.md`、`docs/需求-AI可解性-skill映射.md`

---

## 一、技能一览

| 技能 | 一句话 | 怎么触发 | 带什么 |
|---|---|---|---|
| [`text-polish`](skills/text-polish/) | 通用文本润色：五维打分 + 批注 + 改写 + 空话替换表 | "润色 / 打分 / 批注这段" | 评分锚点、空话词表、2 组前后对比 |
| [`summary-maker`](skills/summary-maker/) | 课堂/会议/访谈/长文 → 3 行要点 + 待办 + 待确认 | "总结一下 / 整理成纪要" | 4 种模式模板、2 组示例 |
| [`book-distill`](skills/book-distill/) | 一本书 → book-map + 可安装 skill | "把这本书做成 skill" | 六步流水线、模板、虚构书示例 |
| [`teacher-feedback`](skills/teacher-feedback/) | 课后反馈：家长版（私聊/群发）+ 学生版 | "帮我写条家长反馈" | 行为化换词表、2 个示例 |
| [`portfolio-review`](skills/portfolio-review/) | 作品集评审：三秒测试 + 五维 + P0/P1/P2 + 重排 | "评审一下我的作品集" | 检查清单、3 项目评审示例 |
| [`resume-review`](skills/resume-review/) | 简历评审：JD 关键词匹配 + 改写示例 | "帮我看看简历" | 量化公式、动词表、示例 |
| [`freelance-kit`](skills/freelance-kit/) | 接单三件套：报价 / 合同要点 / 催款话术 | "这活怎么报价 / 尾款催不动" | 定价参考、合同 8 条、示例 |
| [`design-critique`](skills/design-critique/) | 设计立体评价：六层 × 三视角 × 学科权重 | "评价一下这个设计" | 六层锚点、六学科权重、4 个示例 |
| [`collection-db`](skills/collection-db/) | 收藏吃灰 → SQLite 数据库 + 周报 + 吃灰清单 | "整理我的收藏 / 收藏吃灰" | 可运行 `vault.py`、schema、15 条演示 |
| [`lesson-prep`](skills/lesson-prep/) | 家教备课：目标/流程/例题/分层作业/板书 | "帮我备一节课" | 4 种课时模板、学科要点、2 个示例 |

---

## 二、快速开始

### 1. 看演示（不用装任何东西）

浏览器直接打开：

- `workbench/index.html` — 艺栈 · AI 文本工作台（3 个模块）
- `demos/text-polish-demo.html` — 润色前后对比
- `demos/summary-maker-demo.html` — 课堂 / 会议两个 tab

### 2. 装上技能（DSH / 任何读取 SKILL.md 的 agent）

```bash
# 方式 A：复制到 DSH 技能目录
cp -r skills/* ~/.dsh/skills/

# 方式 B：用 skills CLI（如果你的环境支持）
npx skills add ./skills/text-polish
```

装完直接说触发词即可，例如"帮我润色这段…"。

### 3. 手动用（任何大模型）

打开对应 `skills/<name>/SKILL.md`，把"处理流程 + 输出格式 + 硬规则"连同参考文件一起贴给模型。

### 4. 收藏库工具（collection-db）

```bash
cd skills/collection-db
python scripts/vault.py init
python scripts/vault.py import examples/demo-items.jsonl
python scripts/vault.py stats
python scripts/vault.py digest
python scripts/vault.py search 配色
```

仅用 Python 3 标准库（sqlite3）。

---

## 三、设计原则

1. **不编造**：缺事实写 `[待补]` / `[待确认]`，不补经历、数字、感受
2. **五段式**：什么时候用 → 输入 → 流程 → 输出格式 → 边界
3. **短主文件 + 渐进披露**：SKILL.md 一屏读完，细节放 `references/`
4. **可验证**：打分有锚点、检查清单、前后对比示例
5. **需求优先**：先找需求再写 skill，不自己造题（见 docs/）

---

## 四、需求 → 技能

| 需求 | 对应技能 |
|---|---|
| 课后反馈 / 家长沟通 | `teacher-feedback`（+ `summary-maker`） |
| 文书 / 文本润色 | `text-polish` |
| 作品集 / 简历评审 | `portfolio-review`、`resume-review` |
| 接单报价/合同/尾款 | `freelance-kit` |
| 设计作品评价 | `design-critique` |
| 收藏吃灰 | `collection-db` |
| 家教备课 | `lesson-prep` |
| 书本蒸馏 | `book-distill` |

调研方法与来源：`docs/需求调研-2026-12.md`（公开信息检索，样本有限，需真实用户验证）。

---

## 单独仓库（每个 skill 可独立安装）

| 技能 | 仓库 |
|---|---|
| text-polish | https://github.com/834060350/text-polish |
| summary-maker | https://github.com/834060350/summary-maker |
| book-distill | https://github.com/834060350/book-distill |
| teacher-feedback | https://github.com/834060350/teacher-feedback |
| portfolio-review | https://github.com/834060350/portfolio-review |
| resume-review | https://github.com/834060350/resume-review |
| freelance-kit | https://github.com/834060350/freelance-kit |
| design-critique | https://github.com/834060350/design-critique |
| collection-db | https://github.com/834060350/collection-db |
| lesson-prep | https://github.com/834060350/lesson-prep |

每个单仓都带：`SKILL.md` + `references/` + `examples/` + `README.md`（它解决什么 / 什么时候用 / 特性 / 安装 / 示例 / 边界）+ `LICENSE`（MIT）。全部已发布。

个人主页：[834060350/834060350](https://github.com/834060350/834060350)

---

## 五、目录

```
ai-studio-skills/
├─ README.md
├─ LICENSE
├─ skills/
│  ├─ text-polish/  summary-maker/  book-distill/
│  ├─ teacher-feedback/  portfolio-review/  resume-review/
│  ├─ freelance-kit/  design-critique/  collection-db/  lesson-prep/
├─ workbench/            离线文本工作台（单文件）
├─ demos/                前后对比演示页
├─ docs/                 需求调研与映射
└─ tests/verify_skills.py  结构校验 + collection-db 实跑
```

---

## 六、验证

```bash
python tests/verify_skills.py
```

会检查：每个技能是否有 `SKILL.md`、frontmatter 是否含 name/description、name 是否与目录一致、是否带示例；并用 `collection-db` 的 `vault.py` 跑一遍导入/统计/周报。

**已验证**：结构校验通过；`collection-db` 脚本实测（15 条导入、7 条吃灰、搜索命中）；各技能示例为人工按技能流程产出的样例。
**未验证**：真实对话里模型触发各技能的完整输出效果（需要真实使用后迭代）。

---

## 七、限制与说明

- 示例中的学生、客户、项目均为虚构/演示数据；`teacher-feedback`、`lesson-prep` 不承诺提分
- `freelance-kit` 的合同内容**不是法律意见**
- `design-critique` 的分数是相对参考，需结合学科与用途
- `book-distill` 真实书蒸馏尚未跑（当前示例是虚构 3 章小书）
- 本仓库不包含个人任务数据与任何 API Key

## License

MIT（见 LICENSE）。引用与二次修改请保留出处。
