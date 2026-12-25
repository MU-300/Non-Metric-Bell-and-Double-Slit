import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. Single-Node State & Orthogonal Projection (P1 + P2 = I)
# ==========================================
state_0 = np.array([1.0, 0.0], dtype=np.complex128)  # Basis |0> (e.g., Slit A)

sigma_z = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=np.complex128)
sigma_x = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.complex128)
I2 = np.eye(2, dtype=np.complex128)

def proj_op_1(theta_rad):
    """Rotation-aligned observable in the P1/P2 plane."""
    return np.cos(theta_rad) * sigma_z + np.sin(theta_rad) * sigma_x

def P1_prob(theta_deg):
    """Detection probability on P1: cos^2(theta/2) = (1 + cos(theta))/2."""
    M = proj_op_1(np.deg2rad(theta_deg))
    P1 = 0.5 * (I2 + M)
    return float(np.real(np.vdot(state_0, P1 @ state_0)))

def expectation_1(theta_deg):
    """Single-node expectation value: <0| sigma(theta) |0> = cos(theta)."""
    M = proj_op_1(np.deg2rad(theta_deg))
    return float(np.real(np.vdot(state_0, M @ state_0)))

# ==========================================
# 2. Numerical Verification at Key Angles
# ==========================================
print("=== Single-Node Projection Verification (Malus's Law / Double-Slit) ===")
for ang in [0, 45, 90, 135, 180]:
    p1 = P1_prob(ang)
    ev = expectation_1(ang)
    print(f"theta = {ang:3d}° | P1 = {p1:.6f}  | E1 = {ev:+.6f}")

# ==========================================
# 3. Plot Side-by-Side: Expectation & Intensity (300 DPI)
# ==========================================
thetas = np.linspace(0, 180, 361)
E1_vals = [expectation_1(t) for t in thetas]
P1_vals = [P1_prob(t) for t in thetas]
E1_linear = 1.0 - (2.0 * thetas / 180.0)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8), dpi=300)

# Left Panel: Expectation Value (directly mirrors Bell's -cos curve)
ax1.plot(thetas, E1_vals, label=r'Projection: $\cos(\theta)$', color='#1f77b4', lw=2.5)
ax1.plot(thetas, E1_linear, '--', label='Linear Reference', color='#888888', lw=1.5)
for ang, lbl in [(45, r'$45^\circ$ ($+1/\sqrt{2}$)'), (135, r'$135^\circ$ ($-1/\sqrt{2}$)')]:
    val = expectation_1(ang)
    ax1.scatter([ang], [val], color='#d62728', s=60, zorder=5)
    ax1.annotate(lbl, xy=(ang, val), xytext=(ang + 5, val + 0.08 if ang == 45 else val - 0.14),
                 fontsize=9.5, color='#d62728', fontweight='bold')
ax1.axhline(0, color='black', lw=0.8, alpha=0.5)
ax1.set_title(r'Single-Node Expectation $E_1(\theta) = \cos(\theta)$', fontsize=11.5)
ax1.set_xlabel(r'Projection Angle / Phase Difference $\theta$ (deg)', fontsize=10.5)
ax1.set_ylabel(r'Expectation $E_1(\theta)$', fontsize=10.5)
ax1.set_xlim(0, 180)
ax1.set_ylim(-1.15, 1.15)
ax1.set_xticks([0, 45, 90, 135, 180])
ax1.grid(True, linestyle=':', alpha=0.6)
ax1.legend(loc='upper right', fontsize=9.5)

# Right Panel: Probability / Interference Intensity (Malus's Law)
ax2.plot(thetas, P1_vals, label=r'$P_1(\theta) = \frac{1+\cos\theta}{2} = \cos^2(\frac{\theta}{2})$',
         color='#2ca02c', lw=2.5)
ax2.scatter([90], [0.5], color='#d62728', s=60, zorder=5)
ax2.annotate(r'$90^\circ$ (50:50)', xy=(90, 0.5), xytext=(98, 0.55),
             fontsize=9.5, color='#d62728', fontweight='bold')
ax2.axhline(0.5, color='gray', lw=0.8, ls='--', alpha=0.6)
ax2.set_title('Double-Slit Fringe / Malus\'s Law Intensity', fontsize=11.5)
ax2.set_xlabel(r'Phase Difference $\theta$ (deg)', fontsize=10.5)
ax2.set_ylabel(r'Detection Probability $P_1(\theta)$', fontsize=10.5)
ax2.set_xlim(0, 180)
ax2.set_ylim(-0.05, 1.08)
ax2.set_xticks([0, 45, 90, 135, 180])
ax2.grid(True, linestyle=':', alpha=0.6)
ax2.legend(loc='upper right', fontsize=9.5)

fig.suptitle(r'Single-Particle Orthogonal Projection ($P_1 + P_2 = I$): '
             r'Same $\pm 45^\circ$ ($1/\sqrt{2}$) Geometry as Bell Correlation',
             fontsize=12.5, y=1.02)

plt.tight_layout()
output_file = 'single_slit_projection.png'
plt.savefig(output_file, dpi=300, bbox_inches='tight')
plt.show()
print(f"Saved: {output_file}")