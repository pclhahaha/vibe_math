# 语义审计队列（按风险排序）

共 80 条。判读时只看「陈述是否成立 / 是否缺前提 / 是否有冠名错误」。

1. **content/band-structure.html** §五、教科书例题 2——一个真实的一维势：算带隙  `score=9` (近似值,含数值等式,冠名陈述,长公式,数值不等式)
   - 上下文：…界处的自由电子能量（带隙的中心位置）。 在 \(k=\pi/a\) 处，\(E_k^0=\hbar^2 k^2/2m\)： <div class="formula display"
   - 公式：`E_k^0=\frac{\hbar^2}{2m}\left(\frac{\pi}{a}\right)^2=\frac{1.113\times10^{-68}\,(7.85\times10^9)^2}{2\times9.11\times10^{-31}}\,\mathrm{J}\approx2.35\,\mathrm{eV}`
2. **content/bifurcation.html** §六、关键公式  `score=9` (近似值,含数值等式,量词/无穷,冠名陈述)
   - 上下文：…口（如 r=1+√8 周期 3 窗口），窗口内倍周期级联重演——分岔图是"分形的"（把窗口放大又见分岔图）。 六、关键公式 <div class="formula display"
   - 公式：`r_1=3,\ r_2=1+\sqrt6\approx3.4495,\ r_3\approx3.5441,\ldots\ r_\infty\approx3.5699457`
3. **content/fractal.html** §一、一个具体问题——Koch 雪花的周长和面积：无限长的线怎么包住有限的雪  `score=9` (近似值,含数值等式,量词/无穷,长公式,数值不等式)
   - 上下文：… 雪花 。我们用具体数字盯着它看。 周长。 设初始三角形边长为 1：每条边每步变成 4 条长度为原来的 1/3 的边。所以 <div class="formula display"
   - 公式：`P_0=3,\qquad P_n=3\cdot\left(\tfrac43\right)^n\qquad\Longrightarrow\quad P_1=4,\ P_2=\tfrac{16}{3}\approx5.33,\ P_3=\tfrac{64}{9}\approx7.11,\ \dots\to\infty`
4. **content/functional-analysis.html** §〇、开场问题——"无穷多个坐标"的向量，怎么算长度？  `score=9` (近似值,含数值等式,量词/无穷,冠名陈述)
   - 上下文：…,2) 的长度是 √5，你一眼会算。现在看这个"无穷坐标"的向量： 它该有多长？最自然的答案是把"勾股定理"推广到无穷项： <div class="formula display"
   - 公式：`\|x\|_2=\sqrt{\sum_{n=1}^{\infty}\frac{1}{n^2}}=\sqrt{\frac{\pi^2}{6}}\approx 1.28.`
5. **content/zeta.html** §十五、关键公式  `score=9` (近似值,含数值等式,量词/无穷,冠名陈述)
   - 上下文：… ρ =x σ e it log x ，σ 越小则振幅 x σ 衰减越快，主项 Li(x) 越"说了算"。 十五、关键公式 <div class="formula display"
   - 公式：`\zeta(2)=\frac{\pi^2}{6}\approx 1.644934,\qquad \zeta(1)=\infty`
6. **content/brownian-motion.html** §二、Einstein 的推导——为什么 ⟨x²⟩=2Dt 证明原子存在  `score=8` (近似值,含数值等式,冠名陈述,长公式)
   - 上下文：…。 花粉 r=10⁻⁶ m，水在 300 K 下 η≈10⁻³ Pa·s，k=1.38×10⁻²³ J/K。 ① 算 D： <div class="formula display"
   - 公式：`D=\frac{1.38\times10^{-23}\times300}{6\pi\times10^{-3}\times10^{-6}}=\frac{4.14\times10^{-21}}{1.885\times10^{-8}}\approx2.2\times10^{-13}\ \text{m}^2/\text{s}.`
7. **content/clt.html** §二、先直觉后严格——两条定理的证明骨架  `score=8` (含数值等式,量词/无穷,冠名陈述,长公式,数值不等式)
   - 上下文：…（证明只需三行）。 设 X₁,…,X_n iid，期望 μ、方差 σ²<∞。由 Markov/Chebyshev 不等式： <div class="formula display"
   - 公式：`P\bigl(|\bar X_n-\mu|\ge\varepsilon\bigr)\ \le\ \frac{\operatorname{Var}(\bar X_n)}{\varepsilon^{2}}=\frac{\sigma^{2}}{n\varepsilon^{2}}\xrightarrow{n\to\infty}0`
8. **content/cmb.html** §十、关键公式  `score=8` (近似值,含数值等式,冠名陈述,长公式)
   - 上下文：…照片有点糊）、前景污染（信号上蒙着灰）。读懂这三条，才算真的读懂 CMB 观测——也才不会被"发现"冲昏头。 十、关键公式 <div class="formula display"
   - 公式：`u_\gamma=aT^4,\ a=7.566\times10^{-16}\,\mathrm{J\,m^{-3}K^{-4}};\qquad n_\gamma\approx411\,\mathrm{cm^{-3}};\qquad \eta=\frac{n_b}{n_\gamma}\approx6\times10^{-10}`
9. **content/cmb.html** §十、关键公式  `score=8` (近似值,含数值等式,冠名陈述,长公式)
   - 上下文：…-3}};\qquad \eta=\frac{n_b}{n_\gamma}\approx6\times10^{-10}"> <div class="formula display"
   - 公式：`\ell_{\mathrm{peak1}}\approx200\;\Rightarrow\;\Omega_k\approx0;\qquad \frac{\Delta T}{T}=\frac13\Phi\ (\text{Sachs--Wolfe});\qquad r=\frac{P_T}{P_S}\;<0.036\ (\text{BICEP/Keck 2021`
