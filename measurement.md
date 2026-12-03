# A single-atom recoil and photon-count test

The longitudinal impulse on a scalar electric-dipole probe in the two-TM-beam configuration can be calibrated in photons. Translate the transverse optical fringe past the atom, leaving the incident directions fixed. The electric-dipole model predicts the same longitudinal impulse per emitted photon at every fringe position. An estimate from the Poynting vector, calibrated on a plane wave, changes by more than a factor of eleven between two accessible positions in the example below. All forecasts are prospective.

## What force data identify

Take real-frequency phasors with time convention \(e^{-i\omega t}\), in free space, and define the three predictors in common units,
\[
 C_i=\Im\sum_j E_j^*\partial_iE_j,\qquad
 K=\tfrac12\nabla\times\Im(E^*\times E),\qquad
 Q=kZ\Re(E^*\times H).
\]
The transverse Maxwell equations give \(Q=C+K\). The isotropic electric-dipole force in SI units for \(p=\alpha E\) is \(F_i=(\alpha'/4)\partial_i |E|^2+(\alpha''/2) C_i\). The component-resolved phase-gradient formula and the signed Poynting–spin representation appear in the earlier debate about the optical Rayleigh force. [Albaladejo et al.](https://doi.org/10.1103/PhysRevLett.102.113602) · [Ruffner and Grier, Comment](https://doi.org/10.1103/PhysRevLett.111.059301) · [Marqués and Sáenz, Reply](https://doi.org/10.1103/PhysRevLett.111.059302)

For every collection of incident fields, the design matrix with columns \((Q_i,C_i,K_i)\) annihilates \((1,-1,-1)^T\). Even infinite noiseless force data thus determine at most two coefficients in this three-coefficient model. In particular, assigning the same force to \(C\) or to \(Q-K\) gives identical observations. A plane wave sets the proportionality scale. A magnetic-field node with \(Q_x=0\), \(C_x\ne0\) supplies an independent row, so forces plus a calibrated field discriminate a Poynting-only law and determine the coefficient of the correction in a fixed \((Q,K)\) representation. The one-dipole experiment tests an electric-response spin curl. A general structured field also has a magnetic spin contribution to its dual-symmetric spin density.

## A recoil identity independent of the stationary polarizability

Let \(u^2+v^2=1\), \(u,v>0\), and let \(s=\pm1\) reverse the common longitudinal component of both incident wave vectors. With \(q=sku\), the balanced TM beams give
\[
 E=E_0 e^{iqx}[-v\cos(kvy)\,\hat x+i s u\sin(kvy)\,\hat y],
 \qquad ZH=iE_0e^{iqx}\sin(kvy)\,\hat z .
\]
In the rotating-wave electric-dipole Hamiltonian the excitation part has the form \(\hbar A=\hbar e^{iqx}D(y,t)\), where \(D\) maps the ground to the excited manifold. Let \(P_e\) project onto that manifold. The conjugate lowering term is \(\hbar A^\dagger\). The laser's force along \(x\) obeys the operator equality
\[
 -\partial_x H_{\rm drive}=-i\hbar q(A-A^\dagger)
 =\hbar q\,\frac{i}{\hbar}[H_{\rm drive},P_e].
\]
Any free center-of-mass evolution and any internal Hamiltonian preserving the manifolds commute with \(P_e\). Vacuum spontaneous emission is inversion symmetric for an electric dipole of **any** polarization, so its mean recoil is zero. Each emitted transition photon returning the atom from the excited manifold reduces \(P_e\) by one. With initial ground-state preparation and complete final decay this gives
\[
 \boxed{\langle \Delta p_x\rangle_{\rm light}=s\hbar k u\,\langle N_{\rm em}\rangle.} \tag{1}
\]
Here \(N_{\rm em}\) counts the exits from the driven excited manifold. An undetected branching decay needs a count-efficiency correction. Before final decay add \(\hbar q\,\Delta\langle P_e\rangle\) to the right-hand side. With directional emission, subtract the measured mean longitudinal momentum of the emitted photons. External mechanical forces are subtracted by reference shots.

Equation (1) holds for a moving atom, finite pulse, saturation, variable transverse polarization, and arbitrary initial motional width within this Hamiltonian and emission model. Both incident beams carry the same longitudinal momentum per photon, including in stimulated emission back into either beam. Weak excitation is needed when comparing to a state-independent *linear* electric polarizability and a plane-wave extinction coefficient. It is also needed for the simple statistical forecast below.

## A fringe-position control and a finite-size bound

Let the two real arm amplitudes be proportional to \(1+d\) and \(1-d\) after referencing their relative phase to the registered fringe origin. Write \(W=\langle\sin^2(kvy)\rangle\), averaging the distribution over the exposure with incident pulse intensity as weight. The squared in-plane components in units of \(|E_0|^2\) are \(v^2X\) and \(u^2Y\), with
\[
 X=1-W+d^2W,\qquad Y=W+d^2(1-W).
\]
Indeed the magnetic amplitude is proportional to \(d\cos(kvy)+i\sin(kvy)\), while the longitudinal electric amplitude is proportional to \(\cos(kvy)+i d\sin(kvy)\). Consequently
\[
 \frac{\langle Q_x\rangle}{\langle C_x\rangle}
 =\frac{Y}{v^2X+u^2Y}=:r(W,d). \tag{2}
\]
This is the ratio of two averaged predictors, as required by a mean-force measurement. It predicts the flux-only impulse in units of (1) for a common linear plane-wave calibration. The average includes phase jitter or misregistration. For an ideal point atom this ratio is zero at the magnetic node and \(1/u^2\) at the magnetic antinode. The latter is obtained by shifting the relative arm phase by \(\pi\), with fixed beam directions. Both settings have zero electric-intensity derivative along \(x\) throughout the field. A finite transverse size weakens the flux contrast while preserving (1).

Take \(u=1/\sqrt3\), \(v=\sqrt{2/3}\), \(\lambda=461\) nm. Suppose the exposure-weighted rms spread relative to the cloud mean is at most 30 nm and the offset of that mean relative to the intended node is at most 10 nm, including registration error. The elementary inequality \(\sin^2 z\le z^2\) gives \(W_{\rm node}\le(kv)^2[(30\,\mathrm{nm})^2+(10\,\mathrm{nm})^2]=0.123842\). The same tolerances relative to the antinode give \(W_{\rm anti}\ge1-0.123842\). For \(|d|\le0.02\), (2) then yields
\[
 r_{\rm node}\le0.19854,\qquad r_{\rm anti}\ge2.33740 .
\]
At fixed \(d\), \(r\) increases with \(W\). Increasing \(d^2\) moves it toward unity. These bounds require the stated second moment during illumination. A scan of the relative phase using weak resonant fluorescence measures the electric-intensity fringe \(v^2 X+u^2Y\), and hence checks its contrast **after** wave-packet averaging. Independently determine the arm balance, phase origin and polarizations. Finite beam waists, parasitic reflections and polarizations outside the two-mode model also require a field map. Alternatively convolve a measured complex-field map with the measured atomic distribution.

## Example exposure and conditional precision

Use individual bosonic \(^{88}\mathrm{Sr}\) atoms on \({}^1S_0\to{}^1P_1\) at 461 nm (natural linewidth approximately \(\Gamma/2\pi=32\) MHz). The spin-zero ground state gives a scalar E1 response at negligible excited-state Zeeman splitting. The isolated opposite-parity \(J=0\to1\) resonance selects opposite-parity rank one, which excludes resonant M1 and E2 coupling to this line. Excited-state splittings, anisotropic stray fields, off-resonant transitions and weak branching require experimental checks. Single-Sr-atom cooling and imaging in optical tweezers and subsequent high-fidelity Sr lattice pinning have been demonstrated. A separate experiment demonstrated projection of an expanding single-atom wave packet onto a pinning lattice. These results establish individual elements of the protocol. [Norcia et al.](https://doi.org/10.1103/PhysRevX.8.041054) · [Strontium linewidth in the authors' paper](https://link.aps.org/pdf/10.1103/PhysRevX.8.041054) · [Imaging strontium in a pinning lattice](https://doi.org/10.1103/PhysRevLett.133.013401) · [Imaging an expanding single-atom wave packet](https://doi.org/10.1103/PhysRevLett.134.083403)

1. Prepare the transverse \(x,y\) modes near their ground states at a design trap frequency of 100 kHz in each direction and \(\bar n=0.1\). Switch off the tweezer for the probe. For \(m=88\,\mathrm u\) the thermal rms widths are 26.25 nm and 16.49 mm/s. Free expansion over a 0.30 µs pulse from this preparation increases the position rms by 1.8% before recoil. Check the full exposure including recoil against the 30 nm acceptance criterion.
2. Randomize node, antinode, blocked-arm plane-wave controls, both signs of \(q\) and probe-off shots. Apply a weak approximately 0.30 µs pulse. Tune the intensity to a measured mean \(\mu=0.50\) emitted photons per atom for both fringe positions, around a two-level saturation parameter of 0.02. Report linear extrapolations in power. Wait for residual excited-state decay. Calibrate pulse impulse with the same envelope on the single-plane-wave control to handle turn-on transients. For ideal in-plane dipoles, a circular, polarization-insensitive collection cone about \(z\) collects the same fraction of emitted photons for any normalized in-plane polarization, by rotational symmetry. Measure this efficiency, backgrounds and branching loss on separate or interleaved calibration shots. For example, 2,500 net independent detected photons are required for 2% Poisson count precision before background and scale errors.
3. After a calibrated free-flight time of 100 µs, project the atom onto a pinning lattice and read out its \(x\) coordinate. Calibrate the effective kick-to-position time with plane-wave shots, as kicks occur at different times in the finite pulse. Include position-dependent recapture, finite field of view and any transfer-induced displacement in the calibration. Use a release time and readout axis that keep gravity transverse or common to the reversals. Keep all initially accepted trials in the analysis with calibrated detection losses. The desired velocity statistic is the sign-reversed half-difference of the mean displacements divided by the effective flight time.
4. With \(v_r=\hbar k/m=9.836\) mm/s, (1) predicts a half-difference \(\mu u v_r=2.839\) mm/s, or 0.284 µm after flight. The node flux-only prediction is at most 19.854% of that displacement. The antinode flux-only prediction is at least 233.740% when intensities have been matched by counts. Comparing the pair checks a varying residual with a fixed force per photon. The normalized impulse must also agree with the plane-wave controls.

For a **planning estimate**, approximate weak scattering by independent Poisson kicks. The normalized E1 emission density is proportional to \(1-|\hat n\cdot e|^2\) for a unit dipole vector \(e\). Its longitudinal direction cosine has second moment \((2-|e_x|^2)/5\le2/5\), giving the kick variance estimate \(\mu v_r^2(u^2+2/5)\). With independent position readout noise of 0.30 µm rms and flight time \(t_f\), the single-shot velocity rms forecast is
\[
 \sqrt{\sigma_v^2+(\sigma_x/t_f)^2+(0.30\,\mu\mathrm m/t_f)^2+
         \mu v_r^2(u^2+2/5)}=17.79\ \mathrm{mm/s}.
\]
This uses a thermal preparation with zero initial position–momentum covariance. Counting fluctuations, correlations between motion and scattering, and detector drifts are measured in pilot runs. With 10,000 independent trials **per sign at the node**, the forecast standard error of the half-difference is 4.43% of the E1 impulse. Counts and field calibration require additional shots. Use the actual subensemble variances and run-to-run covariance in final confidence intervals.

The following are proposed upper allowances, each expressed as a fraction of the E1 node impulse. They are acceptance criteria for a future experiment.

| Residual contribution | Combined allowance | Experimental control |
|---|---:|---|
| Photon number, effective time and absolute readout scale | 2.0% | Count-efficiency and branching calibration, interleaved plane-wave impulse and time-of-flight calibrations |
| Beam geometry, gradients and projection | 1.0% | Map the two longitudinal projections, wavefronts and residual longitudinal intensity slope. For \(\lvert\Delta\rvert/\Gamma\le0.01\) and \(\lvert\partial_x\ln I_E\rvert\le0.05k\), where \(I_E=E^*\cdot E\), the resonant linear gradient fraction is at most \((2\lvert\Delta\rvert/\Gamma)\lvert\partial_x\ln I_E\rvert/(2ku)<0.00087\). Bound differential transverse-force leakage by axis calibration. |
| Directional emission, including interference between multipoles | 1.0% | Test forward–backward emission including polarization and angular acceptance. For emission at the probe frequency require \(\lvert\langle n_x\rangle\rvert<0.01u\), or directly bound the mean emitted longitudinal momentum per counted photon with measured photon frequencies. |
| Optical-model and finite-pulse error beyond (2) | 2.0% | Reconstruct the two incident vector fields, vary pulse duration and probe power, extrapolate to linear response and check the fluorescent fringe scan against independently mapped field and motional width |
| Differential release, catch and detection bias | 2.0% | Interleave no-probe and propagation-reversed controls, fit time-of-flight dependence, calibrate recapture against position and initial occupancy |

Adding these nuisance allowances linearly gives 8.0% of the E1 impulse. Together with the finite-width ceiling, the forecast node separation from a calibrated flux-only model is \((1-0.19854-0.08)/0.04431=16.3\) statistical standard errors. This is a conditional sensitivity estimate. A reported exclusion would require measured upper confidence bounds on the nuisance terms, the distribution of the actual half-difference and the stated calibration shots.

The reproducibility script checks (2) by summing the incident travelling phasors, reproduces the error budget, and evolves an optical Bloch model with two excited Cartesian dipoles, polarization variation, different detunings, finite pulses and final decay. It obtains the force by spatially differencing the drive Hamiltonian and independently records the expected photon count. Run `python3 -IB verify_atom.py`. The reference run is recorded in [atom_output.txt](atom_output.txt).
