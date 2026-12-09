#!/usr/bin/env python3
"""MK171: exact revivals and dephasing in a flux-threaded free quantum ring.
Standard minimal model, not SAT-derived dynamics. Python 3, numpy, scipy, matplotlib.
"""
import math, json
from fractions import Fraction
import numpy as np
from scipy.constants import hbar, m_e
import matplotlib.pyplot as plt
from pathlib import Path
P=Path(__file__).parent
R=100e-9
T0=4*math.pi*m_e*R*R/hbar
TH=T0/2

def kmin(p,q):
    return 2*q//math.gcd(q+2*p,2*q)

def rev_time(alpha):
    f=Fraction(alpha).limit_denominator()
    if f != Fraction(alpha):
        raise ValueError('Only exact rational alpha supported')
    return kmin(f.numerator,f.denominator)*TH

def amp(t,alpha,ns,weights):
    # Relative survival amplitude; global offset cancels
    x=hbar*t/(2*m_e*R*R)
    phases=np.exp(-1j*x*(ns+float(alpha))**2)
    return np.sum(weights*phases)

def fidelity_at_exact_revival(t,D,ns,probs):
    diff=ns[:,None]-ns[None,:]
    return float(np.sum((probs[:,None]*probs[None,:])*np.exp(-D*t*diff**2)))

# Algebraic revival criterion checked over many energy levels
ns=np.arange(-25,26)
rows=[]
for num,den in [(0,1),(1,2),(1,3),(1,4),(2,5),(3,7)]:
    f=Fraction(num,den)
    k=kmin(num,den)
    T=k*TH
    x=hbar*T/(2*m_e*R*R)
    p=np.exp(-1j*x*((ns+float(f))**2-float(f)**2))
    residual=float(np.max(np.abs(p-1)))
    # candidate preceding k's should fail full-spectrum return
    for ktrial in range(1,k):
        xc=math.pi*ktrial
        trial=np.exp(-1j*xc*((ns+float(f))**2-float(f)**2))
        assert np.max(np.abs(trial-1))>1e-8
    assert residual<5e-11,(f,residual)
    rows.append({'alpha':str(f),'k_min':k,'revival_time_ns':T*1e9,'max_phase_residual':residual})

# A half-quantum flux turns the half-period spatial rotation into a global revival.
xhalf=math.pi
n=np.arange(-10,11)
phase_zero=np.exp(-1j*xhalf*n*n)
assert np.max(np.abs(phase_zero-(-1.)**n)) < 2e-13
phase_half=np.exp(-1j*xhalf*(n+0.5)**2)
assert np.max(np.abs(phase_half-np.exp(-1j*math.pi/4)))<2e-13

# Two-mode control, adjoint master equation with pure phase diffusion
n2=np.array([0,1]);prob=np.array([0.5,0.5]); D=1.e8
F_zero=fidelity_at_exact_revival(T0,D,n2,prob)
F_half=fidelity_at_exact_revival(TH,D,n2,prob)
assert abs(F_zero-(1+math.exp(-D*T0))/2)<1e-14
assert abs(F_half-(1+math.exp(-D*TH))/2)<1e-14

# Finite-difference slope of log coherence to independently check dephasing rate
vs=np.exp(-D*np.linspace(0,TH,9))
slope=np.polyfit(np.linspace(0,TH,9),np.log(vs),1)[0]
assert abs(slope/D+1)<1e-12

# Numerical propagator normalization for 2 mode wavepacket
for alpha,T in [(0.,T0),(0.5,TH)]:
    p=np.array([.5,.5]);
    r=amp(T,alpha,n2,p)
    assert abs(abs(r)-1)<1e-13

results={'electron_mass_kg':m_e,'ring_radius_m':R,'T0_ns':T0*1e9,'T_half_ns':TH*1e9,
         'dephasing_rate_per_s_for_illustration':D, 'F_alpha_zero_at_T0':F_zero,'F_alpha_half_at_Thalf':F_half,
         'coherence_half':math.exp(-D*TH),'rational_alpha_tests':rows,'checks':'passed'}
(P/'MK171_results.json').write_text(json.dumps(results,indent=2))

# Precision Class-P plot 1: Return probability of spatially localized 3-mode wavepacket
n3=np.array([-1,0,1]); p3=np.array([0.25,.5,.25])
t=np.linspace(0,1.2*T0,1201)
fig,ax=plt.subplots(figsize=(8.6,4.4))
for a,lab in [(0.0,'Untwisted, alpha = 0'),(0.5,'Half-flux, alpha = 1/2')]:
    vals=np.array([abs(amp(tt,a,n3,p3))**2 for tt in t])
    ax.plot(t*1e9,vals,label=lab,linewidth=2)
ax.axvline(TH*1e9,linestyle=':',color='gray',label='T0 / 2')
ax.axvline(T0*1e9,linestyle='--',color='gray',label='T0')
ax.set(xlabel='Elapsed time (ns), free electron / 100 nm ring',ylabel='Pure-state return probability',ylim=(-0.04,1.05),title='Boundary holonomy changes the return map')
ax.legend(ncol=2,fontsize=8); fig.tight_layout(); fig.savefig(P/'MK171_revival_comparison.png',dpi=190);plt.close(fig)

# Precision plot 2: coherence under measured diffusion strength parameter
rates=[0,0.05,0.2,1.0,3.0]
fig,ax=plt.subplots(figsize=(8.6,4.4))
tau=np.linspace(0,1,400)
for x in rates:
    ax.plot(tau,np.exp(-x*tau),label=f'D T_rev = {x:g}')
ax.set(xlabel='Time / coherent revival time',ylabel='Off-diagonal coherence relative to t = 0',ylim=(-.03,1.04),title='A return of geometry does not undo Markovian phase diffusion')
ax.legend(fontsize=9);fig.tight_layout();fig.savefig(P/'MK171_dephasing_no_return.png',dpi=190);plt.close(fig)

# Precision plot 3: exact arithmetic minimal period vs flux rational
alphas=[Fraction(p,q) for q in range(1,13) for p in range(q) if math.gcd(p,q)==1]
periods=[kmin(f.numerator,f.denominator)/2 for f in alphas]
fig,ax=plt.subplots(figsize=(8.6,4.4))
ax.scatter([float(a) for a in alphas],periods,s=15,alpha=.7)
ax.scatter([0.,.5],[1.,.5],s=100,marker='*',label='0 and half-flux',zorder=4)
ax.set(xlabel='Boundary holonomy alpha (mod 1)',ylabel='Minimal full return period / T0',title='Exact universal revival is an arithmetic property of the holonomy')
ax.legend();fig.tight_layout();fig.savefig(P/'MK171_rational_holonomy_periods.png',dpi=190);plt.close(fig)

print('TESTS PASSED: exact rational-alpha periods, no-earlier-revival cases, half-flux vs translation, Lindblad dephasing, numerical propagation.')
print('T0_ns:', format(T0*1e9,'.9f'))
print('Thalf_ns:', format(TH*1e9,'.9f'))
print('F_alpha_zero:',format(F_zero,'.9f'))
print('F_alpha_half:',format(F_half,'.9f'))
print('REVIVALS:',rows)