10. **content/electromagnetism.html** §四、从库仑定律到 Maxwell 方程组  `score=8` (近似值,含数值等式,冠名陈述,长公式)
   - 上下文：…）放在球心，取半径 R = 0.50 m 的球面，计算电场通量 ∮E·dS。库仑定律保证球面上处处 E 沿径向、大小相等： <div class="formula display"
   - 公式：`\oint\mathbf{E}\cdot d\mathbf{S}=E\oint dS=\frac{q}{4\pi\varepsilon_0 R^2}\times4\pi R^2=\frac{q}{\varepsilon_0}=\frac{2.0\times10^{-9}}{8.85\times10^{-12}}\approx226\,\mathrm{N\cd`
11. **content/feynman-diagram.html** §五、教科书例题 3——真空极化：α 从 1/137 跑到 1/128  `score=8` (近似值,含数值等式,冠名陈述,长公式)
   - 上下文：…这一事实在 LHC 的所有电弱精度计算中都要用到。 第 5 步：Landau 极点——预言这套公式何时失效。 令分母为零： <div class="formula display"
   - 公式：`1-\frac{\alpha}{3\pi}\log\frac{Q^2}{m_e^2}=0\ \Longrightarrow\ Q_{\mathrm{pole}}=m_e\,e^{\,3\pi/2\alpha}\approx0.511\,\mathrm{MeV}\cdot e^{645}\approx10^{277}\,\mathrm{GeV}`
12. **content/fourier-series.html** §七、关键公式  `score=8` (含数值等式,量词/无穷,冠名陈述,长公式,数值不等式)
   - 上下文：…"分散"在频域，反之亦然。这和量子力学的 Δx·Δp≥ħ/2 是同一个数学现象——位置和动量互为傅里叶变换。 七、关键公式 <div class="formula display"
   - 公式：`f(x)=\frac{a_0}{2}+\sum_{n=1}^{\infty}\left(a_n\cos nx+b_n\sin nx\right),\qquad a_n=\frac{1}{\pi}\int_{-\pi}^{\pi}f(x)\cos(nx)dx,\ b_n=\frac{1}{\pi}\int_{-\pi}^{\pi}f(x)\sin(nx)dx`
13. **content/gravitational-lens.html** §〇、开场问题——太阳有多重？用一块 1.75″ 的偏折角称出来  `score=8` (近似值,含数值等式,冠名陈述,长公式)
   - 上下文：…kg，b=R☉=6.963×10⁸ m，G=6.674×10⁻¹¹ m³kg⁻¹s⁻²，c=2.998×10⁸ m/s）： <div class="formula display"
   - 公式：`\alpha=\frac{4\times6.674\times10^{-11}\times1.989\times10^{30}}{(2.998\times10^8)^2\times6.963\times10^8}=8.49\times10^{-6}\ \text{rad}\approx1.75''`
14. **content/harmonic-oscillator.html** §六、完整例题3：这台弹簧的具体能级与跃迁辐射  `score=8` (近似值,含数值等式,冠名陈述,长公式)
   - 上下文：…：这台弹簧的具体能级与跃迁辐射 把前面两条公式落到具体数字上。 第1步：能级数值。 由 ħω≈1.04×10⁻¹⁴ eV： <div class="formula display"
   - 公式：`E_0=\tfrac12\hbar\omega\approx5.2\times10^{-15}\ \mathrm{eV},\quad E_1=\tfrac32\hbar\omega\approx1.56\times10^{-14}\ \mathrm{eV},\quad E_2=\tfrac52\hbar\omega\approx2.60\times10^{-`
15. **content/high-dim-geometry.html** §二、先直觉后严格——为什么质量"贴边"：一个积分就能懂  `score=8` (近似值,含数值等式,量词/无穷,长公式)
   - 上下文：…维球内半径为 r 的球占总体积的 (r/1)^d。于是"半径 ≤1−ε"的体积分额是 (1−ε)^d ≈ e^{−εd}： <div class="formula display"
   - 公式：`\frac{\operatorname{Vol}(B_{(1-\varepsilon)})}{\operatorname{Vol}(B_{1})}=(1-\varepsilon)^{d}\approx e^{-\varepsilon d}\xrightarrow{d\to\infty}0\qquad(\text{任意固定的 }\varepsilon>0)`
16. **content/ising-model.html** §四、二维 Ising——Onsager 的精确解（1944）与具体磁化数字（完整  `score=8` (近似值,含数值等式,冠名陈述,长公式)
   - 上下文：…有真正的相变，而 1944 年 Onsager 给出了自由能的 闭型精确解 ——被称为"统计力学的费马大定理"。核心结果： <div class="formula display"
   - 公式：`\sinh(2\beta_c J)=1\;\Longrightarrow\; k_B T_c=\frac{2J}{\ln(1+\sqrt2)}\approx 2.269\,J,\qquad M=\big[1-\sinh^{-4}(2\beta J)\big]^{1/8}\ (T<T_c)`
17. **content/nuclear-physics.html** §四、教科书例题 2——用半经验公式算铁-56：结合能曲线为什么在 A≈56 封顶  `score=8` (近似值,含数值等式,冠名陈述,数值不等式)
   - 上下文：…es\frac{650}{3.826}=121.3\,\mathrm{MeV}"> 第 2 步：求和。 <div class="formula display"
   - 公式：`\frac{B}{A}=\frac{490.6}{56}\approx8.76\,\mathrm{MeV}/\text{核子}\quad(\text{实验 }8.79,\ \text{误差}\lesssim0.4\%)`
18. **content/nuclear-physics.html** §十一、关键公式  `score=8` (近似值,含数值等式,冠名陈述,长公式)
   - 上下文：…速检验）、定位+千新星（r-过程验证）、潮汐形变（EoS 约束）。多信使天文学由此成为重元素起源的裁定者。 十一、关键公式 <div class="formula display"
   - 公式：`R=r_0A^{1/3},\ r_0\approx1.2\,\mathrm{fm};\qquad \rho_{\mathrm{nuc}}\approx2.3\times10^{17}\,\mathrm{kg/m^3};\qquad m\approx\frac{\hbar}{rc}\;\Rightarrow\;m_\pi\approx140\,\mathrm{`
