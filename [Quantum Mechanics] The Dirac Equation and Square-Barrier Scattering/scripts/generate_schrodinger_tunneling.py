#!/usr/bin/env python3
"""Exact square-barrier Schrödinger wave, hbar=m=1, for Figure 4."""
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'figures' / 'schrodinger_tunneling_exact.dat'
V0, E, L = 1.0, 0.6, 1.5
k = np.sqrt(2 * E)
kappa = np.sqrt(2 * (V0 - E))
q = 1j * kappa
A = 1 + 0j
# Unknowns B,C,D,F; boundary value and derivative continuous at z=0,L.
P = np.exp(1j * q * L)
Q = np.exp(-1j * q * L)
K = np.exp(1j * k * L)
M = np.array([
    [1, -1, -1, 0],
    [-k, -q, q, 0],
    [0, P, Q, -K],
    [0, q * P, -q * Q, -k * K],
], dtype=complex)
rhs = np.array([-A, -k * A, 0, 0], complex)
B,C,D,F = np.linalg.solve(M,rhs)
def values(z, side):
    if side==0:
        return A*np.exp(1j*k*z)+B*np.exp(-1j*k*z), 1j*k*(A*np.exp(1j*k*z)-B*np.exp(-1j*k*z))
    if side==1:
        return C*np.exp(1j*q*z)+D*np.exp(-1j*q*z), 1j*q*(C*np.exp(1j*q*z)-D*np.exp(-1j*q*z))
    return F*np.exp(1j*k*z), 1j*k*F*np.exp(1j*k*z)

for z,s1,s2 in ((0,0,1),(L,1,2)):
    a,da=values(z,s1)
    b,db=values(z,s2)
    assert abs(a-b)<2e-13, (z,a,b)
    assert abs(da-db)<2e-13, (z,da,db)
R,T=abs(B)**2,abs(F)**2
assert abs(R+T-1)<1e-13
# Use separate coordinates on either side of interfaces and exact interface points.
z = np.unique(np.r_[np.linspace(-7,0,800),np.linspace(0,L,360),np.linspace(L,L+8,850)])
wave = np.array([values(float(x),0 if x<0 else (1 if x<=L else 2))[0] for x in z])
OUT.parent.mkdir(exist_ok=True)
with OUT.open('w') as f:
    f.write('z Re_phi abs_phi2\n')
    for zz,ww in zip(z,wave): f.write(f'{zz:.10f} {ww.real:.14g} {abs(ww)**2:.14g}\n')
print(f'Figure data: {OUT.relative_to(ROOT)}; E={E}; V0={V0}; L={L}; '
      f'R={R:.12g}; T={T:.12g}; R+T={R+T:.14g}; interface continuity PASS')
