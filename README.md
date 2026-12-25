# Non-Metric Bell Inequality & Double-Slit Interference  
## 非計量によるベルの不等式と二重スリット干渉の統一的導出

* **Author / 著者:** Moriaki Mizuno (`MU-300`)
* **Framework / 体系:** Principal Ideal Cosmology (単項イデアル宇宙論)
* [![License: CC0-1.0](https://img.shields.io/badge/License-CC0_1.0-lightgrey.svg)](http://creativecommons.org/publicdomain/zero/1.0/)
* **Disclaimer / 免責事項（無保証）：**  
> This work is provided **"AS IS"**, without warranty of any kind, express or implied, under CC0 1.0 Universal. The author assumes no liability for any damages or consequences arising from the use of this theoretical framework, documents, or simulation code.  
> 本成果物（理論体系・文書・シミュレーションコード）は CC0 1.0 Universal に基づき **「現状有姿（AS IS）」かつ無保証** で提供されます。著者は、本内容の利用または参照によって生じたいかなる損害や結果についても一切の責任を負いません。
## Scope & Axiomatic Boundaries / 適用範囲および公理的境界

---

### 1. Axiom of Dimensionlessness & Metric-Free Formulation (無次元性および計量排除の公理)
All algebraic operations in this framework—specifically cyclic frame-rate rotation ( $`C_n`$) and orthogonal projection ( $` P_1 + P_2 = 1, \; P_1 P_2 = 0`$)—are strictly defined over **dimensionless, metric-free algebraic structures**. This architecture does not incorporate external physical units (e.g., SI units such as meters, seconds, kilograms, or joules), continuous spacetime metrics, or empirical dimensional constants.
本体系におけるすべての代数的演算――すなわち基本フレームレート $`C_n `$ における離散回転および直交射影（$` P_1 + P_2 = 1, \; P_1 P_2 = 0`$ ）――は、 **物理単位や連続時空の計量を一切排除した純粋な無次元構造** の上で厳密に定義される。メートル、秒、キログラム、ジュールなどの外部計量単位や経験的な次元付き物理定数は本公理系に含まれない。

### 2. Post-Hoc Nature of Physical Scales (物理的スケールの事後性)
Dimensional quantities (length, time, mass, energy) are neither axioms nor derived outputs of this model. Rather, physical scales are *post-hoc* interpretive labels assigned only when an external observer introduces a reference yardstick. Consequently, quantitative fitting to dimensional experimental values is explicitly **out of scope**.
長さ・時間・質量・エネルギーなどの次元を持つ物理量は、本モデルの公理でも導出対象でもない。物理的スケールとは、観測者が外部の参照基準（ものさし）を導入した際に事後的に貼り付けられる解釈ラベルにすぎない。したがって、次元付き実験値への定量的フィッティングは本体系の **適用範囲外（Out of Scope）** とする。

### 3. Criteria for Structural & Topological Evaluation (構造的・トポロジカルな検証基準)
The validity of this framework is evaluated solely by its discrete algebraic consistency and structural invariants across scales:
本体系の正当性は、連続計量値の近似精度ではなく、スケールを超えて保存される以下の離散代数的整合性と構造的不変量のみによって評価される：
* **Symmetry Condensation & Degeneracy:** Allowed branching counts, principal ideal ( $`P_1`$) condensation ratios, and root-system partitions.
  （**対称性の凝縮と縮退：** 許容される分岐数、単項イデアル $`P_1`$ への回収比率、およびルート系の分割構造）
* **Orthogonal Apoptosis & Phase Cancellation:** Elimination of redundant degrees of freedom into $`P_2 `$ and discrete interference/cancellation patterns under $` C_n`$ sampling.
  （**直交アポトーシスと位相相殺：** 余剰自由度の $`P_2 `$ への排出条件、および $` C_n`$ サンプリング下における離散干渉・相殺パターン）
* **Cross-Scale Isomorphism:** Self-similar structural correspondence across distinct physical and informational hierarchies without dimensional rescaling.
  （**階層間同型性：** 次元の再スケーリングを介さない、異なる物理・情報階層間での自己相似的な構造対応）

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