19. **content/optics.html** §十三、关键公式  `score=8` (近似值,含数值等式,冠名陈述,长公式)
   - 上下文：…iv> <div class="formula display"
   - 公式：`\nabla^2\mathbf E-\mu_0\varepsilon_0\partial_t^2\mathbf E=0,\quad c=\frac{1}{\sqrt{\mu_0\varepsilon_0}}\approx3\times10^8\,\mathrm{m/s};\qquad P=\varepsilon_0(\chi^{(1)}E+\chi^{(2)`
20. **content/percolation.html** §四、例题 2——临界团簇的分形与普适指数（一步步算完）  `score=8` (近似值,含数值等式,量词/无穷,长公式)
   - 上下文：…相变的标志。 第三步：临界团簇是分形。 在 p=p_c，无穷大团簇尚不存在，但有限团簇的尺寸分布与"质量—半径"满足幂律： <div class="formula display"
   - 公式：`P_p(|C|=k)\sim k^{-\tau}\ (k\to\infty),\qquad \text{质量}\sim \text{半径}^{d_f};\qquad 2\text{D: }\tau=\tfrac{187}{91}\approx2.055,\ d_f=\tfrac{91}{48}\approx1.896`
21. **content/probability.html** §十一、工作题  `score=8` (近似值,含数值等式,冠名陈述,数值不等式)
   - 上下文：…) = 25，σ = 5。由 Lindeberg–Lévy CLT，标准化变量 (S−50)/5 渐近服从 N(0,1)： <div class="formula display"
   - 公式：`P(40\le S\le 60)=P\left(\frac{40-50}{5}\le\frac{S-50}{5}\le\frac{60-50}{5}\right)\approx\Phi(2)-\Phi(-2)`
22. **content/real-analysis.html** §十、关键公式  `score=8` (含数值等式,量词/无穷,冠名陈述,长公式,数值不等式)
   - 上下文：…g 罩住）与一致收敛的条件（同一条 ε 管道）都指向同一类直觉： 不让函数在某个地方"爆掉" ，交换才安全。 十、关键公式 <div class="formula display"
   - 公式：`\text{上确界的 }\varepsilon\text{-刻画}:\quad s=\sup A\iff \forall a\in A\ a\le s,\ \text{且 }\forall\varepsilon>0\ \exists a\in A:\ s-\varepsilon<a`
23. **content/standard-model.html** §四、教科书例题 2——从 v 到质量谱：W 质量与 Yukawa 层次  `score=8` (近似值,含数值等式,冠名陈述,长公式)
   - 上下文：…，而是"真空值 v 乘上耦合 y_f"——每个费米子质量都是它与 Higgs 场的"握手力度"。 第 2 步：代入三个数。 <div class="formula display"
   - 公式：`y_e=\frac{1.414\times0.511}{246\,220}\approx2.9\times10^{-6},\qquad y_\tau=\frac{1.414\times1\,777}{246\,220}\approx1.0\times10^{-2},\qquad y_t=\frac{1.414\times172\,700}{246\,220}`
24. **content/standard-model.html** §十三、关键公式  `score=8` (近似值,含数值等式,冠名陈述,长公式)
   - 上下文：…"最精确预言"在重轻子处出现裂缝。是统计涨落、还是新物理的第一扇门？2025–2026 的数据将给出裁决。 十三、关键公式 <div class="formula display"
   - 公式：`m_f=\frac{y_f v}{\sqrt2},\quad v\approx246.22\,\mathrm{GeV};\qquad m_W=\frac{gv}{2}\approx80.4\,\mathrm{GeV},\quad m_Z=\frac{\sqrt{g^2+g'^2}\,v}{2}\approx91.2\,\mathrm{GeV}`
25. **content/twin-prime.html** §九、关键公式  `score=8` (近似值,含数值等式,冠名陈述,数值不等式)
   - 上下文：…奇偶性问题，筛法结构上够不到。 九、关键公式 <div class="formula display"
   - 公式：`B=\sum_{(p,p+2)}\left(\frac1p+\frac1{p+2}\right)\approx 1.90216\quad(\text{Brun 常数，收敛})`
26. **content/additive-combinatorics.html** §〇、直觉入门——把集合"加上自己"：膨胀的方式泄露集合的结构  `score=7` (近似值,含数值等式,冠名陈述)
   - 上下文：…在算术结构里（Freiman 定理）；和集"大" ⟺ A 像随机集。加性组合学就是研究这张"结构 ↔ 膨胀"对偶表的学问。 <div class="formula display"
   - 公式：`|A+A|=2|A|-1\ (\text{最小，}A\text{ 为等差})\qquad |A+A|\approx\frac{|A|(|A|+1)}{2}\ (\text{最大，}A\text{ 随机})`
27. **content/bifurcation.html** §六、关键公式  `score=7` (近似值,含数值等式,冠名陈述)
   - 上下文：…口（如 r=1+√8 周期 3 窗口），窗口内倍周期级联重演——分岔图是"分形的"（把窗口放大又见分岔图）。 六、关键公式 <div class="formula display"
   - 公式：`\delta=\lim\frac{r_{n+1}-r_n}{r_{n+2}-r_{n+1}}\approx4.6692;\qquad \alpha\approx2.5029\ (\text{普适})`
28. **content/cmb.html** §二、教科书例题 2——微波光子海：能量密度、光子数与重子不对称 η  `score=7` (近似值,含数值等式,冠名陈述)
   - 上下文：…Stefan–Boltzmann 定律给出：u_γ = aT⁴，其中 a = 7.566×10⁻¹⁶ J/(m³·K⁴)： <div class="formula display"
   - 公式：`u_\gamma=aT^4=7.566\times10^{-16}\times(2.725)^4=7.566\times10^{-16}\times55.14\approx4.17\times10^{-14}\,\mathrm{J/m^3}`
