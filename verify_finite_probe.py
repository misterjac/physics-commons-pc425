"""Coherent plane-wave forces from the vector Mie far field and Maxwell stress."""
from math import factorial, pi, prod, sqrt
from itertools import product

import numpy as np
from scipy.special import eval_jacobi, spherical_jn, spherical_yn

I3 = np.eye(3)
X, Y, Z = I3
U = 1/sqrt(3)
V = sqrt(1-U*U)


def waves(name, sign=1):
    if name == "two":
        return [(sign*U*X+j*V*Y, (-V*X+j*sign*U*Y)/2) for j in (1, -1)]
    if name == "three":
        return [(sign*X,Y),(Y,sign*X/2),(-Y,-sign*X/2)]
    if name == "one":
        return [(X,Y)]
    raise ValueError(name)


def mie(epsilon, size, order):
    """exp(-i omega t); passive channels satisfy Re a >= |a|^2."""
    n = np.sqrt(epsilon)
    if np.isreal(n):
        n = float(np.real(n))
    l = np.arange(1, order+1)
    z = n*size
    phi = size*spherical_jn(l,size)
    phi_prime = spherical_jn(l,size)+size*spherical_jn(l,size,derivative=True)
    xi = phi+1j*size*spherical_yn(l,size)
    xi_prime = phi_prime+1j*(spherical_yn(l,size)+size*spherical_yn(l,size,derivative=True))
    d = 1+z*spherical_jn(l,z,derivative=True)/spherical_jn(l,z)
    a = (epsilon*size*phi_prime-d*phi)/(epsilon*size*xi_prime-d*xi)
    b = (size*phi_prime-d*phi)/(size*xi_prime-d*xi)
    return a,b


def electric_pattern(l, source, polarization, n):
    t = n@source
    c = n@polarization
    dp = (l+1)*eval_jacobi(l-1,1,1,t)/2
    ddp = (l+1)*(l+2)*eval_jacobi(l-2,2,2,t)/4 if l >= 2 else np.zeros_like(t)
    return ((2*l+1)/(l*(l+1)))*(dp[:,None]*(polarization-c[:,None]*n)
                                +(ddp*c)[:,None]*(source-t[:,None]*n))


def amplitude(illumination, n, a, b):
    amp = np.zeros(n.shape, dtype=complex)
    for l,(al,bl) in enumerate(zip(a,b),1):
        for d,e in illumination:
            amp += al*electric_pattern(l,d,e,n)
            amp -= bl*np.cross(n,electric_pattern(l,d,np.cross(d,e),n))
    return amp


def sphere_grid(polar,azimuth):
    z,w = np.polynomial.legendre.leggauss(polar)
    phi = 2*pi*np.arange(azimuth)/azimuth
    rho = np.sqrt(1-z*z)
    n = np.column_stack(((rho[:,None]*np.cos(phi)).ravel(),
                         (rho[:,None]*np.sin(phi)).ravel(),np.repeat(z,azimuth)))
    return n,np.repeat(w,azimuth)*(2*pi/azimuth)


def force(illumination,a,b,extra=0):
    order = len(a)
    n,weights = sphere_grid(order+2+extra, 2*order+4+2*extra)
    out = amplitude(illumination,n,a,b)
    recoil = n.T@(weights*np.sum(abs(out)**2, axis=1))
    incident_dirs = np.array([d for d,e in illumination])
    forward = amplitude(illumination,incident_dirs,a,b)
    extinction = sum(4*pi*d*np.vdot(e,amp).real for (d,e),amp in zip(illumination,forward))
    return extinction-recoil


def silica_epsilon(wavelength_um):
    lam2 = wavelength_um**2
    pairs = ((0.6961663,0.0684043),(0.4079426,0.1162414),(0.8974794,9.896161))
    return 1+sum(b*lam2/(lam2-c*c) for b,c in pairs)


def tail_error(size,illumination,a,b):
    # Analytic truncation bound for size <= 1, |epsilon| <= 4, Re epsilon >= 0.
    l = len(a)+1
    t = sum(np.linalg.norm(e) for d,e in illumination)
    upper = 64*size**(2*l+1)/(prod(range(1,2*l+2,2))*2**(l-1)*factorial(l-1))
    eta = 16*t*l**3*upper
    partial = sum(4*t*j**3*(abs(aa)+abs(bb)) for j,(aa,bb) in enumerate(zip(a,b),1))
    return 4*pi*eta*(t+2*partial+eta)


def limits(name,epsilon):
    if epsilon.imag == 0:
        return -((epsilon.real+2)/(5*(2*epsilon.real+3)))
    angular = 10*U*U/9 if name == "two" else 5/9
    return angular*abs((epsilon+2)/(2*epsilon+3))**2


def dipole(name,a):
    return 6*pi*a.real*(U*V**2 if name=="two" else 1)


def partial_force(name,a1,a2):
    if name=="two":
        return pi*U*V**2*(6*a1.real+40*U**2*a2.real-12*(a1*a2.conjugate()).real)
    return pi*(6*a1.real+20*a2.real-12*(a1*a2.conjugate()).real)


