#!/usr/bin/env python3
"""Reproducible 1D Dirac square-barrier and bound-state checks, hbar=m=c=1.
Requires numpy and scipy. The formulas are checked against direct four-amplitude matching.
"""
from pathlib import Path
import numpy as np
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / 'figures'
FIG.mkdir(exist_ok=True)


def branch_q(E, V0):
    e = E - V0
    if e > 1:
        return complex(np.sqrt(e*e-1))
    if e < -1:
        return complex(-np.sqrt(e*e-1))  # right-moving current
    return 1j*np.sqrt(max(0.,1-e*e))


def closed_T(E, V0, L):
    p = np.sqrt(E*E-1)
    s2 = (E-V0)**2-1
    if abs(s2) < 1.e-13:
        f = L*L
    elif s2 > 0:
        qq = np.sqrt(s2)
        f = (np.sin(qq*L)/qq)**2
    else:
        lam = np.sqrt(-s2)
        f = (np.sinh(lam*L)/lam)**2
    return 1/(1+(V0/p)**2*f)


def direct(E,V0,L):
    p=np.sqrt(E*E-1)
    q=branch_q(E,V0)
    # At the interior band edges the eigenvector basis is singular;
    # use the finite continuous limit of the closed form there.
    if abs((E-V0)**2-1)<1.e-12:
        return closed_T(E,V0,L), 1-closed_T(E,V0,L)
    a=p/(E+1)
    b=q/(E-V0+1)
    P=np.exp(1j*q*L);Q=np.exp(-1j*q*L);K=np.exp(1j*p*L)
    matrix=np.array([[1,-1,-1,0],[-a,-b,b,0],
                     [0,P,Q,-K],[0,b*P,-b*Q,-a*K]],complex)
    rhs=np.array([-1,-a,0,0],complex)
    B,C,D,F=np.linalg.solve(matrix,rhs)
    return abs(F)**2,abs(B)**2

V0,L=4.0,3.0
errors=[]; conserved=[]
for E in np.linspace(1.002,10,2400):
    if min(abs(E-(V0-1)),abs(E-(V0+1)))<1e-8: continue
    t,r=direct(E,V0,L)
    tc=closed_T(E,V0,L)
    errors.append(abs(t-tc))
    conserved.append(abs(t+r-1))
max_err=max(errors);max_flux=max(conserved)
assert max_err<2.e-12 and max_flux<2.e-12, (max_err,max_flux)

# Seven exact transmission resonances in 1<epsilon<=10.
res=[]
for n in range(1,15):
    root=np.sqrt(1+(n*np.pi/L)**2)
    for E in (V0-root,V0+root):
        if 1<E<=10: res.append(E)
res.sort()
assert len(res)==7
assert all(abs(closed_T(E,V0,L)-1)<2e-13 for E in res)
assert abs(closed_T(5,V0,L)-1/7)<2e-14

# Produce the transmission-curve and resonance files consumed by PGFPlots.
with (FIG/'transmission_curve.dat').open('w') as file:
    file.write('epsilon T\n')
    for E in np.linspace(1.000001,10,8001):
        file.write(f'{E:.12f} {closed_T(E,V0,L):.15f}\n')
with (FIG/'transmission_resonances.dat').open('w') as file:
    file.write('epsilon T\n')
    for E in res: file.write(f'{E:.12f} {closed_T(E,V0,L):.15f}\n')

# Weak-well bound-state condition and its Schrodinger limit.
W,Lw=.02,60.
def dirac_well(E):
    K=np.sqrt(1-E*E);q=np.sqrt((E+W)**2-1)
    zeta=q*(E+1)/(K*(E+W+1))
    return np.cos(q*Lw)-.5*(zeta-1/zeta)*np.sin(q*Lw)
def sch_well(e):
    k=np.sqrt(2*(e+W)); K=np.sqrt(-2*e)
    return np.cos(k*Lw)-.5*(k/K-K/k)*np.sin(k*Lw)
def roots(f,lo,hi):
    xs=np.linspace(lo+1e-9,hi-1e-9,10001)
    fs=[f(x) for x in xs]
    ans=[]
    for i in range(len(xs)-1):
        if fs[i]*fs[i+1]<0:
            root=brentq(f,xs[i],xs[i+1],xtol=1e-14)
            if not ans or abs(root-ans[-1])>1e-6:ans.append(root)
    return np.array(ans)
levels_dirac=roots(dirac_well,1-W,1)-1
levels_sch=roots(sch_well,-W,0)
assert len(levels_dirac)==len(levels_sch)==4
expected_d=np.array([-.018994392,-.016015073,-.011196681,-.004903201])
expected_s=np.array([-.018995358,-.016013401,-.011173994,-.004827392])
assert np.max(abs(levels_dirac-expected_d))<2e-9
assert np.max(abs(levels_sch-expected_s))<2e-9
with (FIG/'bound_well_levels.dat').open('w') as file:
    file.write('state dirac_kinetic schr_energy\n')
    for n,(e1,e2) in enumerate(zip(levels_dirac,levels_sch),1):
        file.write(f'{n} {e1:.10f} {e2:.10f}\n')
print('PASS: 4x4 matching vs closed transmission')
print(f'Max |T_direct-T_closed|={max_err:.3e}; max |R+T-1|={max_flux:.3e}')
print('Klein and positive-energy resonances: '+', '.join(f'{e:.6f}' for e in res))
print(f'Evanescent upper threshold: T(5)={closed_T(5,V0,L):.12f}=1/7')
print('Dirac well shifts: '+', '.join(f'{e:.9f}' for e in levels_dirac))
print('Schrodinger well energies: '+', '.join(f'{e:.9f}' for e in levels_sch))
print('PASS: resonances, gap threshold, and bound-state spectra')