29. **content/cmb.html** §十、关键公式  `score=7` (近似值,含数值等式,冠名陈述)
   - 上下文：…关键公式 <div class="formula display"
   - 公式：`\frac{\Delta T}{T}=\sum a_{\ell m}Y_{\ell m},\qquad C_\ell=\frac{1}{2\ell+1}\sum_m|a_{\ell m}|^2;\qquad \ell\approx\frac{180^\circ}{\theta}`
30. **content/complex-plane.html** §证明二：全纯 ⇒ 解析（Cauchy 积分公式与幂级数展开）  `score=7` (含数值等式,量词/无穷,冠名陈述,长公式)
   - 上下文：…被积函数趋于 f(z)/(ζ−z)，即得公式。 幂级数展开。 对 |ζ − z₀| = R，几何级数（在边界上一致收敛）： <div class="formula display"
   - 公式：`\frac{1}{\zeta - z} = \frac{1}{\zeta - z_0}\cdot\frac{1}{1 - \frac{z-z_0}{\zeta-z_0}} = \sum_{n=0}^{\infty}\frac{(z-z_0)^n}{(\zeta-z_0)^{n+1}}`
31. **content/contour-integral.html** §十一、关键公式  `score=7` (含数值等式,量词/无穷,冠名陈述,长公式)
   - 上下文：…{(n)}(a)=\frac{n!}{2\pi i}\oint\frac{f(z)}{(z-a)^{n+1}}\,dz"> <div class="formula display"
   - 公式：`\int_{-\infty}^{\infty}\frac{dx}{1+x^2}=\pi,\qquad \int_{-\infty}^{\infty}\frac{\sin x}{x}\,dx=\pi,\qquad \int_0^{2\pi}\frac{d\theta}{a+\cos\theta}=\frac{2\pi}{\sqrt{a^2-1}}\ (a>1)`
32. **content/contour-integral.html** §附六：标准反例——本性奇点与无穷远点的留数  `score=7` (含数值等式,量词/无穷,冠名陈述,数值不等式)
   - 上下文：…rent 系数 c₋₁。 反例 2（无穷远点的留数与定向）。 把 ℙ¹ = ℂ ∪ {∞} 视为流形，无穷远点的留数定义为 <div class="formula display"
   - 公式：`\mathrm{Res}(f,\infty)=-\mathrm{Res}\!\left(\frac{1}{z^2}f\!\left(\frac{1}{z}\right),0\right)`
33. **content/diophantine-approximation.html** §六、关键公式  `score=7` (近似值,含数值等式,冠名陈述)
   - 上下文：…}+q_{n-2}"> <div class="formula display"
   - 公式：`\pi=[3;7,15,1,292,\dots];\qquad \Bigl|\pi-\frac{355}{113}\Bigr|<\frac1{113\cdot33102}\approx2.7\times10^{-7}`
34. **content/electromagnetism.html** §一、电荷和电场——两个电荷之间，隔着真空的力怎么传？  `score=7` (近似值,含数值等式,冠名陈述)
   - 上下文：…力。箭头越密越强，越远越弱（所以距离越远，电荷间的力越小）。 现在用数字感受这个"中间人"的力气。库仑定律是这一切的起点： <div class="formula display"
   - 公式：`F=\frac{1}{4\pi\varepsilon_0}\frac{q_1q_2}{r^2},\qquad \frac{1}{4\pi\varepsilon_0}\approx8.99\times10^9\,\mathrm{N\cdot m^2/C^2}`
35. **content/electromagnetism.html** §一、电荷和电场——两个电荷之间，隔着真空的力怎么传？  `score=7` (近似值,含数值等式,冠名陈述)
   - 上下文：…。 两个各带 q₁ = q₂ = 1.0×10⁻⁶ C（1 微库）的电荷，相距 r = 0.30 m。它们之间的力有多大？ <div class="formula display"
   - 公式：`F=8.99\times10^9\times\frac{(1.0\times10^{-6})^2}{(0.30)^2}=8.99\times10^9\times\frac{10^{-12}}{9\times10^{-2}}\approx0.10\,\mathrm{N}`
36. **content/entropy.html** §五、Shannon 信息熵：同一个公式，另一种单位  `score=7` (近似值,含数值等式,冠名陈述)
   - 上下文：…。 取 p=(½, ¼, ⅛, ⅛)，第二节已算过 log₂ 底：H = 1.75 bit。现在换成 e 为底（nat）： <div class="formula display"
   - 公式：`H=\tfrac12\ln 2+\tfrac14\ln 4+\tfrac18\ln 8+\tfrac18\ln 8\approx 0.3466+0.3466+0.2599+0.2599=1.2130\ \text{nat}`
37. **content/feynman-diagram.html** §八、关键公式  `score=7` (近似值,含数值等式,冠名陈述)
   - 上下文：…section> 八、关键公式 <div class="formula display"
   - 公式：`\alpha(Q^2)=\frac{\alpha(0)}{1-\frac{\alpha(0)}{3\pi}\log\frac{Q^2}{m_e^2}+\cdots},\qquad \alpha(m_Z^2)\approx\frac{1}{128}`
38. **content/fourier-series.html** §二、完整例题 1：算 f(x) = x 的傅里叶系数——把公式真正用起来  `score=7` (含数值等式,量词/无穷,冠名陈述,数值不等式)
   - 上下文：… = x 是奇函数，cos nx 是偶函数，乘积 x·cos(nx) 是奇函数，在对称区间 [−π,π] 上积分为 0，故 <div class="formula display"
   - 公式：`a_0=\frac{1}{\pi}\int_{-\pi}^{\pi}x\,dx=0,\qquad a_n=\frac{1}{\pi}\int_{-\pi}^{\pi}x\cos(nx)\,dx=0\quad(\forall n\ge 1).`