def run():
    silica = silica_epsilon(1.064)
    cases = (("transparent silica",silica),("absorbing model",2.4+0.4j))
    print("Force unit I0/(c k^2); two-wave u=1/sqrt(3).")
    print(f"Silica material model at 1.064 um: n={sqrt(silica):.9f}")
    for name,(label,epsilon) in product(("two","three"),cases):
        illum = waves(name)
        predicted = limits(name,epsilon)
        print(f"{name}-wave, {label}, analytic limit (F/F_D-1)/x^2 = {predicted:+.8f}")
        for size in (0.02,0.1,0.3,0.6):
            a,b = mie(epsilon,size,9)
            fd = dipole(name,a[0])
            computed = force(illum,a,b)
            opposite = force(waves(name,-1),a,b)
            ratio = computed[0]/fd-1
            reltail = tail_error(size,illum,a,b)/abs(fd)
            assert np.max(abs(computed+opposite))/abs(fd)<2e-12
            assert np.max(abs(computed[1:]))/abs(fd)<2e-12
            assert abs(force(illum,a,b,extra=4)[0]-computed[0])/abs(fd)<2e-12
            assert reltail<1e-10
            a12 = a[:2]
            restricted = force(illum,a12,np.zeros(2,dtype=complex))[0]
            assert abs(restricted-partial_force(name,*a12))/abs(fd)<2e-12
            check_b1 = force(illum,np.zeros(1,dtype=complex),np.ones(1,dtype=complex))
            assert np.linalg.norm(check_b1)<5e-14
            if size==0.02:
                assert abs(ratio/size**2-predicted) < 0.0005
            print(f"  x={size:.2f}  F/F_D-1={ratio:+.8e}  scaled={ratio/size**2:+.7f}  tail/F_D<{reltail:.2e}")
    # General coherent-field recoil tensor. Include a gradient-free H=0 example
    # and a complex-polarized field that need not have either property.
    a12 = np.array([0.3-0.18j,0.07+0.12j])
    zero = np.zeros(2,dtype=complex)
    dxy = (X+Y)/sqrt(2)
    node = [(X,Y),(Y,X),(Z,dxy/3),(dxy,Z/3)]
    arbitrary = [(X,(Y+1j*Z)/2),(Z,(X-0.2j*Y)/3),(Y,-1j*Z)]
    for tag,illum in (("general node",node),("complex generic",arbitrary)):
        field = sum(e for d,e in illum)
        deriv = sum(np.outer(d,e) for d,e in illum)
        moment = (deriv+deriv.T)@np.conj(field)
        direct = (force(illum,[a12[0],0],zero)+force(illum,[0,a12[1]],zero)
                  -force(illum,a12,zero))
        predicted = 6*pi*(a12[0].conjugate()*a12[1]*moment).real
        error = np.max(abs(direct-predicted))
        assert error < 1e-13
        print(f"{tag}: dipole/quadrupole recoil tensor residual {error:.2e}")
        if tag=="general node":
            assert np.max(abs(moment-2*deriv@np.conj(field)))<1e-13
    # Simultaneously send particle size and material absorption to zero.
    er = 2.4
    aa = (2/3)*(er-1)/(er+2)
    bb = (er-1)/(15*(2*er+3))
    ap = 2/(er+2)**2
    bp = 1/(3*(2*er+3)**2)
    size = 0.03
    for absorption_scale in (0.05,1.0,20.0):
        model = er+1j*absorption_scale*size**3
        a,b = mie(model,size,9)
        result = (force(waves("two"),a,b)[0]/dipole("two",a[0])-1)/size**2
        expected = ((20/3)*U**2*absorption_scale*bp-2*aa*bb)/(aa**2+absorption_scale*ap)
        print(f"Im(epsilon)={absorption_scale:g} x^3: scaled correction {result:+.7f}, limiting value {expected:+.7f}")
        assert abs(result-expected)<0.0005
    # Separate optical-theorem/angular-pattern calibration on a traveling plane wave.
    a,b = mie(silica,0.6,9)
    l = np.arange(1,len(a)+1)
    cext = 2*pi*sum((2*l+1)*(a+b).real)
    csca = 2*pi*sum((2*l+1)*(abs(a)**2+abs(b)**2))
    ka = l[:-1]
    asym = 4*pi*(sum(ka*(ka+2)/(ka+1)*(a[:-1]*a[1:].conj()+b[:-1]*b[1:].conj()).real)
                 +sum((2*l+1)/(l*(l+1))*(a*b.conj()).real))
    reference = cext-asym
    value = force(waves("one"),a,b)[0]
    print(f"single-wave absolute optical theorem error {abs(cext-csca):.2e}, radiation pressure error {abs(value-reference):.2e}")
    assert abs(cext-csca)<1e-13 and abs(value-reference)<1e-13
    radius = 50e-9
    k = 2*pi/1.064e-6
    a,b = mie(silica,k*radius,9)
    fd = dipole("two",a[0])
    f = force(waves("two"),a,b)[0]
    scale = 1e9/(299792458*k**2)
    print(f"50 nm silica radius, lambda=1064 nm, I0=1e9 W/m^2: x={k*radius:.6f}, F_D={fd*scale*1e18:.5f} aN, full F={f*scale*1e18:.5f} aN, change={100*(f/fd-1):+.5f}%")


if __name__=="__main__":
    run()
