/-
  Vibe Math · 《黎曼猜想的机器证明》配套最小实验
  不需要 Mathlib，只需 Lean 4 本身：

      lean Demo.lean

  目的：亲手看到两件事
    (1) 一个"编译通过"的定理，可能只是一个洞（sorry）；
    (2) `#print axioms` 会把这类洞暴露出来。
-/

-- 一件真事：加法单位元。simp 会把它证完，没有洞。
theorem add_zero_demo (n : Nat) : n + 0 = n := by simp

-- 一件假事：1 = 2。Lean 不接受直接写，但 `sorry` 能让它"通过"。
theorem cheat : 1 = 2 := by sorry

-- 审计：看看上面两条定理各自依赖什么公理。
#print axioms add_zero_demo
#print axioms cheat
