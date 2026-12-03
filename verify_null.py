"""Cross-check the null protocol from the real Lorentz force and radiated intensity.

Vacuum units epsilon0 = mu0 = c = 1. No material or field libraries needed.
"""

import cmath
import math


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def scale(a, v):
    return tuple(a*x for x in v)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def cross(a, b):
    return tuple(a[(i+1) % 3]*b[(i+2) % 3] - a[(i+2) % 3]*b[(i+1) % 3]
                 for i in range(3))


def real(v, phase):
    return tuple((phase*x).real for x in v)


def intensity(v):
    return sum(abs(x)**2 for x in v)


def beams(s, k, u, arms, position):
    x, y, _ = position
    v = math.sqrt(1-u*u)
    electric, magnetic = (0j,)*3, (0j,)*3
    for direction, amplitude in zip((1, -1), arms):
        ray = (s*u, direction*v, 0)
        h = (0, 0, direction*amplitude*cmath.exp(1j*k*(s*u*x + direction*v*y)))
        electric = add(electric, scale(-1, cross(ray, h)))
        magnetic = add(magnetic, h)
    return electric, magnetic


def force(s, k, u, arms, xyz, ae, am, dual=False):
    def fields(position):
        electric, magnetic = beams(s, k, u, arms, position)
        return (magnetic, scale(-1, electric)) if dual else (electric, magnetic)

    electric, magnetic = fields(xyz)
    p, m = scale(ae, electric), scale(am, magnetic)
    delta = 2e-6/k
    grad = []
    for axis in range(3):
        offset = tuple(delta if i == axis else 0 for i in range(3))
        plus = fields(add(xyz, offset))
        minus = fields(add(xyz, scale(-1, offset)))
        grad.append([scale(.5/delta, add(v1, scale(-1, v2))) for v1, v2 in zip(plus, minus)])
    ext = 0.0
    for phase in (1, 1j):   # phase mean of each quadratic product of real fields
        pp, mm = real(p, phase), real(m, phase)
        de = tuple(real(grad[j][0], phase)[0] for j in range(3))
        dh = tuple(real(grad[j][1], phase)[0] for j in range(3))
        ext += .5*(dot(pp, de) + dot(mm, dh)
                   + cross(real(p, -1j*k*phase), real(magnetic, phase))[0]
                   - cross(real(m, -1j*k*phase), real(electric, phase))[0])

    # The antipodal six-axis quadrature integrates all odd angular terms
    # to zero and the remaining second moments exactly in the recoil.
    radiated = 0.0
    for i in range(3):
        for sign in (-1, 1):
            n = tuple(sign if i == j else 0 for j in range(3))
            far = add(add(p, scale(-dot(p, n), n)), scale(-1, cross(n, m)))
            radiated += (4*math.pi/6)*n[0]*intensity(far)
    return ext - k**4*radiated/(32*math.pi**2)


def main():
    k = 1.7
    u = 1/math.sqrt(3)
    v2 = 1-u*u
    ae, am = .8+.47j, -.37+.24j
    max_error = 0.0
    samples = []
    for arms in ((.5, .5), (.7+.22j, .37-.09j)):
        power = sum(abs(a)**2 for a in arms)/2
        scale_force = 2*k*u*power
        for y in (0, .13, .52, .94):
            pos = (.29, y, -.2)
            fields = beams(1, k, u, arms, pos)
            q = intensity(fields[1])/(4*power)
            odd = (force(1, k, u, arms, pos, ae, am)-force(-1, k, u, arms, pos, ae, am))/2
            expectation = scale_force*(v2*ae.imag + q*((u*u-v2)*ae.imag+am.imag
                                        - k**3*(ae*am.conjugate()).real/(6*math.pi)))
            max_error = max(max_error, abs(odd-expectation))
            assert abs(odd-expectation) < 1e-9
            if arms == (.5, .5):
                samples.append((q, odd/scale_force))
                if y == 0:
                    assert intensity(fields[1]) == 0
                    assert abs(odd-scale_force*v2*ae.imag) < 1e-9
    (q1, f1), (q2, f2) = samples[1], samples[3]
    intercept = (q2*f1-q1*f2)/(q2-q1)
    assert abs(intercept-v2*ae.imag) < 1e-9
    assert all(t*(1-t*t) <= u*v2+1e-12 for t in (i/1000 for i in range(1001)))
    print(f"8 position/power settings, both force directions: max error {max_error:.2e}")
    print(f"fitted normalized intercept = {intercept:.9f}, electric prediction = {v2*ae.imag:.9f}")
    print(f"optimal half-angle = {math.degrees(math.acos(u)):.6f} degrees")
    levels = {}
    arms = (.5, .5)
    prefactor = k*u/2
    for dual in (False, True):
        for phase in (0, math.pi/4, math.pi/2):
            pos = (.17, phase/(k*math.sqrt(v2)), .46)
            odd = (force(1, k, u, arms, pos, ae, am, dual)
                   - force(-1, k, u, arms, pos, ae, am, dual))/2
            levels[dual, phase] = odd/prefactor
    recovered_a = levels[False, 0]/v2
    recovered_b = levels[True, 0]/v2
    recovered_r = u*u*recovered_a + recovered_b - levels[False, math.pi/2]
    true_r = k**3*(ae*am.conjugate()).real/(6*math.pi)
    assert max(abs(recovered_a-ae.imag), abs(recovered_b-am.imag),
               abs(recovered_r-true_r)) < 1e-9
    closure = (levels[False, 0]+levels[False, math.pi/2]
               - levels[True, 0]-levels[True, math.pi/2])
    assert abs(closure) < 1e-9
    assert abs(levels[False, math.pi/4]-levels[True, math.pi/4]) < 1e-9
    print(f"force-only three-setting reconstruction: electric {recovered_a:.6f}, "
          f"magnetic {recovered_b:.6f}, recoil {recovered_r:.6f}")
    print(f"fourth reading closure residual = {abs(closure):.2e}")
    print("PASS")


if __name__ == "__main__":
    main()
