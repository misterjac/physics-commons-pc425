# A two-beam null experiment in a homogeneous vacuum

## What the experiment can decide

Use time-averaged peak phasors with time factor $e^{-i\omega t}$, $k=\omega/c$, $Z=\sqrt{\mu_0/\epsilon_0}$. Set $p=\epsilon_0\alpha_e E$, $m=\alpha_m H$ for an isotropic, nonchiral point probe in vacuum. Both polarizabilities have units of volume and include radiative damping. The exciting fields exclude the probe's own radiation. Put $C_{E,i}=\operatorname{Im}\sum_j E_j^*\partial_iE_j$ and analogously for $H$. To electric and magnetic dipole order in unbounded vacuum the mean force is
$$
 F_i=\frac{\epsilon_0\alpha_e'}4\partial_i|E|^2
  +\frac{\mu_0\alpha_m'}4\partial_i|H|^2
  +\frac{\epsilon_0\alpha_e''}2 C_{E,i}
  +\frac{\mu_0\alpha_m''}2 C_{H,i}
  -\frac{k^4}{12\pi c}
       \operatorname{Re}\!\left[\alpha_e\alpha_m^*(E\times H^*)_i\right].
 \tag{1}
$$
Primes mean real and imaginary parts here. The first four terms follow from the incident–dipole Lorentz force and its magnetic dual. The last is the directional recoil of the electric and magnetic **scattered fields interfering with each other**. It follows from their far-field momentum flux, using $\int n_i n_j\,d\Omega=4\pi\delta_{ij}/3$; a single oscillating dipole by itself has fore–aft symmetric radiation. Radiation pressure from a lossless electric dipole remains possible because its dynamic $\alpha_e''$ includes scattering. [Marqués, Edelstein and Serena](https://doi.org/10.1140/epjp/s13360-021-01138-z) · [Single electric-dipole derivation](https://doi.org/10.1103/PhysRevLett.102.113602)

Define $\Pi=\operatorname{Re}(E^*\times H)/(2c^2)$ and $S_E=\epsilon_0\operatorname{Im}(E^*\times E)/(4\omega)$, the electric part of the dual-symmetric spin. Maxwell's equations and $\nabla\cdot E=0$ imply
$$
 F^{e}_{i,\rm diss}=\frac{\epsilon_0\alpha_e''}{2} C_{E,i}
      =\omega\alpha_e''(\Pi_i-[\nabla\times S_E]_i).                 \tag{2}
$$
The proportionality $\omega\alpha_e''\Pi$ alone fits a single traveling plane wave, where the curl is zero. In (2) the spin correction can be identified as the difference from that calibrated flux-only prediction. It is not a second independently tunable material coupling. The same force is fully described as transfer of canonical momentum. A local force measurement cannot choose between these algebraically identical descriptions. Magnetic readout uses $S_H=\mu_0\operatorname{Im}(H^*\times H)/(4\omega)$.

## Crossing two propagating waves

Choose $0<u<1$, $v=\sqrt{1-u^2}$, $s=\pm1$ and directions $(su,\pm v,0)$. Give the first wave magnetic amplitude $+E_0\hat z/(2Z)$ and the second $-E_0\hat z/(2Z)$. Their electric amplitudes are fixed by Maxwell. Let $d=kvy$. The fields are
$$
 E_s=E_0e^{isku x}(-v\cos d\,\hat x+i s u\sin d\,\hat y),\qquad
 ZH_s=i E_0e^{isku x}\sin d\,\hat z .                               \tag{3}
$$
The incident total beam intensity, defined as the sum of magnitudes of the two individual fluxes, is $I_\Sigma=|E_0|^2/(4Z)$. In both switch settings all individual intensities match. The two-wave Maxwell and spin expressions can already be read off from the published interference calculation of Bekshaev, Bliokh and Nori. Here we specify a force-difference test, its calibration, errors and a finite-beam realization. [Two-wave interference, especially Eqs. (7)–(16)](https://doi.org/10.1103/PhysRevX.5.011039)

On the **entire plane** $y=0$, $H=0$, $\Pi=0$, and $|E|^2=|E_0|^2v^2$. Both intensity gradients vanish there in all directions. In fact their $x$ derivatives vanish everywhere. The electric field at the probe is linearly polarized, but its polarization varies across the plane. Direct differentiation gives
$$
 (S_E)_z=-\frac{\epsilon_0 |E_0|^2}{2\omega}suv\sin d\cos d,\qquad
 S_H=0,\qquad
 [\nabla\times S_E]_x\big|_0=-\frac{\epsilon_0|E_0|^2}{2c}suv^2 .
$$
Thus the odd force, $D=(F_{+,x}-F_{-,x})/2$, has
$$
 D_0=\frac{\epsilon_0 k |E_0|^2}{2}\,\alpha_e''u v^2
      =\frac{2k I_\Sigma}{c}\,\alpha_e''u(1-u^2).                    \tag{4}
$$
This force changes sign upon reversing the common propagation component. At the null the magnetic dipole is unexcited for every value of its scalar polarizability. Both its own force and electric–magnetic recoil vanish. For a known electrically selective probe an ordinary traveling beam calibrates the absolute coefficient in (4). On a mixed-response specimen the single traveling-wave force also contains its magnetic and recoil terms. An independently determined electric polarizability then tests the absolute prediction, while the two-polarization inversion below measures it from the nodal intercepts. A passive electric dipole with finite absorption or scattering has $\alpha_e''>0$. For a matched pure magnetic experiment apply a vacuum duality rotation to (3), $E\mapsto ZH,\; ZH\mapsto-E$. It gives an electric node and (4) with $\alpha_m''$.

**Optimality among two beams.** A single propagating vacuum plane wave cannot have $H=0$ and $E\ne0$. At an exact $H$ node of two noncollinear propagating plane waves their complex magnetic vectors cancel. Their common polarization must be normal to both propagation directions, hence linear up to phase; their magnitudes match. Rotating axes and translating the phase origin brings every such node to (3). Parallel beams cancel both fields; antiparallel beams have zero mean longitudinal force in this two-wave null. At fixed $I_\Sigma$ and polarizability, (4) is maximized at $u=1/\sqrt3$. The full crossing angle is $2\arccos(1/\sqrt3)\simeq109.47^\circ$. This optimization assumes unrestricted illumination directions. Under a smaller available aperture the best accessible $u$ maximizes the same elementary function on the allowed interval.

## Exact leakage and calibration inside the point-dipole model

Allow two arbitrary complex magnetic amplitudes $+A_+/Z$ and $-A_-/Z$ and denote
$$
 g=A_+e^{id}+A_-e^{-id},\quad h=A_+e^{id}-A_-e^{-id},\quad
 B=|g|^2+|h|^2=2(|A_+|^2+|A_-|^2)=4ZI_\Sigma,\quad
 q=|h|^2/B .
$$
Apart from the common phase, $E=(-vg,su h,0)$ and $ZH=(0,0,h)$. Thus $q$ is a dimensionless *measurable magnetic intensity*, ranging from zero to one. In comparing $s=\pm1$ keep the same beam intensities, relative phase and position distribution. Inserting these fields into (1) gives **exactly**
$$
 D(q)=\frac{2ku I_\Sigma}{c}
 \left[v^2\alpha_e''+
 q\left((u^2-v^2)\alpha_e''+\alpha_m''
                -\frac{k^3}{6\pi}\operatorname{Re}(\alpha_e\alpha_m^*)\right)\right].       \tag{5}
$$
The Poynting-only electric prediction at the same point is $(2ku I_\Sigma/c)\alpha_e'' q$. In particular the **intercept at $q=0$** isolates the single electric response even for a particle with a sizable magnetic polarizability. The slope contains the magnetic term and the interference; no Kerker tuning or zero of the real polarizability is required. Multiple phase settings with measured $q$ test linearity and determine the intercept. To use a nonzero intercept as evidence, propagate the uncertainty in the optical zero and beam powers: an unknown offset in $q$ is indistinguishable from an intercept if the slope is also unknown. A separate optical field measurement or a bounded alignment uncertainty is essential. For an $s$-independent distribution of probe positions, the exact expression simply uses $\langle q\rangle$, because (5) is affine. With different position distributions in the two otherwise ideal reversed settings, the exact expression uses their arithmetic mean of $q$. Unequal normalizations, residual gradients or differential detection biases require separate bounds.

For equal beam powers $q=\sin^2(kvy+\varphi/2)$ when the relative phase offset is $\varphi$. In particular $\langle q\rangle\le\langle(kvy+\varphi/2)^2\rangle$. For balanced phase and unequal real beam amplitudes $A_\pm=A(1\pm\eta)$ the minimum is $\eta^2/(1+\eta^2)$. Both give quadratic leakage. For arbitrary complex amplitudes, measuring the relative phase as well as both optical powers fixes $q$ directly. A conservative absolute error bound on using (4) without extrapolation is
$$
 |D-D_0|\le(2ku I_\Sigma/c)\,\langle q\rangle
 \left[|u^2-v^2|\,|\alpha_e''|+|\alpha_m''|
              +(k^3/6\pi)|\alpha_e\alpha_m|\right].
$$
The two switch settings have the same intensity gradients even for imbalanced power. For a finite beam envelope, these gradients can be nonzero along $x$. Phase-conjugate reversal preserves the three-dimensional intensities and subtracts the gradient contribution at identical sampled positions. Any residual difference between the two measured intensity gradients enters (1) with its explicitly calibratable coefficient. The estimates refer to an achiral scalar point dipole in vacuum. A chiral or general bianisotropic probe can create a magnetic moment in response to $E$ at $H=0$, and a nearby interface can produce asymmetric reradiation; those situations require a different recoil calibration.

## Recovering both individual dipoles and the recoil from forces

The two polarizations and a phase scan also provide an identifiability test on a **single mixed-response specimen**, with electric and magnetic polarizabilities both unknown. Define $a=\alpha_e''$, $b=\alpha_m''$, $r=k^3\operatorname{Re}(\alpha_e\alpha_m^*)/(6\pi)$ and normalize the odd force by $2ku I_\Sigma/c$. Let $d_e(q)$ be the result in (3) and $d_m(q)$ its electromagnetic dual at the same normalized node offset. Duality swaps $a,b$ and leaves the axial recoil coefficient unchanged. The four ideal endpoint readings satisfy
$$
 d_e(0)=v^2a,\qquad d_m(0)=v^2b,\qquad
 d_e(1)=u^2a+b-r,\qquad d_m(1)=a+u^2b-r .                         \tag{6}
$$
Thus the two intercepts give $a,b$ separately, and either antinode gives $r$ by subtraction. Any additional reading tests the linear model. The fourth reading must obey $d_e(0)+d_e(1)=d_m(0)+d_m(1)$. More generally,
$$
 d_e(q)-d_m(q)=v^2(1-2q)(a-b).
$$
At $q=1/2$ the two polarizations must give the same odd force even for unequal electric and magnetic responses. Three independent contrast values are sufficient to determine the three real coefficients, and fewer independent linear readings cannot determine them in the generic mixed-dipole model. Recovery yields this real recoil coefficient; other complex polarizability components require additional measurements. If each normalized endpoint reading is known within $\delta$ and $q$ is independently calibrated, the absolute uncertainties from the first three equations are at most $\delta/v^2$ for either single-sector coefficient and $\delta[1+(1+u^2)/v^2]$ for $r$. A finite particle that passes the closure test can still share a coherent higher-multipole bias in its odd force. The [sphere calculation](finite-probe.md) bounds one such contribution.

## Finite transverse beam power without sacrificing the magnetic node

The plane-wave test can be realized as the limit of ordinary finite-width beams. There is also an exact monochromatic angular-spectrum construction with finite transverse power and the same magnetic nodal plane. For wave vectors $(K_x,\pm K_y,K_z)$ put $\mathbf K_\parallel=(K_x,0,K_z)$ and $K_y=\sqrt{k^2-|\mathbf K_\parallel|^2}>0$. Give a pair of components opposite magnetic polarizations tangential to $y=0$, along the unit vector proportional to $\mathbf K_\parallel\times\hat y$. Both are transverse. Take a smooth positive angular amplitude with compact support away from grazing incidence and zero tangential wave number, with $K_x>0$ and symmetric under $K_z\mapsto-K_z$. Superpose these pairs with the same amplitude for both directions. Each magnetic component then vanishes at $y=0$, so the total magnetic field and the electric–magnetic recoil vanish there. The square integrable angular spectrum gives finite incident power through transverse planes by Plancherel, with bounded direction cosines on the chosen support.

At the origin the electric amplitudes of each pair are real scalar multiples of $\mathbf K_\parallel/|\mathbf K_\parallel|$, of the same sign for all the pairs. Symmetry gives net electric polarization along $x$. The derivative $\partial_x E_x$ is a positive-weighted $iK_x$ times the same signed components. Consequently $C_{E,x}$ is nonzero, while $\partial_x|E|^2=0$ at the origin since the product is imaginary. Reflecting the propagation by $E\mapsto E^*$, $H\mapsto-H^*$ generates the opposite momentum signal with unchanged intensities. Compact spectral patches concentrated about the two central directions approach (3) and its local derivatives after normalization at the measurement position. Finite apertures or polarization impurities can be assessed experimentally through $H(0)$ and field gradients. A finite-duration drive must last long compared to the probe response and to an optical period for the monochromatic force calibration in (1). The finite-width construction requires coherent control of both beams and describes finite *power*, not a time-independent finite-energy pulse.
