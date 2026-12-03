# Finite isotropic spheres at the magnetic-field node

Consider a homogeneous, local, nonmagnetic, isotropic sphere of radius $a$ in vacuum, with scalar relative permittivity $\varepsilon$ at real frequency $\omega$, centered on the proposed magnetic node. Use $e^{-i\omega t}$, $k=\omega/c$, $x=ka$ and $I_0=|E_0|^2/(2Z_0)$. The individual intensities of the two proposed beams are $I_0/4$. Denote their unit directions and electric vectors, normalized to $E_0$, by
$$
 d_\pm=s u\hat x\pm v\hat y,\qquad e_\pm=(-v\hat x\pm s u\hat y)/2,
 \quad u^2+v^2=1,\quad u,v>0,\quad s=\pm1.
$$
The fields on the plane $y=0$ obey $H=0$ and $|E|^2=v^2 |E_0|^2$. The sphere has a single scattering center on that plane. Its higher multipoles can respond to the nonzero field derivatives.

## The Maxwell-stress force including extinction and recoil

Write $F=(I_0/(ck^2)) f$, and define the dimensionless outgoing electric amplitude by $E_{\rm sc}/E_0\sim i e^{ikr} A(n)/(kr)$, where $n$ is the observation direction. The large-sphere Maxwell-stress integral is
$$
 f=4\pi\sum_h d_h\operatorname{Re}\big[e_h^*\cdot A(d_h)\big]
        -\int_{S^2} n |A(n)|^2\,d\Omega .                         \tag{1}
