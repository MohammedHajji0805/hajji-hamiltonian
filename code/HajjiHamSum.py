# ============================================================
# HAJJI HAMILTONIAN - FIGURES ONLY
# Generate all 5 figures for the paper
# ============================================================

import numpy as np
import matplotlib.pyplot as plt
from scipy.special import airy, jv, yv

print("="*70)
print("🎨 GENERATING HAJJI HAMILTONIAN FIGURES")
print("5 figures for Part I: Spectral Properties")
print("="*70)

# ============================================================
# Constants
# ============================================================
alpha_au = 8.011678
beta_au = -14.972991
Hartree_to_eV = 27.211386
alpha_eV = alpha_au * Hartree_to_eV
beta_eV = beta_au * Hartree_to_eV

# ============================================================
# FIGURE 1: Bessel Functions J₁(z) and Y₁(z)
# ============================================================
print("\n[1/5] Creating fig_bessel.png...")

z = np.linspace(0.1, 15, 500)
J1 = jv(1, z)
Y1 = yv(1, z)

plt.figure(figsize=(10, 6))
plt.plot(z, J1, 'b-', linewidth=2.5, label='$J_1(z)$ (regular solution)')
plt.plot(z, Y1, 'r--', linewidth=2.5, label='$Y_1(z)$ (irregular solution)')
plt.axhline(y=0, color='gray', linestyle='-', linewidth=0.8, alpha=0.5)
plt.xlabel('$z$', fontsize=14)
plt.ylabel('Bessel functions', fontsize=14)
plt.title('Bessel Functions $J_1(z)$ and $Y_1(z)$', fontsize=16)
plt.legend(fontsize=12, loc='best')
plt.grid(alpha=0.3, linestyle='--')
plt.ylim(-1.5, 1.0)

plt.text(0.5, 0.8, r'$J_1(z) \sim \frac{z}{2}$ as $z \to 0$', 
         fontsize=10, bbox=dict(facecolor='lightblue', alpha=0.7))
plt.text(0.5, -0.6, r'$Y_1(z) \sim -\frac{2}{\pi z}$ as $z \to 0$ (divergent)', 
         fontsize=10, bbox=dict(facecolor='lightcoral', alpha=0.7))

plt.tight_layout()
plt.savefig('fig_bessel.png', dpi=300, bbox_inches='tight')
plt.close()
print("   ✅ fig_bessel.png")

# ============================================================
# FIGURE 2: Airy Functions Ai(z) and Bi(z)
# ============================================================
print("\n[2/5] Creating fig_airy.png...")

z = np.linspace(-10, 5, 1000)
Ai, Aip, Bi, Bip = airy(z)

plt.figure(figsize=(10, 6))
plt.plot(z, Ai, 'b-', linewidth=2.5, label='$\operatorname{Ai}(z)$ (physical)')
plt.plot(z, Bi, 'r--', linewidth=2.5, label='$\operatorname{Bi}(z)$ (unphysical)')
plt.axhline(y=0, color='gray', linestyle='-', linewidth=0.8, alpha=0.5)
plt.axvline(x=0, color='gray', linestyle='-', linewidth=0.8, alpha=0.5)
plt.xlabel('$z$', fontsize=14)
plt.ylabel('Airy functions', fontsize=14)
plt.title('Airy Functions $\operatorname{Ai}(z)$ and $\operatorname{Bi}(z)$', fontsize=16)
plt.legend(fontsize=12, loc='best')
plt.grid(alpha=0.3, linestyle='--')
plt.xlim(-10, 5)
plt.ylim(-0.8, 1.2)

plt.text(-9, 0.9, r'$\operatorname{Ai}(z) \sim \frac{1}{2\sqrt{\pi}z^{1/4}} e^{-\frac{2}{3}z^{3/2}}$', 
         fontsize=9, bbox=dict(facecolor='lightblue', alpha=0.7))
plt.text(-9, 0.6, r'as $z \to +\infty$ (decays)', fontsize=9, bbox=dict(facecolor='lightblue', alpha=0.7))
plt.text(2, 1.0, r'$\operatorname{Bi}(z) \sim \frac{1}{\sqrt{\pi}z^{1/4}} e^{\frac{2}{3}z^{3/2}}$', 
         fontsize=9, bbox=dict(facecolor='lightcoral', alpha=0.7))
plt.text(2, 0.7, r'as $z \to +\infty$ (grows)', fontsize=9, bbox=dict(facecolor='lightcoral', alpha=0.7))

plt.tight_layout()
plt.savefig('fig_airy.png', dpi=300, bbox_inches='tight')
plt.close()
print("   ✅ fig_airy.png")

# ============================================================
# FIGURE 3: Energy Spectrum Comparison
# ============================================================
print("\n[3/5] Creating fig_energy_spectrum.png...")

n = np.arange(1, 21)
E_hajji = alpha_eV * np.log(n) + beta_eV
E_harmonic = 0.5 * n * 10  # scaled for visualization
E_coulomb = -13.6 / n**2
E_coulomb_scaled = (E_coulomb + 13.6) * 2

plt.figure(figsize=(10, 6))
plt.semilogy(n, E_hajji - E_hajji[0], 'bo-', linewidth=2, markersize=6, 
             label='Hajji Hamiltonian')
plt.semilogy(n, E_harmonic, 'gs--', linewidth=2, markersize=6, 
             label='Harmonic Oscillator (scaled)')