39. **content/fourier-series.html** §二、完整例题 1：算 f(x) = x 的傅里叶系数——把公式真正用起来  `score=7` (含数值等式,量词/无穷,冠名陈述,数值不等式)
   - 上下文：… 在 x=π 处 sin(nπ)=0、cos(nπ)=(−1)ⁿ；在 x=0 处两项都是 0： 第四步（写级数，并验证）。 <div class="formula display"
   - 公式：`f(x)=x\ \sim\ 2\sum_{n=1}^{\infty}\frac{(-1)^{n+1}}{n}\sin(nx)=2\left(\sin x-\frac{\sin 2x}{2}+\frac{\sin 3x}{3}-\cdots\right).`
40. **content/fourier-series.html** §七、关键公式  `score=7` (含数值等式,量词/无穷,冠名陈述,长公式)
   - 上下文：…os(nx)dx,\ b_n=\frac{1}{\pi}\int_{-\pi}^{\pi}f(x)\sin(nx)dx"> <div class="formula display"
   - 公式：`\text{三角波 }|x|:\ \frac{\pi}{2}-\frac{4}{\pi}\sum_{n\text{ odd}}\frac{\cos nx}{n^2};\qquad \hat{f}(\xi)=\int_{-\infty}^{\infty}f(x)e^{-2\pi i x\xi}\,dx`
41. **content/fourier-series.html** §十、反例：Gibbs 现象与处处发散傅里叶级数  `score=7` (近似值,含数值等式,量词/无穷)
   - 上下文：…Δ=2），部分和在紧邻跳变点 x=0 处过冲。设 x_N = π/(2N) 为部分和 s_N 在跳变点右侧最近的极值点，则 <div class="formula display"
   - 公式：`\lim_{N\to\infty}s_N(x_N)-1=\frac{2}{\pi}\int_0^{\pi}\frac{\sin t}{t}\,dt-1\approx 0.179.`
42. **content/fourier-transform.html** §四、例题 2——卷积定理实操：盒卷积盒 = 三角（一步步算完）  `score=7` (含数值等式,量词/无穷,冠名陈述,长公式)
   - 上下文：…|1_{[−1/2,1/2]}(x)|²dx = 1。频域里"拖尾"的 sinc² 总能量恰为 1——能量不因换域而增减。 <div class="formula display"
   - 公式：`\int_{-\infty}^{\infty}\operatorname{sinc}^{2}\xi\,d\xi=\int_{-\infty}^{\infty}|\hat f(\xi)|^2\,d\xi=\int_{-\infty}^{\infty}|f(x)|^2\,dx=1\qquad(\text{Parseval})`
43. **content/geometric-measure-theory.html** §六、关键公式  `score=7` (近似值,含数值等式,冠名陈述)
   - 上下文：…leming 1960）⟹ Plateau/极小曲面存在性；isoperimetric 不等式的测度论证明。 六、关键公式 <div class="formula display"
   - 公式：`\dim_H(C)=\frac{\ln2}{\ln3}\approx0.631;\qquad \dim_H(\text{Koch})=\frac{\ln4}{\ln3}\approx1.262`
44. **content/geometric-measure-theory.html** §六、关键公式  `score=7` (含数值等式,量词/无穷,冠名陈述,数值不等式)
   - 上下文：…au/极小曲面存在性；isoperimetric 不等式的测度论证明。 六、关键公式 <div class="formula display"
   - 公式：`\text{Frostman: }\dim A>s\iff\exists\mu:\ \mu(B(x,r))\le Cr^{s};\qquad \text{面积公式: }\int_A Jf=\int H^{m}(A\cap f^{-1}y)\,dH^{m}y`
45. **content/goldbach.html** §五、完整例题——三个例子一步步算完  `score=7` (近似值,含数值等式,长公式,数值不等式)
   - 上下文：…89 得 111=3×37 不合格。） 第二步，看 Hardy–Littlewood 的 奇异级数预测 （n 越大越准）： <div class="formula display"
   - 公式：`r(2N)\;\sim\;2C_2\prod_{p\mid N,\ p>2}\frac{p-1}{p-2}\cdot\frac{2N}{(\log 2N)^2},\qquad C_2=\prod_{p>2}\left(1-\frac1{(p-1)^2}\right)\approx 0.66016`
46. **content/higgs-mechanism.html** §四、教科书例题 2——从 G_F 到 v：验证 W、Z 质量  `score=7` (近似值,含数值等式,冠名陈述)
   - 上下文：… \(\overline{\mathrm{MS}}\) 方案下 sin²θ_W≈0.231，这里用质量公式给出树级关系）： <div class="formula display"
   - 公式：`\cos\theta_W=\frac{m_W}{m_Z}=\frac{80.379}{91.188}=0.8815\ \Longrightarrow\ \sin^2\theta_W=1-(0.8815)^2\approx0.223`
47. **content/higgs-mechanism.html** §四、教科书例题 2——从 G_F 到 v：验证 W、Z 质量  `score=7` (近似值,含数值等式,冠名陈述)
   - 上下文：…alpha}=0.3133\)，于是 \(g=e/\sin\theta_W=0.3133/0.4721=0.6636\)： <div class="formula display"
   - 公式：`m_W=\frac{gv}{2}=\frac{0.6636\times246.2}{2}\approx81.7\,\mathrm{GeV}\ (\text{树级})`
48. **content/higgs-mechanism.html** §八、关键公式  `score=7` (近似值,含数值等式,冠名陈述)
   - 上下文：…和 τ 轻子的耦合均被观测到 (>5σ)。这些实验事实的一致程度使 SM Higgs 假说变得几乎不可撼动。 八、关键公式 <div class="formula display"
   - 公式：`V(\phi) = -\mu^2|\phi|^2 + \lambda|\phi|^4,\qquad \lambda\approx0.129,\quad \mu\approx88.6\,\mathrm{GeV}`