$$
The scattered field alone carries outward momentum $n|A|^2$. In the incident–scattered stress integral each incident wave is linear in its complex conjugate amplitude, so it interferes with the **entire** outgoing amplitude at its own forward direction. The angular stationary-phase formula $\int h(n)e^{iR(1-d\cdot n)}d\Omega=(2\pi i/R)[h(d)-e^{2iR}h(-d)]+O(R^{-2})$ for a fixed smooth angular amplitude supplies the forward extinction factor. The electric and magnetic traction terms cancel at the backward stationary point as the waves there are counterpropagating. The incident field alone has zero closed-surface force. This gives (1) with the stated amplitude convention. Multipolar Maxwell-stress derivations for structured incidence and force partition are given by [Jiang, Ng and Lin](https://arxiv.org/abs/1512.04201) and [Gouesbet, De Angelis and Ambrosio, *Optical forces and optical force partitions*](https://www.sciencedirect.com/science/article/abs/pii/S0022407323001796).

For a plane wave $(d,e)$ let $t=n\cdot d$ and $\Pi_n=I-nn^T$. The angular electric-multipole kernel in our convention is
$$
 K_l(d,e;n)={2l+1\over l(l+1)}
   [P_l'(t)\Pi_n e+P_l''(t)(n\cdot e)\Pi_n d].
$$
The corresponding magnetic kernel is $-n\times K_l(d,d\times e;n)$. They give the ordinary perpendicular and parallel Mie amplitudes by projection into the scattering plane. Multiply the kernels by the conventional outgoing Mie coefficients $a_l,b_l$ and sum over all incident waves. Here $\operatorname{Re}a_l\ge|a_l|^2$ for a passive sphere, with equality at zero absorption, and similarly for $b_l$. The kernel representation has a regular forward and backward limit. The benchmark against the independent single-plane-wave radiation pressure and optical theorem in the checker fixes the signs and normalizations.

At $l=1$, the excitation vectors entering the electric and magnetic kernels are $\sum_h e_h=-v\hat x$ and $\sum_h d_h\times e_h=0$. Consequently the **entire magnetic dipole amplitude vanishes for every sphere size**. In particular there is no electric–magnetic dipole recoil even where an isolated sphere has a large intrinsic $b_1$. This uses spherical symmetry, which diagonalizes the response in electric and magnetic multipole order. Off-center displacements in $y$, nonspherical particles, magnetoelectric response and substrates can change that conclusion.

The electric dipole and electric quadrupole radiate respectively
$$
 A_1=-\tfrac32 v a_1\Pi_n\hat x,\qquad
 A_2=5s u v a_2\Pi_n(-n_x\hat x+n_y\hat y).
$$
Insertion in (1) gives their combined axial force
$$
 f_x^{(1,2)}=s\pi u v^2\left[6\operatorname{Re}a_1+
          40u^2\operatorname{Re}a_2-12\operatorname{Re}(a_1a_2^*)\right].       \tag{2}
$$
Indeed, the extinction of $A_2$ uses the traceless tensor $M=\sum_h(d_h e_h^T+e_h d_h^T)=2suv(-\hat x\hat x^T+\hat y\hat y^T)$. The contraction entering extinction is $5\operatorname{Tr}(M^2)/4=10u^2v^2$ and both incident directions have axial component $su$. In the quadratic part the self contributions are even in $n$. The cross term uses $\int n_x^2(1-n_x^2+n_y^2)d\Omega=4\pi/5$. The remaining term in (2) is therefore electric dipole–electric quadrupole radiation recoil. Mirror symmetry about the $xy$ plane and reflection $y\mapsto-y$ set the other force components to zero. Reflection $x\mapsto-x$ maps the $s=+$ and $s=-$ excitations up to a common electric phase, so the exact full force reverses at every radius. Reversal alone also retains the quadrupole contamination.

## Size dependence with and without absorption

Use the dynamically calibrated electric dipole reference $f_D=6\pi s u v^2\operatorname{Re}a_1$. It can be obtained from the electrical dipole channel of the same sphere or calibrated from its polarizability. It incorporates dipolar retardation and radiation reaction. A quasi-electrostatic, purely real polarizability would predict zero scattering force for a lossless sphere if its radiative correction were omitted.

For fixed, nonresonant $\varepsilon$ with $\operatorname{Im}\varepsilon>0$, or for real $\varepsilon>0$, $\varepsilon\ne1$, the small-sphere series give
$$
 a_1=-{2i\over3}{\varepsilon-1\over\varepsilon+2}x^3+O(x^5),
 \qquad a_2=-{i\over15}{\varepsilon-1\over2\varepsilon+3}x^5+O(x^7).
$$
For each higher electric channel $a_l=O(x^{2l+1})$ and for a nonmagnetic sphere $b_l=O(x^{2l+3})$. At fixed positive loss, $f_D$ starts at $x^3$ and quadrupolar extinction gives
$$
 {f_x\over f_D}-1={10u^2\over9}\left|{\varepsilon+2\over 2\varepsilon+3}\right|^2 x^2+O(x^4).
                                                               \tag{3}
$$
At zero loss the partial-wave optical theorem makes $f_D$ start at $x^6$. Quadrupolar extinction begins at $x^{10}$, whereas dipole–quadrupole recoil begins at $x^8$. Thus
$$
 {f_x\over f_D}-1=-{\varepsilon+2\over5(2\varepsilon+3)}x^2+O(x^4).
                                                               \tag{4}
$$
At this order no other multipole contributes: in the absorbing case the next channels start at least at $x^7$ in extinction and the first recoil is order $x^8$. For a transparent dielectric, higher extinction terms start at $x^{10}$ and products of $a_1$ with $b_2$ or $a_3$ start at $x^{10}$ or higher. These estimates are pointwise in material parameters. The small-size and vanishing-loss limits do not commute. An absolute calibration that uses the static polarizability instead of $a_1$ must also account for the $O(x^2)$ relative dynamic dipole correction.

For a fixed real $r=\operatorname{Re}\varepsilon>0$, $r\ne1$, the transition with $\operatorname{Im}\varepsilon=\lambda x^3$, $\lambda\ge0$, also follows from (2). Write $A(r)=2(r-1)/[3(r+2)]$ and $B(r)=(r-1)/[15(2r+3)]$. Partial-wave unitarity at zero loss supplies the $A^2 x^6$ radiative real part of $a_1$, while analyticity of the Mie coefficients adds $\lambda A' x^6$ from absorption. The corresponding terms in $\operatorname{Re}a_2$ through order $x^8$ give $\lambda B'x^8$. Hence
$$
 \lim_{x\downarrow0}{f_x/f_D-1\over x^2}
   ={(20/3)u^2\lambda B'(r)-2A(r)B(r)\over A(r)^2+\lambda A'(r)}.
$$
This distinguishes the scattering-dominated and absorption-dominated limits when a low-loss material is used.

### A geometry-independent limitation for transparent spheres

For arbitrary coherent propagating plane waves put $e=\sum_h e_h$, $D_{ij}=\sum_h d_{h,i}e_{h,j}$, $M=D+D^T$ and $C=D e^*$. At the point of expansion $\operatorname{tr}D=0$ by transversality. The condition $H=0$ makes $D$ symmetric. The condition $\nabla |E|^2=0$ makes $C$ real. These statements hold for complex incident polarizations. The general electric dipole and quadrupole radiate $A_1=(3/2)a_1\Pi_n e$ and $A_2=(5/2)a_2\Pi_n M n$. Spherical integration using the second and fourth moments of $n$ gives $\int n (\Pi_n e)^*\cdot(\Pi_n M n)d\Omega=(4\pi/5)M e^*$. Thus the dipole extinction and the directed dipole–quadrupole recoil **subtracted** from that extinction are
$$
 f_D=6\pi\operatorname{Re}(a_1 C^*),\qquad
 f_{\rm rec}^{12}=6\pi\operatorname{Re}(a_1^*a_2 M e^*).
$$
At a gradient-free magnetic node these reduce to $6\pi\operatorname{Re}(a_1) C$ and $12\pi\operatorname{Re}(a_1^*a_2) C$. For an ordinary transparent dielectric sphere the leading $x^2$ fractional correction (4) consequently applies to *every* such illumination with $C\ne0$. At fixed probe and wavelength, a geometrical change or directional differencing of gradient-free magnetic nodes that cancels this leading recoil also cancels the leading dipole signal. Independent size/channel calibration or size variation supplies the missing discrimination. The absolute force still tends to the pure dipole result in the Rayleigh sense established above. The same argument applies to regular angular spectra with integrable plane-wave amplitudes by linearity and bounded kernels.

The earlier three-wave geometry has $(d,e)=(s\hat x,\hat y),(\hat y,s\hat x/2),(-\hat y,-s\hat x/2)$. Its $b_1$ also vanishes. The corresponding (2) reads $s\pi[6\operatorname{Re}a_1+20\operatorname{Re}a_2-12\operatorname{Re}(a_1a_2^*)]$. The coefficient in (3) then uses $5/9$ in place of $10u^2/9$, while (4) retains the same coefficient. The numerical checker covers both geometries.

## Numerical convergence and reproducible material example

For a fixed multipole cutoff $L$, the Cartesian components of $K_l$ are polynomials in $n$ of degree at most $l+1$. In the magnetic kernel, crossing with $n$ removes the terms parallel to $n$, giving degree at most $l$. Thus $n|A|^2$ has degree at most $2L+3$. For each monomial, equiangular azimuthal quadrature with $2L+4$ samples evaluates its azimuthal average exactly. The result either vanishes or is a polynomial in $n_z$ of degree at most $2L+3$, integrated exactly by $L+2$ Gauss–Legendre nodes. This controls the angular quadrature analytically in exact arithmetic.

Here is an explicit amplitude and force bound for the omitted radial orders, covering both numerical material models. Assume $x\le1$, $|\varepsilon|\le4$, $\operatorname{Re}\varepsilon\ge0$, with nonzero refractive index. For $l\ge7$ both $|a_l|$ and $|b_l|$ are bounded by
$$
 B_l={64 x^{2l+1}\over (2l+1)!!\,2^{l-1}(l-1)!}.                 \tag{5}
$$
To verify this let $\psi_l(z)=zj_l(z)$, $\chi_l(x)=-xy_l(x)$, $D_l(z)=z\psi'_l(z)/\psi_l(z)$. In the series $\psi_l(z)=z^{l+1}S_l(z)/(2l+1)!!$, the sum of absolute nonconstant terms in $S_l$ is at most $\exp(|z|^2/[2(2l+3)])-1$. The derivative recurrence gives $D_l=l+1-z^2 S_{l+1}/[(2l+3)S_l]$. In particular $|D_l-(l+1)|<1$ for $|z|\le2$, and $|\psi_l(x)|\le2x^{l+1}/(2l+1)!!$. Set $t_l=x\chi_{l-1}/\chi_l$. From $\chi_0=\cos x,\ \chi_1=\cos(x)/x+\sin x$ and $t_l=x^2/(2l-1-t_{l-1})$ one gets $0<t_l\le x^2$, $x\chi'_l/\chi_l=-l+t_l$ and $\chi_l\ge\cos(1)2^{l-1}(l-1)!x^{-l}$. The usual boundary matching gives each coefficient as $A/(A-iB)$, with $m^2=\varepsilon$,
$$
 A=\psi_l(x)[U D_l(x)-D_l(mx)],\quad
 B=\chi_l(x)[U(-l+t_l)-D_l(mx)],\qquad U=\varepsilon\ (a_l),\quad U=1\ (b_l).
$$
The real part of the second bracket is at most $-l$, so $|A/B|\le 5(l+2)|\psi_l|/(l\chi_l)\le7|\psi_l|/\chi_l<1/2$. Bounding $|A/(A-iB)|$ by $2|A/B|$ proves (5).

Set $T=\sum_h|e_h|$. The Markov inequality for real polynomials on $[-1,1]$ bounds $|P'_l|\le l^2$, $|P''_l|\le l^4$, so each angular kernel is bounded by $4l^3|e_h|$. If $j=L+1\ge7$, (5) and $B_{l+1}/B_l=x^2/[2l(2l+3)]$ imply an all-direction amplitude tail $\eta=16Tj^3 B_j$. Bounding the computed angular amplitude by $M_L=4T\sum_{l\le L}l^3(|a_l|+|b_l|)$ turns (1) into the dimensionless absolute force-error bound $4\pi\eta(T+2M_L+\eta)$. Floating point operations and the tabulated refractive index have their own uncertainties; the analytic tail bound addresses multipole truncation.

Run `python3 verify_finite_probe.py` with NumPy and SciPy installed. [The recorded run](finite_probe_output.txt) checks the optical theorem and ordinary single-beam force, verifies (2) for both test geometries, tests absence of $b_1$ even if its coefficient is set to one, and increases the angular quadrature. For $L=9$, $x\le0.6$ and the two materials the proven relative truncation error (units of $|f_D|$) is less than $2.2\times10^{-14}$.

For optical fused silica the measured Sellmeier law gives $n=1.449631$ at 1064 nm. Taking its transparent, uncoated, homogeneous-sphere model, radius 50 nm, $u=1/\sqrt3$, and intensity scale $I_0=10^9\ {\rm W/m^2}$ gives electric-dipole force $14.76258$ aN and full force $14.61816$ aN, a $-0.97826\%$ correction. These are predicted signals in vacuum. Bulk index, residual absorption, bead radius, position and incident power must be measured for a particular bead. For the separate absorbing model $\varepsilon=2.4+0.4i$ at $x=0.30$ the correction is $+0.97576\%$. This comparison does not assume these model optical constants describe silica. [Malitson, measured fused-silica dispersion](https://opg.optica.org/josa/abstract.cfm?URI=josa-55-10-1205)

The proposed discrimination uses the calibrated single-sector node and a finite-size extrapolation or model correction. Existing counterpropagating evanescent-wave Kerker-force proposals also suppress gradient and electric–magnetic interaction contributions at selected positions and explicitly address two independently responding dipoles. [Marqués, Edelstein and Serena, *A proposal to measure Belinfante’s curl of the spin optical force based on the Kerker conditions*](https://link.springer.com/article/10.1140/epjp/s13360-021-01138-z) · [*Roadmap for optical tweezers*](https://doi.org/10.1088/2515-7647/acb57b)
