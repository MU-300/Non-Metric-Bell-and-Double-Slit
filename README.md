# Non-Metric Bell Inequality & Double-Slit Interference  
## 非計量によるベルの不等式と二重スリット干渉の統一的導出

**License:** CC0 1.0 Universal (Public Domain) | **Author:** Moriaki Mizuno (MU-300)  
**Parent Monograph:** [Principal Ideal Cosmology](https://github.com/MU-300/Principal-Ideal-Cosmology)

---

### 1. Overview / 概要

Conventional accounts of Bell's inequality and "non-locality" rely on human-defined spacetime metrics ($g_{\mu\nu}$), spatial distance, and a limiting speed of light. Within **Principal Ideal Cosmology**, these assumptions are replaced by three algebraic rules:

1. **Orthogonal Projection ($P_1 + P_2 = 1$):** Observable states emerge by projecting an algebraic structure onto $P_1$ while rounding off (apoptosis) the remaining $P_2$ degrees of freedom.
2. **Sequential Frame Rate ($C_n$):** Dynamics proceed as discrete, atomic frame updates rather than continuous time.
3. **Norm Preservation ($\pm 45^\circ$ / $\frac{1}{\sqrt{2}}$):** Equal-weight superposition of two orthogonal basis states requires the coefficient $\frac{1}{\sqrt{2}} = \cos(\pi/4)$ to preserve unit norm: $\left(\frac{1}{\sqrt{2}}\right)^2 + \left(\frac{1}{\sqrt{2}}\right)^2 = 1$.

This repository demonstrates—in bottom-up order from **1 node** to **2 nodes**—that single-particle double-slit interference and two-particle Bell correlation ($2\sqrt{2}$) originate from the exact same norm-preserving projection geometry.

---

### 2. Response to Key Questions / 質問に対する回答

#### English

> **Q1. Are Bell's inequality and "non-locality" concepts that inherently presuppose spacetime metrics ($g_{\mu\nu}$), distance, and the speed of light?**  
> **A1.** The mathematical derivation of Bell's inequality (e.g., CHSH) requires no metric—only realism and statistical independence. However, the physical interpretation of "non-locality" (forbidding superluminal influences across distance) depends directly on spacetime metrics ($g_{\mu\nu}$). Under a discrete sequential frame rate ($C_n$), the "speed of light" constraint is replaced by atomic frame updates and orthogonal projection ($P_1 + P_2 = 1$).

> **Q2. Why does $2\sqrt{2}$ appear, and how does it connect to double-slit interference without metrics?**  
> **A2.** The coefficient $\frac{1}{\sqrt{2}} = \cos(\pi/4)$ ($\pm 45^\circ$ decomposition) is the unique factor that **preserves the norm** under equal-weight superposition of orthogonal states. Both single-particle double-slit interference and two-particle entanglement arise from this same geometry. Bundling two nodes into a single principal-ideal singlet state yields the pure angular correlation $-\cos(\theta_a - \theta_b)$, whose CHSH sum at the $\pi/4$ symmetry angles is $4 \times \frac{1}{\sqrt{2}} = 2\sqrt{2}$.

> **Q3. If two nodes share a single principal ideal ($P_2$), why is intentional control signaling impossible?**  
> **A3.** Under a sequential frame rate ($C_n$), projection onto $P_1$ (and apoptosis of $P_2$) is an atomic, irreversible update within the same frame. There is no intermediate frame or channel for one node's setting ($\theta_a$) to overwrite the other node's distribution. Correlation (synchronization) emerges from the shared ideal; intentional control signals structurally cannot pass.

#### 日本語

> **Q1. ベルの不等式や「非局所性」は、そもそも空間の距離や時間・光速（計量 $g_{\mu\nu}$）を前提にした概念ではないのか？**  
> **A1.** ベルの不等式（CHSH不等式など）の数学的導出そのものには計量は必須ではなく、実在性と統計的独立性のみが使われています。しかし、「遠く離れた場所へ光速を超えて影響が及ばない（局所性）」という物理的解釈には時空の計量が深く関わっています。連続時間や距離を排し、**逐次フレームレート（ $C_n$ ）** を公理に置く **Principal Ideal Cosmology** では、「光速」の制約は離散フレームごとの更新ルールと直交射影（ $P_1 + P_2 = 1$ ）の代数的な制約に置き換わります。

> **Q2. なぜ $2\sqrt{2}$ という数字が現れ、それが二重スリット干渉とどう同じ背景でつながるのか？**  
> **A2.** 係数 $\frac{1}{\sqrt{2}} = \cos(\pi/4)$（ $\pm 45^\circ$  分解）は、直交する2つの基底を等重みで重ね合わせたときに **ノルムを $1$ に保つ唯一の係数** です。1粒子の二重スリット干渉も、2粒子のベル不等式も、この「ノルムを保つ $\pm 45^\circ$ の幾何学的振幅」という全く同じ背景から生じます。2つのノードを単一の単項イデアル（反対称共有状態）で束ねて角度差の相関 $-\cos(\theta_a - \theta_b)$ をとると、 $\pi/4$  の対称角度において $4 \times \frac{1}{\sqrt{2}} = 2\sqrt{2}$ がそのまま現れます。

> **Q3. 2つのノードが同じ単項イデアル（ $P_2$ ）で束ねられているなら、なぜ一方から他方へ意図的な制御信号を送れないのか？**  
> **A3.** **逐次フレームレート（ $C_n$ ）** のもとでは、 $P_1$  への射影確定（および $P_2$ 自由度の丸め込み・アポトーシス）は同一フレーム内で完結する不可逆な処理だからです。一方の設定（ $\theta_a$ ）が他方の出力統計を割り込んで書き換えるための別経路や中間フレームは存在しません。したがって、同じ単項イデアルに由来する「相関（同期）」は必然的に現れますが、「意図的な制御信号（通信）」が通らないことも構造上必然です。

---

### 3. Step 1: Single-Node Projection (Double-Slit / Malus's Law)
### ステップ1：1ノードの直交射影（二重スリット／マリュスの法則）

For a single node in basis $|0\rangle$ measured along a rotated projection axis at angle $\theta$, the orthogonal projection $P_1 + P_2 = 1$ gives:
- **Expectation value:** $E_1(\theta) = \cos(\theta)$
- **Detection probability / Fringe intensity:** $P_1(\theta) = \frac{1 + \cos(\theta)}{2} = \cos^2\!\left(\frac{\theta}{2}\right)$

At $\theta = 90^\circ$, $P_1 = 0.5$ corresponds to the equalized average (interference washed out). At $\theta = \pm 45^\circ$, the norm-preserving amplitude $\frac{1}{\sqrt{2}}$ appears.

![Single-Node Projection](single_slit_projection.png)

- Script: `single_slit_projection.py`

---

### 4. Step 2: Two-Node Extension (Bell Inequality / CHSH $2\sqrt{2}$)
### ステップ2：2ノードへの拡張（ベル不等式／CHSH $2\sqrt{2}$）

Bundling two nodes $A$ and $B$ into a single principal-ideal singlet state:
$$|\Psi\rangle = \frac{1}{\sqrt{2}}\big(|0\rangle_A |1\rangle_B - |1\rangle_A |0\rangle_B\big)$$
Applying the exact same rotation-aligned orthogonal projections yields:
- **Correlation curve:** $E(\theta_a, \theta_b) = -\cos(\theta_a - \theta_b)$
- **CHSH maximum at $(0^\circ, 90^\circ)$ and $(45^\circ, 135^\circ)$:** $S = 4 \times \frac{1}{\sqrt{2}} = 2\sqrt{2} \approx 2.8284$
- **Node $B$ marginal expectation:** $\langle \sigma(\theta_b) \rangle_B = 0$ (independent of $\theta_a$; no intentional control signal)

(Note: While the curve diverges maximally from the classical linear bound at $\theta = \arcsin(2/\pi) \approx 39.5^\circ$ and $140.5^\circ$, the 4-term symmetric CHSH score reaches its maximum at the $45^\circ$ / $135^\circ$ balance points.)*

![Bell Correlation](bell_cn_projection.png)

- Script: `bell_cn_projection.py`

---

### 5. Scope & License / 適用範囲とライセンス

- This repository is published **AS-IS** as a scale-free, metric-free algebraic model under **CC0 1.0 Universal**.
- No physical units ($m, s, c, g_{\mu\nu}$) are assumed or derived.