49. **content/abstract-algebra.html** §第5章 子群、陪集与 Lagrange 定理——怎么"数"一个群  `score=4` (含数值等式,冠名陈述)
   - 上下文：…射由消去律（gh₁=gh₂ ⟹ h₁=h₂）。故 |gH|=|H|。 第三步：合并计数。设共有 r=[G:H] 个陪集，则 <div class="formula display"
   - 公式：`G = g_1H\sqcup g_2H\sqcup\cdots\sqcup g_rH,\qquad |G|=\sum_{i=1}^{r}|g_iH|=r|H|`
50. **content/additive-combinatorics.html** §六、关键公式  `score=5` (含数值等式,冠名陈述,数值不等式)
   - 上下文：…+1)-AP 的计数像随机（Gowers 2001）——把 Roth 的"傅里叶找结构"推广到任意长 AP。 六、关键公式 <div class="formula display"
   - 公式：`E(A)=\#\{a+b=c+d\}=\sum_s r(s)^2;\qquad E(A)\le |A|^3\ (\text{能量上界})`
51. **content/algebraic-K-theory.html** §三、完整例题 2：K₀(ℤ[√−5]) = ℤ ⊕ ℤ/2——理想类群跳出来  `score=5` (近似值,含数值等式)
   - 上下文：…√−5])。 用 Minkowski 界：K = ℚ(√−5)，判别式 d = −20，n = 2，Minkowski 界 <div class="formula display"
   - 公式：`M=\Big(\frac{4}{\pi}\Big)\frac{2!}{2^2}\sqrt{20}=\frac{2}{\pi}\cdot 2\sqrt5\approx 2.85`
52. **content/algebraic-geometry.html** §三、关键公式  `score=6` (含数值等式,量词/无穷,冠名陈述)
   - 上下文：…何对象。Calabi-Yau 流形 = 弦论紧致化的 6 维内空间。代数几何是 20 世纪数学最深刻的综合。 三、关键公式 <div class="formula display"
   - 公式：`V(I)=\{p:f(p)=0\ \forall f\in I\}`
53. **content/algebraic-number-theory.html** §六、关键公式  `score=4` (含数值等式,冠名陈述)
   - 上下文：…在 Dedekind ζ 函数里（→ ζ ）。BSD 猜想正是这个公式在椭圆曲线上的类比（→ 椭圆曲线 ）。 六、关键公式 <div class="formula display"
   - 公式：`6=2\cdot3=(1+\sqrt{-5})(1-\sqrt{-5});\qquad \mathrm N(a+b\sqrt{-5})=a^{2}+5b^{2}`
54. **content/algebraic-topology-homology.html** §三、关键公式  `score=4` (含数值等式,冠名陈述)
   - 上下文：…、表示论(群上同调H^n(G,M))、李代数(李代数上同调)。∂²=0是数学中最深层、最普适的代数结构之一。 三、关键公式 <div class="formula display"
   - 公式：`H_n(X)=\ker\partial_n/\mathrm{im}\,\partial_{n+1},\qquad \partial^2=0`
55. **content/band-structure.html** §一、为什么周期势会"劈"出带隙——数字与直觉  `score=6` (近似值,含数值等式,长公式)
   - 上下文：…字。铜的电子密度 \(n=8.5\times10^{22}\,\mathrm{cm^{-3}}\)，自由电子气体模型给出： <div class="formula display"
   - 公式：`k_F=(3\pi^2 n)^{1/3}\approx1.36\times10^{10}\,\mathrm{m^{-1}},\qquad E_F=\frac{\hbar^2 k_F^2}{2m}\approx7.0\,\mathrm{eV},\qquad v_F\approx1.6\times10^{6}\,\mathrm{m/s}`
56. **content/bifurcation.html** §六、关键公式  `score=4` (含数值等式,冠名陈述)
   - 上下文：…口（如 r=1+√8 周期 3 窗口），窗口内倍周期级联重演——分岔图是"分形的"（把窗口放大又见分岔图）。 六、关键公式 <div class="formula display"
   - 公式：`x_{n+1}=r x_n(1-x_n);\qquad x^{*}=1-\tfrac1r;\qquad |f'(x^{*})|=|2-r|`
57. **content/bloch-sphere.html** §九、关键公式  `score=5` (含数值等式,冠名陈述,数值不等式)
   - 上下文：…bert空间中做干涉——不是"同时做很多事"，而是在指数大的空间中设计干涉模式使正确答案相长、错误答案相消。 九、关键公式 <div class="formula display"
   - 公式：`\rho = \frac{1}{2}(I + \mathbf{r}\cdot\boldsymbol{\sigma}),\quad |\mathbf{r}|\le 1`
58. **content/boltzmann.html** §五、完整例题 2：简谐振子——几何级数求和，Planck 与能均分  `score=5` (近似值,含数值等式)
   - 上下文：…1）：⟨E⟩ ≈ ħω e −y → 0，系统蜷缩在基态，振动"量子冻结"。高温（y ≪ 1）：e y − 1 ≈ y，故 <div class="formula display"
   - 公式：`\langle E\rangle_1\approx \hbar\omega\,\frac{1}{y}=kT\qquad(\text{能均分定理}).`
59. **content/brownian-motion.html** §四、Wiener 过程——布朗运动的严格数学：为什么连续但不可微？  `score=6` (含数值等式,量词/无穷,冠名陈述)
   - 上下文：…可微？ 这是本课最"反直觉"的定理，答案藏在 二次变差 里。把 [0,t] 切成 n 段，每段 Δ=t/n，算增量平方和： <div class="formula display"
   - 公式：`\sum_{k=1}^{n}\big(W(k\Delta)-W((k-1)\Delta)\big)^2\ \xrightarrow{\ L^2\ }\ t\qquad(n\to\infty).`
60. **content/carnot-cycle.html** §四、完整例题1——1 mol 理想气体，逐段算完 Carnot 循环  `score=5` (近似值,含数值等式)
   - 上下文：…L → V_B = 2 L。逐段计算每一步的 Q 与 W。 步骤 1：等温膨胀 A→B（600 K，V: 1 → 2 L） <div class="formula display"
   - 公式：`Q_h=nRT_h\ln\frac{V_B}{V_A}=8.314\times 600\times\ln 2\approx 3458\ \mathrm{J},\qquad W_1=Q_h\approx 3458\ \mathrm{J},\quad \Delta U_1=0`
