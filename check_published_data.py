"""Reproduce the two sensitivity calculations in literature.md from published numbers."""

from math import pi


def main():
    # Huard and Imbert, Opt. Commun. 24 (1978), Table 1, method b.
    # Measured double shift and their speed-calibrated vacuum reference, all in Hz.
    for measured, err_measured, reference, err_reference in [
        (24.8, 0.4, 19.14, 0.20),
        (29.5, 0.6, 22.8, 0.45),
    ]:
        ratio = measured / reference
        upper_uncertainty = ratio * (err_measured / measured + err_reference / reference)
        print(f"Microwave double-Doppler ratio {ratio:.4f}, "
              f"first-order uncertainty <= {upper_uncertainty:.5f}")

    # Voigt et al., Phys. Rev. A 61 (2000), text immediately after Fig. 4.
    # Each entry gives amplitude decay length in micrometres, probe power in mW,
    # measured velocity increment in published recoil units, and its uncertainty.
    wave_number = 2 * pi / 0.780
    for length, power, impulse, uncertainty in [
        (2.78, 19.0, 25, 3),
        (2.78, 10.5, 23, 2),
        (0.67, 19.0, 13, 2),
        (0.67, 10.5, 11, 1),
    ]:
        ratio = 1 + 2 / (wave_number * length) ** 2
        separation = impulse * (1 - 1 / ratio)
        print(f"Optical TM: xi={length:.2f} um, P={power:4.1f} mW, "
              f"dipole/flux={ratio:.5f}, separation={separation:.3f} recoils, "
              f"{separation / uncertainty:.3f} published uncertainty units")


if __name__ == "__main__":
    main()