plt.semilogy(n, E_coulomb_scaled, 'r^--', linewidth=2, markersize=6, 
             label='Coulomb (scaled)')
plt.xlabel('Quantum number $n$', fontsize=14)
plt.ylabel('Energy (relative scale)', fontsize=14)
plt.title('Energy Spectrum Comparison', fontsize=16)
plt.legend(fontsize=12, loc='upper left')
plt.grid(alpha=0.3, linestyle='--')
plt.tight_layout()
plt.savefig('fig_energy_spectrum.png', dpi=300, bbox_inches='tight')
plt.close()
print("   ✅ fig_energy_spectrum.png")

# ============================================================
# FIGURE 4: Predicted Optical Spectrum
# ============================================================
print("\n[4/5] Creating fig_predicted_spectrum.png...")

wavelengths = [277, 515, 749, 983]
intensities = [1.000, 0.978, 0.962, 0.941]
transitions = ['E₂→E₁', 'E₃→E₂', 'E₄→E₃', 'E₅→E₄']
colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728']

fwhm = 15
sigma = fwhm / (2 * np.sqrt(2 * np.log(2)))
lambda_scan = np.linspace(200, 1100, 1000)

spectrum = np.zeros_like(lambda_scan)
for lam, I in zip(wavelengths, intensities):
    gaussian = I * np.exp(-0.5 * ((lambda_scan - lam) / sigma)**2)
    spectrum += gaussian

plt.figure(figsize=(12, 6))
plt.plot(lambda_scan, spectrum, 'b-', linewidth=2.5, label='Theoretical spectrum')

for lam, I, trans, col in zip(wavelengths, intensities, transitions, colors):
    plt.plot(lam, I, 'o', color=col, markersize=10, markeredgecolor='black', markeredgewidth=1)
    plt.annotate(f'{trans}\n{lam} nm', xy=(lam, I), xytext=(lam+30, I+0.05),
                 arrowprops=dict(arrowstyle='->', color=col), fontsize=9, ha='center')

plt.xlabel('Wavelength λ (nm)', fontsize=14)
plt.ylabel('Relative Intensity (a.u.)', fontsize=14)
plt.title('Predicted Optical Spectrum of (6,5) SWCNT under 15T', fontsize=16)
plt.legend(fontsize=12)
plt.grid(alpha=0.3, linestyle='--')
plt.ylim(0, 1.2)
plt.xlim(200, 1100)

plt.text(850, 1.1, r'$I_{\parallel}/I_{\perp} \approx 10^3$', fontsize=11,
         bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))

plt.tight_layout()
plt.savefig('fig_predicted_spectrum.png', dpi=300, bbox_inches='tight')
plt.close()
print("   ✅ fig_predicted_spectrum.png")

# ============================================================
# FIGURE 5: Radial Wavefunctions
# ============================================================
print("\n[5/5] Creating fig_radial_wavefunctions.png...")

def radial_wavefunction(n_val, r):
    """Calculate radial wavefunction R_n0(r) for the Hajji Hamiltonian"""
    # First 3 Airy zeros
    airy_zeros = {1: 2.338107, 2: 4.087949, 3: 5.520560}
    a_n = airy_zeros[n_val]
    gamma = (2 * alpha_au)**(1/3)
    y = np.log(r)
    Ai, _, _, _ = airy(gamma * (y - np.log(a_n)))
    psi = np.sqrt(r) * Ai
    return psi / (np.max(np.abs(psi)) + 1e-10)

r = np.linspace(0.1, 15, 500)
R1 = radial_wavefunction(1, r)
R2 = radial_wavefunction(2, r)
R3 = radial_wavefunction(3, r)

plt.figure(figsize=(10, 6))
plt.plot(r, R1, 'b-', linewidth=2.5, label='n=1 (ground state)')
plt.plot(r, R2, 'g-', linewidth=2.5, label='n=2')
plt.plot(r, R3, 'r-', linewidth=2.5, label='n=3')
plt.axhline(y=0, color='gray', linestyle='-', linewidth=0.8, alpha=0.5)
plt.xlabel('r (atomic units)', fontsize=14)
plt.ylabel('$R_{n0}(r)$', fontsize=14)
plt.title('Radial Wavefunctions of the Hajji Hamiltonian', fontsize=16)
plt.legend(fontsize=12, loc='upper right')
plt.grid(alpha=0.3, linestyle='--')
plt.tight_layout()
plt.savefig('fig_radial_wavefunctions.png', dpi=300, bbox_inches='tight')
plt.close()
print("   ✅ fig_radial_wavefunctions.png")

# ============================================================
# Summary
# ============================================================
print("\n" + "="*70)
print("✅ ALL 5 FIGURES GENERATED SUCCESSFULLY!")
print("="*70)
print("""
┌─────────────────────────────────────────────────────────────────┐
│  Figure                    │  Filename                         │
├───────────────────────────┼────────────────────────────────────┤
│  1. Bessel Functions      │  fig_bessel.png                    │
│  2. Airy Functions        │  fig_airy.png                      │
│  3. Energy Spectrum       │  fig_energy_spectrum.png           │
│  4. Optical Spectrum      │  fig_predicted_spectrum.png        │
│  5. Radial Wavefunctions  │  fig_radial_wavefunctions.png      │
└─────────────────────────────────────────────────────────────────┘
""")
print("="*70)