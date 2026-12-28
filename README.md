# Non-Metric Bell Inequality & Double-Slit Interference  
## 非計量によるベルの不等式と二重スリット干渉の統一的導出

* **Author / 著者:** Moriaki Mizuno (`MU-300`)
* **Framework / 体系:** Principal Ideal Cosmology (単項イデアル宇宙論)
* [![DOI](https://zenodo.org/badge/github/1511864849.svg)](https://doi.org/10.5281/zenodo.25654428)
* [![License: CC0-1.0](https://img.shields.io/badge/License-CC0_1.0-lightgrey.svg)](http://creativecommons.org/publicdomain/zero/1.0/)
* **Disclaimer / 免責事項（無保証）：**  
> This work is provided **"AS IS"**, without warranty of any kind, express or implied, under CC0 1.0 Universal. The author assumes no liability for any damages or consequences arising from the use of this theoretical framework, documents, or simulation code.  
> 本成果物（理論体系・文書・シミュレーションコード）は CC0 1.0 Universal に基づき **「現状有姿（AS IS）」かつ無保証** で提供されます。著者は、本内容の利用または参照によって生じたいかなる損害や結果についても一切の責任を負いません。
## Scope & Axiomatic Boundaries / 適用範囲および公理的境界
> **Axiomatic Foundation / 公理的基盤:**  
> This repository operates strictly within the metric-free framework of **Principal Ideal Cosmology**, anchored by the dual Zero Seat ($P_1 + P_2 + 0 = 1 + 0$, $P_1 P_2 = 0$) and discrete cyclic frame rates $C_n$. See [Scope & Axiomatic Boundaries (0. Axiom of the Zero Seat)](https://github.com/MU-300/MU-300/blob/main/README.md) for full definitions.  
> 本リポジトリは、計量を排した「**Principal Ideal Cosmology**」の体系（ゼロ座の二重性 $P_1 + P_2 + 0 = 1 + 0, \; P_1 P_2 = 0$ および離散フレームレート $C_n$）に基づいています。定義の詳細は親ドキュメントの [Scope 0項（ゼロ座の公理）]([https://mu-300.github.io/Principal-Ideal-Cosmology/](https://github.com/MU-300/MU-300/blob/main/README.md)) を参照してください。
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
### 2. Theoretical Foundations / 理論的基盤と主要命題

#### English

1. **Metric Independence and Sequential Frame Rate ($C_n$)**  
   The mathematical derivation of Bell's inequality (e.g., CHSH) requires no spacetime metric—only realism and statistical independence. By contrast, the conventional physical interpretation of "non-locality" (forbidding superluminal influences across distance) depends directly on spacetime metrics ($g_{\mu\nu}$). Under a discrete sequential frame rate ($C_n$), the "speed of light" constraint is replaced by atomic frame updates and orthogonal projection ($P_1 + P_2 = 1$).

2. **Origin of the $2\sqrt{2}$ Bound and Connection to Double-Slit Interference**  
   The coefficient $\frac{1}{\sqrt{2}} = \cos(\pi/4)$ ($\pm 45^\circ$ decomposition) is the unique factor that preserves unit norm under equal-weight superposition of orthogonal states. Both single-particle double-slit interference and two-particle entanglement arise from this same geometry. Bundling two nodes into a single principal-ideal singlet state yields the pure angular correlation $-\cos(\theta_a - \theta_b)$, whose CHSH sum at the $\pi/4$ symmetry angles is $4 \times \frac{1}{\sqrt{2}} = 2\sqrt{2}$.

3. **Structural Absence of Intentional Control Signaling (No-Signaling)**  
   Under a sequential frame rate ($C_n$), projection onto $P_1$ (and apoptosis of $P_2$) is an atomic, irreversible update within the same frame. There is no intermediate frame or channel for one node's setting ($\theta_a$) to overwrite the other node's distribution. Correlation (synchronization) emerges from the shared ideal; intentional control signals structurally cannot pass.

#### 日本語

1. **計量からの独立性と逐次フレームレート（ $C_n$ ）**  
   ベルの不等式（CHSH不等式など）の数学的導出そのものには計量は必須ではなく、実在性と統計的独立性のみが使われている。一方、「遠く離れた場所へ光速を超えて影響が及ばない（局所性）」という従来の物理的解釈には時空の計量（ $g_{\mu\nu}$ ）が深く関わっている。連続時間や距離を排し、**逐次フレームレート（ $C_n$ ）** を公理に置く **Principal Ideal Cosmology** では、「光速」の制約は離散フレームごとの更新ルールと直交射影（ $P_1 + P_2 = 1$ ）の代数的な制約に置き換わる。

2. **$2\sqrt{2}$ の起源と二重スリット干渉との統一性**  
   係数 $\frac{1}{\sqrt{2}} = \cos(\pi/4)$（ $\pm 45^\circ$ 分解 ）は、直交する2つの基底を等重みで重ね合わせたときに **ノルムを $1$ に保つ唯一の係数** である。1粒子の二重スリット干渉も、2粒子のベル不等式も、この「ノルムを保つ $\pm 45^\circ$ の幾何学的振幅」という全く同じ背景から生じる。2つのノードを単一の単項イデアル（反対称共有状態）で束ねて角度差の相関 $-\cos(\theta_a - \theta_b)$ をとると、 $\pi/4$  の対称角度において $4 \times \frac{1}{\sqrt{2}} = 2\sqrt{2}$ がそのまま現れる。

3. **意図的制御信号の不在（非操作性）の構造的必然性**  
   **逐次フレームレート（ $Cn$ ）** のもとでは、 $P_1$  への射影確定（および $P_2$ 自由度の丸め込み・アポトーシス）は同一フレーム内で完結する不可逆な処理である。一方の設定（ $\theta_a$ ）が他方の出力統計を割り込んで書き換えるための別経路や中間フレームは存在しない。したがって、同じ単項イデアルに由来する「相関（同期）」は必然的に現れるが、「意図的な制御信号（通信）」が通らないことも構造上必然となる。

#### Comparative Summary / 既存理論との比較

##### English

| Aspect | Classical (Local Realism) | Standard Quantum Mechanics | Principal Ideal Cosmology |
| :--- | :--- | :--- | :--- |
| **Normalization** | L1 norm (sum of probabilities)<br>$p_1 + p_2 = 1$ (equal: $\frac{1}{2}$) | L2 norm (sum of squared amplitudes)<br>$\|c_1\|^2 + \|c_2\|^2 = 1$ (equal: $\frac{1}{\sqrt{2}}$) | Geometric/algebraic norm preservation<br>$P_1 + P_2 = 1$ ($\pm 45^\circ / \frac{1}{\sqrt{2}}$) |
| **Meaning of "1"** | Total probability of events (100%) | Total detection probability (Born rule) | Unit element of the principal ideal |
| **Time & Distance** | Continuous metric $g_{\mu\nu}$ and light speed $c$ | Continuous metric $g_{\mu\nu}$ and light speed $c$ | Metric-free; discrete sequential frame rate $C_n$ |
| **Coherence /<br>Phase Sync** | N/A (independent particle behavior) | Phase alignment of waves/particles in continuous spacetime (**coherent**) | **Label unnecessary**: orthogonal projection ($P_1 + P_2 = 1$) from one shared ideal & $C_n$ sync |
| **Origin of Correlation** | Pre-shared script (hidden variables) | Entangled state vector (non-local correlation) | Two-node projections bundled by one principal ideal |
| **Max 2-Node Correlation** | $\|S\| \le 2$ | $\|S\| = 2\sqrt{2} \approx 2.828$<br>(evaluated via CHSH metric) | Reproduces $4 \times \frac{1}{\sqrt{2}} = 2\sqrt{2}$ from $\pm 45^\circ$ projections |
| **No-Signaling** | Subluminal signal constraint | Speed of light + no-signaling theorem (50:50 marginals) | Irreversible projection within the same $C_n$ frame |

##### 日本語

| 比較項目 | 古典論（局所実在論） | 標準的な量子力学 | Principal Ideal Cosmology（本体系） |
| :--- | :--- | :--- | :--- |
| **正規化・保存則** | 確率の和（L1ノルム）<br>$p_1 + p_2 = 1$（等重み $\frac{1}{2}$） | 確率振幅の2乗和（L2ノルム）<br>$\|c_1\|^2 + \|c_2\|^2 = 1$（等重み $\frac{1}{\sqrt{2}}$） | 直交射影のノルム保存（幾何学的・代数的）<br>$P_1 + P_2 = 1$（ $\pm 45^\circ / \frac{1}{\sqrt{2}}$ ） |
| **「1」の解釈** | 起こりうる事象の確率の合計（100%） | 観測される確率の合計（ボルンの規則） | 単項イデアルの単位元（全体構造の保存） |
| **時間・距離の扱い** | 連続時空の計量 $g_{\mu\nu}$ と光速 $c$ | 連続時空の計量 $g_{\mu\nu}$ と光速 $c$ | 計量なし（非計量）・逐次フレームレート $C_n$ |
| **コヒーレンス／<br>位相同期の捉え方** | 概念なし（独立した粒子の振る舞い） | 連続時間・空間で複数の波や粒子の位相が揃う状態（**コヒーレント**） | **ラベル不要**：共有された単項イデアルからの直交射影（ $P_1 + P_2 = 1$ ）と $C_n$ の位相同期 |
| **相関の起源** | 事前共有された台本（隠れた変数） | もつれ状態ベクトル（非局所相関） | 単一の単項イデアルで束ねられた2ノードの射影 |
| **2ノード相関の最大値** | $\|S\| \le 2$ | $\|S\| = 2\sqrt{2} \approx 2.828$<br>（CHSH指標での評価） | $\pm 45^\circ$ の射影和として $4 \times \frac{1}{\sqrt{2}} = 2\sqrt{2}$ を再現 |
| **通信・操作の不可性** | 光速以下の信号伝播による制限 | 光速制限＋無信号定理（marginal 50:50） | 同一フレーム $C_n$ 内の不可逆な射影確定（割り込み経路なし） |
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