61. **content/category-theory-adjoint.html** §五、证明——左伴随保余极限，右伴随保极限  `score=3` (冠名陈述,长公式)
   - 上下文：…的极限。 证明（以 G 保乘积为例；其余极限照抄）。 设 (Y_i) 在 𝒟 中有乘积。对任意 X ∈ 𝒞 有自然同构链： <div class="formula display"
   - 公式：`\mathrm{Hom}_{\mathcal{C}}(X,G(\prod_i Y_i))\cong\mathrm{Hom}_{\mathcal{D}}(FX,\prod_i Y_i)\cong\prod_i\mathrm{Hom}_{\mathcal{D}}(FX,Y_i)\cong\prod_i\mathrm{Hom}_{\mathcal{C}}(X,GY`
62. **content/classical-mechanics.html** §二、运动方程——给定初始条件，预言未来  `score=5` (近似值,含数值等式)
   - 上下文：…第 1 步，写受力与运动方程。重力竖直向下，水平方向无外力： 第 2 步，分解初速得到初始条件（45° 时两个分量相等）： <div class="formula display"
   - 公式：`v_{0x}=v_0\cos45^\circ=20\times\tfrac{\sqrt2}{2}\approx14.1\,\mathrm{m/s},\qquad v_{0y}=v_0\sin45^\circ\approx14.1\,\mathrm{m/s}`
63. **content/clt.html** §二、先直觉后严格——两条定理的证明骨架  `score=6` (含数值等式,量词/无穷,冠名陈述)
   - 上下文：…{itX}] 为 X 的特征函数（就是分布的傅里叶变换！）。和的标准化 Z_n=(S_n−nμ)/(σ√n) 的特征函数是 <div class="formula display"
   - 公式：`\varphi_{Z_n}(t)=\Bigl[\varphi\Bigl(\frac{t}{\sigma\sqrt n}\Bigr)e^{-it\mu/\sigma\sqrt n}\Bigr]^{n}\xrightarrow{n\to\infty} e^{-t^{2}/2}`
64. **content/cmb.html** §一、教科书例题 1——从 3000 K 到 2.725 K：红移、温度与宇宙年龄  `score=6` (近似值,含数值等式,长公式)
   - 上下文：….08×10⁻⁴、Ω_m = 0.315、H₀ = 67.4 km/s/Mpc（H₀ = 2.18×10⁻¹⁸ s⁻¹）： <div class="formula display"
   - 公式：`t_{\mathrm{rec}}=\frac{2}{3}\times25.9\,\mathrm{Gyr}\times2.74\times10^{-5}\approx4.7\times10^5\,\mathrm{yr}\approx47\ \text{万年}\ (\text{物质主导近似})`
65. **content/combinatorics.html** §四、容斥原理：多算了就补回来  `score=5` (含数值等式,冠名陈述,数值不等式)
   - 上下文：… 一般形式写出来，就是那行"加加减减"的公式。先看直观形式，把每个元素的净贡献写成"它被多少个 k 元交计入、符号如何"： <div class="formula display"
   - 公式：`\left|\bigcup_{i=1}^n A_i\right|=\sum_{k=1}^n(-1)^{k+1}\sum_{1\le i_1<\cdots<i_k\le n}\left|\bigcap_{j=1}^k A_{i_j}\right|`
66. **content/commutative-algebra.html** §十三、证明——局部化与素理想对应  `score=5` (含数值等式,冠名陈述,长公式)
   - 上下文：…从而由有限个方程定义。 十三、证明——局部化与素理想对应 定理（素理想对应）。 设 R 为环，S⊆R 为乘法闭子集。则映射 <div class="formula display"
   - 公式：`\{\mathfrak p\lhd R : \mathfrak p\cap S=\varnothing\} \longleftrightarrow \{\mathfrak q\lhd S^{-1}R\},\qquad \mathfrak p\mapsto S^{-1}\mathfrak p,\ \ \mathfrak q\mapsto \mathfrak q`
67. **content/complex-dynamics.html** §六、关键公式  `score=6` (含数值等式,量词/无穷,冠名陈述)
   - 上下文：…猜想——均未解决（Lyubich 1990s 证明双曲参数在 M 内部稠密、且 M 在双曲参数处局部连通）。 六、关键公式 <div class="formula display"
   - 公式：`G(c)=\lim_{n\to\infty}\frac{1}{2^{n}}\log^{+}|f_c^{n}(0)|;\qquad |z_n|>2\Rightarrow\text{逃逸}`
68. **content/complex-plane.html** §八、欧拉公式——为什么 e^{iθ} 就是旋转（完整推演）  `score=6` (含数值等式,冠名陈述,长公式,数值不等式)
   - 上下文：…=−i、i⁴=1、i⁵=i（四个一轮回）： 第三步：把实部、虚部分开摆成两队。 含 i 的项归一边，不含 i 的归另一边： <div class="formula display"
   - 公式：`e^{i\theta}=\left(1-\frac{\theta^2}{2!}+\frac{\theta^4}{4!}-\cdots\right)+i\left(\theta-\frac{\theta^3}{3!}+\frac{\theta^5}{5!}-\cdots\right)`
69. **content/contour-integral.html** §六、留数——为什么"绕一圈"只在乎奇点处的一个系数？  `score=6` (含数值等式,量词/无穷,冠名陈述)
   - 上下文：…本性奇点 。 绕一圈后逐项只剩 c₋₁。 用单条积分公式 ∮ (z−a)ⁿ dz = 2πi·δ n,−1 （例题 1）： <div class="formula display"
   - 公式：`\oint f(z)\,dz=\sum_{n=-\infty}^{\infty}c_n\oint(z-a)^n\,dz=c_{-1}\cdot 2\pi i`
