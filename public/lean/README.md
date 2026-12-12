# Lean 闯关 · 本地版

一个「敲 tactic → 看目标怎么变」的可玩关卡集：**每一步都由本机 Lean 4.36 真实判定**。

## 启动

- 双击 `lean/start-lean.bat`；或
- 仓库根目录 `npm run lean:play`；然后打开 **http://localhost:8000/**（或 `/lean/index.html`）。

> 服务双栈监听（IPv4/IPv6），`localhost` 两种解析都能连；只接受本机回环地址。

## 关卡

- 1–12：核心库（`rfl` / `simp` / `exact` / `intro` / `apply` / `constructor` / `cases` / `rw`），单次 **0.7 秒**；
- 13–16：Mathlib（`ring` / `linarith` / `positivity` / `Real.sqrt`），走常驻 LSP，预热后 **0.3 秒**；
- 17–18：由 `lean/levels/*.lean` 生成的示例（乘法零元、绝对值非负）。

每关右上角有「对应课程 →」，链回 Vibe Math 的讲义页。

## 加一关

写 `lean/levels/xxx.lean`：

```lean
--# id: mul-zero
--# title: 乘法零元
--# lesson: proof-intro
--# lessonTitle: 证明是什么
--# presets: exact Nat.mul_zero n, simp
--# note: 说明文字（可含 HTML）
example (n : Nat) : n * 0 = 0 := by
  exact Nat.mul_zero n
```

然后：

```powershell
npm run gen:levels     # 解析 + 调本地服务验证参考解 + 生成 public/lean/levels.js
```

Mathlib 关卡加 `--# mode: mathlib`；import 统一用公共集合（见 `MATHLIB_IMPORTS`），
这样常驻 LSP 不需要重新 import。

## 架构

```
浏览器 → scripts/lean_server.py（HTTP，127.0.0.1）
         ├─ core 关卡：直接跑 lean，每个 tactic 后插 trace_state
         └─ mathlib 关卡：常驻 lean --server
              · 启动时后台 import 一次（约 11 秒）
              · 每次请求 didChange 整份「前缀 example」文件
              · textDocument/waitForDiagnostics → 从 unsolved goals 读每步状态
              · LSP 挂了自动回退 lake env lean（6–8 秒，engine=cli）
```

关键细节：客户端必须回复服务器的反向请求（`client/registerCapability` 等），
`didOpen` 要带 `dependencyBuildMode: "never"`，否则 worker 不产出诊断。

## 限制

- 单文件、单 `by` 块；不支持用户 `import`；
- 核心库关卡没有 Mathlib tactic（会报 unknown tactic，这本身是教学素材）；
- 常驻 LSP 会占内存（Mathlib 环境），关服务即释放。
