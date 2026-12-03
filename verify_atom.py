"""Reproduce the two-TM-beam Sr forecast and an independent optical Bloch check."""

import cmath
import math


U = 1 / math.sqrt(3)
V = math.sqrt(1 - U**2)
K = 2 * math.pi / 461e-9


def flux_ratio(w, imbalance=0.):
    mag = w + imbalance**2 * (1-w)
    ex = 1-w + imbalance**2 * w
    return mag / (V**2 * ex + U**2 * mag)


def direct_field_ratio(y, imbalance, sign):
    # Construct fields separately from the external travelling beams.
    phase = cmath.exp(1j*K*V*y)
    h1 = (1+imbalance)*phase/2
    h2 = -(1-imbalance)*phase.conjugate()/2
    h = h1+h2
    ex = -V*h1+V*h2
    ey = sign*U*h
    return (ey*h.conjugate()).real/(sign*U*(abs(ex)**2+abs(ey)**2))


def forecast():
    for y in (0., 17e-9, 97e-9, math.pi/(2*K*V)):
        for imbalance in (0., .02, -.035):
            for sign in (-1, 1):
                measured = direct_field_ratio(y,imbalance,sign)
                assert abs(measured-flux_ratio(math.sin(K*V*y)**2,imbalance)) < 1e-14

    mass = 88*1.66053906660e-27
    hbar = 1.054571817e-34
    trap = 2*math.pi*100e3
    nbar = .1
    width = math.sqrt((2*nbar+1)*hbar/(2*mass*trap))
    velocity = trap*width
    recoil = hbar*K/mass
    wmax = (K*V)**2 * ((30e-9)**2+(10e-9)**2)
    node = flux_ratio(wmax,.02)
    antinode = flux_ratio(1-wmax,.02)
    assert node < .2 and antinode > 2.3
    mu, shots, tof, image_rms = .5, 10_000, 100e-6, .3e-6
    impulse_v = mu*U*recoil
    # Shot-noise design model. The actual run uses its observed per-shot variance.
    velocity_sd = math.sqrt(velocity**2 + (width/tof)**2 + (image_rms/tof)**2
                            + mu*(U**2+.4)*recoil**2)
    halfdiff_se = velocity_sd/math.sqrt(2*shots)
    # A prespecified cap on total systematic bias in the same normalization.
    bias = .08
    print(f"Thermal rms widths: {width*1e9:.3f} nm, {velocity*1e3:.3f} mm/s")
    print(f"One recoiling photon's speed: {recoil*1e3:.3f} mm/s")
    print(f"Moment bound W_node <= {wmax:.6f}; flux ratios node <= {node:.6f}, "
          f"antinode >= {antinode:.6f}")
    print(f"Expected half-difference: {impulse_v*1e3:.3f} mm/s; "
          f"TOF shift {impulse_v*tof*1e6:.3f} um")
    print(f"Single-shot rms {velocity_sd*1e3:.3f} mm/s; normalized half-difference SE "
          f"{halfdiff_se/impulse_v:.5f}")
    print(f"Node separation after 0.08 systematic reserve: "
          f"{(1-node-bias)*impulse_v/halfdiff_se:.2f} forecast standard errors")


def hamiltonian(t, x, sign, drive):
    # Units hbar=k=Gamma=1, arbitrary detuning and moving transverse phase.
    phase = cmath.exp(1j*sign*U*x)
    angle = .4+.31*math.sin(1.7*t)
    env = drive*math.sin(math.pi*t/4)**2
    ax = -V*env*math.cos(angle)*phase
    ay = 1j*sign*U*env*math.sin(angle)*phase
    return [[0j,ax.conjugate(),ay.conjugate()], [ax,.29,0j], [ay,0j,-.17]]


def rhs(t, state, sign, drive):
    x, dx = .37, 1e-5
    h = hamiltonian(t,x,sign,drive)
    hp = hamiltonian(t,x+dx,sign,drive)
    hm = hamiltonian(t,x-dx,sign,drive)
    drho = []
    for i in range(3):
        for j in range(3):
            comm = sum(h[i][l]*state[3*l+j]-state[3*i+l]*h[l][j] for l in range(3))
            val = -1j*comm - .5*(int(i>0)+int(j>0))*state[3*i+j]
            if i == 0 and j == 0:
                val += state[4]+state[8]
            drho.append(val)
    force = -sum(state[3*j+i]*(hp[i][j]-hm[i][j])/(2*dx)
                 for i in range(3) for j in range(3))
    return drho+[force,state[4]+state[8]]


def bloch_check(sign, drive):
    state = [1+0j]+[0j]*10
    dt = .01
    def advance(base, deriv, step):
        return [v+step*d for v,d in zip(base,deriv)]
    for n in range(400):
        t = n*dt
        k1 = rhs(t,state,sign,drive)
        k2 = rhs(t+dt/2,advance(state,k1,dt/2),sign,drive)
        k3 = rhs(t+dt/2,advance(state,k2,dt/2),sign,drive)
        k4 = rhs(t+dt,advance(state,k3,dt),sign,drive)
        state = [v+dt*(a+2*b+2*c+d)/6 for v,a,b,c,d in zip(state,k1,k2,k3,k4)]
    photons = (state[10]+state[4]+state[8]).real  # include final decay
    residual = abs(state[9] - sign*U*photons)
    assert residual < 1e-9 and photons > 0.
    print(f"Bloch test sign {sign:+d}, drive {drive}: emitted {photons:.6f}, "
          f"abs(impulse - s*u*photons) {residual:.2e}")


if __name__ == "__main__":
    forecast()
    for drive in (.2, 1.5):
        for sign in (-1, 1):
            bloch_check(sign,drive)
    print("PASS")