70. **content/convex-geometry.html** §一、一个具体问题——两个凸体"加起来"，体积怎么变？  `score=5` (近似值,含数值等式)
   - 上下文：…：四个角各被半径为 1 的四分之一圆替换，面积 = 4 + 8 + π = 12 + π ≈ 15.14。现在比较两个数： <div class="formula display"
   - 公式：`\sqrt{\mathrm{vol}(A+B)}=\sqrt{12+\pi}\approx 3.89,\qquad \sqrt{4}+\sqrt{\pi}=2+1.77=3.77`
71. **content/convex-optimization.html** §六、关键公式  `score=5` (含数值等式,冠名陈述,数值不等式)
   - 上下文：…、互补松弛）刻画最优。 LP 复杂度： 单纯形实用但最坏指数；椭圆法（1979）/内点法（1984）多项式。 六、关键公式 <div class="formula display"
   - 公式：`x_{k+1}=x_k-\eta\nabla f(x_k);\qquad \text{光滑凸: }f(x_k)-f^{*}\le\frac{L\|x_0-x^{*}\|^2}{2k}`
72. **content/cryptography.html** §六、关键公式  `score=4` (含数值等式,冠名陈述)
   - 上下文：…/广播攻击、Coppersmith）、签名需哈希+PSS；随机数质量差会导致共享素数（批量 GCD 攻击）。 六、关键公式 <div class="formula display"
   - 公式：`n=pq,\quad \varphi(n)=(p-1)(q-1),\quad ed\equiv1\pmod{\varphi(n)}`
73. **content/curvature.html** §三、完整例题一——平面、球面、圆柱、马鞍面：一步步算 K 与 H  `score=4` (含数值等式,冠名陈述)
   - 上下文：… 与 H 把第二节的公式对四个具体曲面逐个跑一遍。 例 1：平面。 每个方向的法曲率都是 0，故 κ₁ = κ₂ = 0。 <div class="formula display"
   - 公式：`K = 0\cdot 0 = 0,\qquad H = 0`
74. **content/derivative.html** §六、关键公式  `score=4` (含数值等式,冠名陈述)
   - 上下文：…。 高阶导数与泰勒： f″ 是曲率信息；泰勒多项式 f(a)+f′(a)(x−a)+… 用导数逐阶逼近函数。 六、关键公式 <div class="formula display"
   - 公式：`f'(a)=\lim_{h\to0}\frac{f(a+h)-f(a)}{h};\qquad (x^{n})'=nx^{n-1};\qquad (uv)'=u'v+uv'`
75. **content/determinant.html** §一、一个具体的问题：[[2,1],[1,3]] 把单位正方形变成了面积几的平行四  `score=6` (含数值等式,冠名陈述,长公式,数值不等式)
   - 上下文：…—— 鞋带公式 （shoelace formula，多边形面积 = 相邻点"交叉相乘"之和的一半）——一步步算，绝不跳步： <div class="formula display"
   - 公式：`\begin{aligned}\text{面积}&=\tfrac12\left|(0\cdot1-0\cdot2)+(2\cdot4-1\cdot3)+(3\cdot3-4\cdot1)+(1\cdot0-3\cdot0)\right|\\&=\tfrac12\left|\,0+5+5+0\,\right|=5\end{aligned}`
76. **content/differential-forms.html** §三、例题 1——两个一维积分：恰当形式与面积公式（一步步算完）  `score=4` (含数值等式,冠名陈述)
   - 上下文：…dt + sin t·(−sin t) dt = (cos²t−sin²t)dt = cos 2t dt。 第三步：积分。 <div class="formula display"
   - 公式：`\int_0^\pi \cos 2t\,dt=\Bigl[\tfrac12\sin 2t\Bigr]_0^\pi=0\qquad\blacksquare`
77. **content/differential-topology-morse.html** §四、关键公式  `score=5` (含数值等式,冠名陈述,数值不等式)
   - 上下文：…无法避免碰到它们。于是"找一个 Morse 函数"从不是研究障碍，障碍只在"找一个对称性好、临界点又少的"。 四、关键公式 <div class="formula display"
   - 公式：`c_k\ge b_k,\qquad \sum_i(-1)^i c_i=\chi(M)`
78. **content/diophantine-approximation.html** §四、例题 2——π 的 292：为什么 355/113 误差那么小（一步步算完）  `score=4` (含数值等式,冠名陈述)
   - 上下文：…p_n/q_n| < 1/(q_n·q_{n+1})。355/113 是第 3 个收敛子，q₃=113、q₄=33102： <div class="formula display"
   - 公式：`\Bigl|\pi-\frac{355}{113}\Bigr|<\frac{1}{113\cdot33102}=2.67\times10^{-7}\qquad(\text{实际 }2.6676\times10^{-7})`
79. **content/eigenvectors.html** §四、定义：特征向量与特征值  `score=4` (含数值等式,冠名陈述)
   - 上下文：…值 把第三节的观察写成公式，就是定义： 非零向量 v 满足 A·v = λ·v ，则 v 是特征向量，λ 是对应的特征值。 <div class="formula display"
   - 公式：`A\mathbf{v}=\lambda \mathbf{v},\qquad \mathbf{v}\neq \mathbf{0}`
80. **content/electromagnetism.html** §五、位移电流——从自洽性到物理预测  `score=6` (含数值等式,冠名陈述,长公式,数值不等式)
   - 上下文：…斯韦修正：加入 位移电流 项，使安培定律与电荷守恒自动相容。 验证：取散度，利用 Gauss 定律 ∇·E = ρ/ε₀： <div class="formula display"
   - 公式：`0=\nabla\cdot(\nabla\times\mathbf{B})=\mu_0\nabla\cdot\mathbf{J}+\mu_0\varepsilon_0\frac{\partial}{\partial t}(\nabla\cdot\mathbf{E})=\mu_0\left(\nabla\cdot\mathbf{J}+\frac{\partia`
