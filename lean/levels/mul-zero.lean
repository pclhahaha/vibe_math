--# id: mul-zero
--# title: 乘法零元
--# lesson: proof-intro
--# lessonTitle: 证明是什么
--# presets: exact Nat.mul_zero n, simp
--# note: 和加法单位元一样，<code>n * 0 = 0</code> 是一条定理，不是定义。
example (n : Nat) : n * 0 = 0 := by
  exact Nat.mul_zero n
