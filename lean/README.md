# Lean 最小实验

`Demo.lean` 是《黎曼猜想的机器证明》一课的配套实验，**不需要 Mathlib**，只用 Lean 4 本身。

## 跑法

```powershell
# 本机（见 README-环境说明.md）
& E:\vibe_math\tools\elandata\toolchains\leanprover--lean4---v4.36.0\bin\lean.exe lean\Demo.lean
```

或先加载环境再跑：

```powershell
. E:\vibe_math\env\lean-env.ps1
lean lean\Demo.lean
```

## 你会看到

```
Demo.lean:16:8: warning: declaration uses `sorry`
'add_zero_demo' depends on axioms: [propext]
'cheat' depends on axioms: [sorryAx]
```

三行输出对应课程里的三件事：

1. **警告**：`sorry` 只是警告，不是错误——编译器允许你留洞；
2. **`propext`**：真定理依赖的是 Mathlib 白名单内的公理；
3. **`sorryAx`**：假定理的"证明"依赖一个洞，`#print axioms` 把它暴露了。

## 自己动手

- 把 `cheat` 里的 `sorry` 换成 `rfl`，看 Lean 如何拒绝假证明；
- 把 `add_zero_demo` 改成 `n + 1 = n`，看它同样被拒绝；
- 想接真数学：装 Mathlib 后 `#check riemannZeta`，再 `#print axioms` 一条真定理。
