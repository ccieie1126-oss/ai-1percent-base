# 21 天蜕变计划 · 当前进度交接单（STATE）

> 这是跨窗口、跨工具（Antigravity / Codex）的“外部硬盘记忆”。每次开新窗口先读此文件；每次当天学习结束时必须更新此文件并 `git push`。

## 1. 当前坐标
- **最后更新时间**：2026-12-23（Day 1 & Day 2 已通关）
- **下一课起点**：**Day 3–4 合并极速冲刺**（直接进入真实代码构建 + 全链路公网部署闭环：`本地写代码 → 自动化测试 → Git 存档 → GitHub → 绑定公网 URL 自动上线`，为 Day 5 正式开造靶子 A 扫清最后障碍！）
- **GitHub 仓库**：`https://github.com/ccieie1126-oss/ai-1percent-base`

## 2. 已打通的本地环境
- OS：Windows（PowerShell 5.1）
- Git：2.56.1.windows.2（全局署名 `Shunliu` / `ccieie1126@gmail.com`，默认分支 `main`，免密 push 已通）
- Python：3.13.14（`D:\python\python.exe`）
- Node.js：v26.13.1 / npm

## 3. 已掌握能力与已沉淀资产（不要重复从零教）
- **工程操作**：Git 存档/回滚/diff/push 已实操通关；已建立 `STATE.md` 跨窗记忆交接系统。
- **已沉淀的 1% 资产文件**：
  - `context/profile.md`（个人上下文）
  - `rules/global_rules.md`（含核心红线：讲原理必须拆到底层真实机制/协议/数据流，严禁浅层比喻敷衍）
  - `skills/deep_research_skill.md`（一手技术源深度调研 SOP v1.0）
  - `evals/note_eval_rubric.md`（6 维 10 分制硬核验收量表 v0.2）
  - `notes/day1_ai_foundations.md`（第 1–2 层术语费曼笔记：自回归 LLM / KV Cache / JEPA & 世界模型 & 表征坍缩 / Test-Time Compute / RLVR & Verifier）
  - `notes/day2_agent_engineering_deep_dive.md`（第 3 层硬核工程笔记 v1.0：无状态纯函数 `f(Messages)`、`stop_reason` + `tool_use_id` 状态机与三重熔断、$O(T^2)$ 与 `Prefix Caching` 击穿力学、Context Rot 三大真实机理、MCP 协议与 `Tool Definition Bloat`、5 大模式与翻车反例、SWE-bench ACI 防呆、四级上下文手术、靶子 A 可执行架构契约；经独立 Sub-Agent 审校从 `6/7/6/7/8/8` 返工至全 `9/10 PASS`）

## 4. 下一步紧要任务（Day 3–4 合并冲刺课表）
> 注意：原本 Day 3 的 `Context / Skill / Eval` 资产沉淀与第 3 层深度工程已经提前在 Day 2 高质量完成了！因此直接加速进入 **Day 4：全链路公网部署闭环**，抢出整整 1 天给靶子 A！
1. **3 分钟懂底层**：搞懂静态/动态 Web 页面从 GitHub 到公网 URL（GitHub Pages / Vercel）的真实构建与托管链路（HTML/JS/CSS 打包、CDN、自动 CI/CD 触发机制）。
2. **动手破冰（2 小时内上线你的第 1 个公网 URL）**：用本地 Agent 做出一个高颜值的「个人物理 × AI 1% 成长主页 / 迷你物理交互演示页」→ 跑基础验收检查 → `git push` 到 GitHub → 免费自动部署成公网可访问网址（手机发微信就能点开！）。
3. **扫清障碍后立刻开造靶子 A**（《理工科实验数据自动拟合与科研绘图台》）。

## 5. 给新窗口导师的接管指令（必读！）
- 保持高密度、零废话、**拆透底层机制/数据流/协议（绝不浅层比喻敷衍）** 的严师风格。
- 严格执行 **30% 认知 + 70% 实操**；重要 `git commit / push` 尽量让学员亲手操作。
- 每次结束当天学习前，务必更新本文件 `STATE.md` 与 `README.md`。
