import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. Principal Ideal Singlet State & Projection Operators
#    P1 + P2 = I, norm-preserving 1/sqrt(2) = cos(pi/4)
# ==========================================
psi = np.array([0.0, 1.0, -1.0, 0.0], dtype=np.complex128) / np.sqrt(2.0)

sigma_z = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=np.complex128)
sigma_x = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.complex128)
I2 = np.eye(2, dtype=np.complex128)

def proj_op(theta_rad):
    """Rotation-aligned orthogonal projection operator in the P1/P2 plane."""
    return np.cos(theta_rad) * sigma_z + np.sin(theta_rad) * sigma_x

def correlation(theta_a_deg, theta_b_deg):
    """E(theta_a, theta_b) = <Psi| sigma(theta_a) ⊗ sigma(theta_b) |Psi>"""
    op = np.kron(proj_op(np.deg2rad(theta_a_deg)), proj_op(np.deg2rad(theta_b_deg)))
    return float(np.real(np.vdot(psi, op @ psi)))

def marginal_B(theta_b_deg):
    """Node B expectation value independent of node A (no intentional control signal)."""
    op = np.kron(I2, proj_op(np.deg2rad(theta_b_deg)))
    return float(np.real(np.vdot(psi, op @ psi)))

# ==========================================
# 2. Verify CHSH Score at pi/4 (45 deg) Symmetry Angles
# ==========================================
a, a_prime = 0.0, 90.0
b, b_prime = 45.0, 135.0

E_ab   = correlation(a, b)
E_abp  = correlation(a, b_prime)
E_apb  = correlation(a_prime, b)
E_apbp = correlation(a_prime, b_prime)

S = abs(E_ab - E_abp + E_apb + E_apbp)

print("=== CHSH Verification (Non-Metric / Norm-Preserving Projection) ===")
print(f"E(0°,  45°)  = {E_ab:+.6f}  (-1/sqrt(2) = {-1/np.sqrt(2):+.6f})")
print(f"E(0°, 135°)  = {E_abp:+.6f}  (+1/sqrt(2) = {+1/np.sqrt(2):+.6f})")
print(f"E(90°, 45°)  = {E_apb:+.6f}  (-1/sqrt(2) = {-1/np.sqrt(2):+.6f})")
print(f"E(90°,135°)  = {E_apbp:+.6f}  (-1/sqrt(2) = {-1/np.sqrt(2):+.6f})")
print(f"CHSH Score S = {S:.6f}  (2*sqrt(2)  = {2*np.sqrt(2):.6f})")
print(f"Node B marginal <sigma(45°)>_B = {marginal_B(45.0):.6e} (No control signal)")

# ==========================================
# 3. Plot Correlation Curve & CHSH (300 DPI)
# ==========================================
deltas = np.linspace(0, 180, 361)
E_num = [correlation(0.0, d) for d in deltas]
E_exact = -np.cos(np.deg2rad(deltas))

# Classical linear bound for comparison (triangle-wave style correlation limit)
E_classical = -1.0 + (2.0 * deltas / 180.0)

fig, ax = plt.subplots(figsize=(8, 5), dpi=300)
ax.plot(deltas, E_num, label=r'Algebraic Projection: $-\cos(\theta_a - \theta_b)$', color='#1f77b4', lw=2.5)
ax.plot(deltas, E_classical, '--', label='Classical Linear Limit (CHSH $\\leq 2$)', color='#888888', lw=1.5)

# Highlight ±45° (pi/4) balance points
for ang, lbl in [(45, r'$45^\circ$ ($-1/\sqrt{2}$)'), (135, r'$135^\circ$ ($+1/\sqrt{2}$)')]:
    val = correlation(0.0, ang)
    ax.scatter([ang], [val], color='#d62728', s=65, zorder=5)
    ax.annotate(lbl, xy=(ang, val), xytext=(ang + 5, val - 0.12 if ang == 45 else val + 0.08),
                fontsize=10, color='#d62728', fontweight='bold')

ax.axhline(0, color='black', lw=0.8, alpha=0.5)
ax.set_title('Non-Metric Bell Correlation via Orthogonal Projection ($P_1 + P_2 = I$)\n'
             r'CHSH $S = 4 \times 1/\sqrt{2} = 2\sqrt{2} \approx 2.8284$', fontsize=12, pad=12)
ax.set_xlabel(r'Relative Projection Angle $\theta_b - \theta_a$ (deg)', fontsize=11)
ax.set_ylabel(r'Correlation $E(\theta_a, \theta_b)$', fontsize=11)
ax.set_xlim(0, 180)
ax.set_ylim(-1.15, 1.15)
ax.set_xticks([0, 45, 90, 135, 180])
ax.grid(True, linestyle=':', alpha=0.6)
ax.legend(loc='upper left', frameon=True, fontsize=10)

plt.tight_layout()
output_file = 'bell_cn_projection.png'
plt.savefig(output_file, dpi=300)
plt.show()
print(f"Saved: {output_file}")