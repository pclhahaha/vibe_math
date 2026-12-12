--# id: abs-nonneg
--# title: 绝对值非负
--# lesson: real-analysis
--# lessonTitle: 实分析
--# mode: mathlib
--# imports: Mathlib.Basic.Real.Basic, Mathlib.Tactic.Positivity
--# presets: positivity
--# note: <code>positivity</code> 看到 <code>|x|</code> 就直接给出非负，不需要你拆情况。
example (x : ℝ) : |x| ≥ 0 := by
  positivity
