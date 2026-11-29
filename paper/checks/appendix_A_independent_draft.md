# Appendix A (draft): the normal variational equation along the symmetry axis

*Independent derivation. Every displayed identity below is checked symbolically by
`nve_derivation_check.py` (36 checks, all PASS; numbering of the checks is given in brackets).*

## A.1 Setting and Hamiltonian

We write the stationary axisymmetric vacuum metric in Weyl–Papapetrou form ($G=c=1$),
$$
ds^2=-f\,(dt-\omega\,d\phi)^2+f^{-1}\!\left[e^{2\gamma}\,(d\rho^2+dz^2)+\rho^2\,d\phi^2\right],
\qquad f,\omega,\gamma \text{ functions of } (\rho,z).
$$
The $(t,\phi)$ block has determinant $-\rho^2$, and the geodesic Hamiltonian
$H=\tfrac12 g^{ab}p_ap_b$ is [1a, 1b]
$$
H=\tfrac12\Big[f e^{-2\gamma}\big(p_\rho^2+p_z^2\big)-\frac{p_t^2}{f}+\frac{f}{\rho^2}\big(p_\phi+\omega\,p_t\big)^2\Big],
\qquad H=-\tfrac12\mu^2 .
$$
Hamilton's equations generate the affine parameter $\lambda$ with $\dot x^a=g^{ab}p_b$; for $\mu=1$,
$\lambda=\tau$ is proper time. The conserved momenta are $p_t=-E$ and $p_\phi=L_z$; we take $L_z=0$.

Near a regular, elementarily flat segment of the axis,
$$
f=f_0(z)+f_2(z)\rho^2+O(\rho^4),\qquad \omega=\omega_2(z)\rho^2+O(\rho^4),\qquad
\gamma=\gamma_2(z)\rho^2+O(\rho^4).
$$

## A.2 Near-axis content of the vacuum equations

Introduce the twist potential $\chi$ by
$$
f^2\,\partial_\rho\omega=\rho\,\partial_z\chi,\qquad f^2\,\partial_z\omega=-\rho\,\partial_\rho\chi ,
$$
whose integrability condition $\partial_\rho(f^2\omega_\rho/\rho)+\partial_z(f^2\omega_z/\rho)=0$ is the
$t\phi$ field equation; indeed $R_{t\phi}+\omega R_{tt}=-\tfrac12\rho\,e^{-2\gamma}\,[\ldots]$ [2i]. The
real part of the Ernst equation $f\,\Delta\mathcal E=(\nabla\mathcal E)^2$, $\mathcal E=f+i\chi$
($\Delta$ the flat Laplacian in cylindrical coordinates), is
$$
f\,\Delta f=(\nabla f)^2-(\nabla\chi)^2 ,
$$
and is exactly $2e^{2\gamma}R_{tt}=0$ [2h]. The metric function $\gamma$ follows by quadrature,
$$
\partial_\rho\gamma=\frac{\rho}{4f^2}\Big[f_\rho^2-f_z^2+\chi_\rho^2-\chi_z^2\Big],\qquad
\partial_z\gamma=\frac{\rho}{2f^2}\Big[f_\rho f_z+\chi_\rho\chi_z\Big].
$$

On the axis, $\Delta f=4f_2+f_0''$, $(\nabla f)^2=f_0'^2$ and $(\nabla\chi)^2=\chi_0'^2$, where
$\chi_0(z)$ is the axis value of $\chi$ and $'=d/dz$. The first twist relation at $O(\rho)$ gives
$2f_0^2\omega_2=\chi_0'$. Hence
$$
\boxed{\;\chi_0'=2f_0^2\,\omega_2,\qquad
f_2=\frac{f_0'^2-\chi_0'^2-f_0f_0''}{4f_0}=\frac{f_0'^2-f_0f_0''}{4f_0}-f_0^3\omega_2^2,\qquad
\gamma_2=-\frac{f_0'^2+\chi_0'^2}{8f_0^2}=-\frac{f_0'^2}{8f_0^2}-\frac{f_0^2\omega_2^2}{2}\;}
$$
The $f_2$ relation is the Ernst equation at $\rho=0$, and the $\gamma_2$ relation is the $\rho$-quadrature at
$O(\rho)$. As an independent route, the script computes the Ricci tensor of the metric directly, inserts
the series, and solves: $R_{tt}|_{\rho=0}=0$ gives $f_2$ [2b], and $R_{zz}|_{\rho=0}=0$ gives
$\gamma_2$ [2c]. $R_{\rho\rho}$ and $R_{\phi\phi}$ repeat the $R_{tt}$ condition [2d]. $R_{\rho z}$ at
$O(\rho)$, which is the $z$-quadrature, then holds identically [2e]. No component of the Ricci tensor is
singular on the axis [2a]. Both routes agree [2f, 2g]. $\omega_2$ (equivalently $\chi_0'$) is free axis
data at this order, and the $t\phi$ equation fixes $\omega_4$, not $\omega_2$.

*Control.* The script checks the relations on Kerr ($M=1$, $a=\tfrac12$), using
$f=1-2Mr/\Sigma$ and $\omega=-2Mar\sin^2\theta/(\Sigma-2Mr)$ from Boyer–Lindquist, written in
Weyl coordinates via prolate spheroidal $(x,y)$. That transcription is Ricci-flat at a test point,
and the same test fails when $e^{2\gamma}$ is perturbed [6a, 6a′]. Its axis data
$f_0=(z^2-\sigma^2)/((z+M)^2+a^2)$ and $\chi_0=2aM/((z+M)^2+a^2)$ [6b] satisfy all three relations
at $z=3$ [6c–6f]. With the twist convention above and the Ernst potential
$\mathcal E=(\xi-1)/(\xi+1)$, $\xi=px+iqy$, the sign comes out as $\chi_0'/(2f_0^2\omega_2)=+1$.

## A.3 Transverse Cartesian expansion

The coordinate $\phi$ is singular on the axis, so we use $x=\rho\cos\phi$, $y=\rho\sin\phi$. Then
$p_\rho^2+p_\phi^2/\rho^2=p_x^2+p_y^2$, $\rho\,p_\rho=xp_x+yp_y$ and $p_\phi=L_z\equiv xp_y-yp_x$.
Every coefficient is a regular function of $\rho^2=x^2+y^2$, including $\omega/\rho^2$ and
$(e^{-2\gamma}-1)/\rho^2$ [3a]. After scaling $(x,y,p_x,p_y)\to\epsilon(x,y,p_x,p_y)$:

* the $O(\epsilon)$ term vanishes, so $x=y=p_x=p_y=0$ is invariant and the axis carries geodesics [3b];
* the term $f(e^{-2\gamma}-1)p_\rho^2$ is quartic and drops out, so $\gamma$ enters only through
  $f e^{-2\gamma}p_z^2$ [3e];
* the quadratic part is [3c]
$$
H_2=H_A+c\,L_z,\qquad
H_A=\tfrac12 f_0\,(p_x^2+p_y^2)+\tfrac12\,\Omega\,(x^2+y^2),\qquad
c=f_0\,\omega_2\,p_t=-E\,f_0\,\omega_2=-\frac{E\,\chi_0'}{2f_0},
$$
$$
\Omega=(f_2-2f_0\gamma_2)\,p_z^2+\frac{E^2 f_2}{f_0^2}+f_0\,\omega_2^2\,E^2 ,
$$
evaluated on the reference orbit $z(\lambda)$, $p_z(\lambda)$.

**Sign convention.** $c$ multiplies $L_z=xp_y-yp_x$ in $H$, with $H=\tfrac12g^{ab}p_ap_b$ and
$\lambda=\tau$. The $L_z$ term therefore rotates $(x,y)$ counter-clockwise at rate
$d\vartheta/d\tau=c$.

$H_A$ is rotation invariant, so $\{H_A,L_z\}=0$ [3d]. The flow of $H_A+c(\tau)L_z$ is the $H_A$ flow
composed with a rigid rotation by $\vartheta(\tau)=\int c\,d\tau$, and in $z$ this angle is
$d\vartheta/dz=c/\dot z=-E f_0\omega_2/\sqrt P$. The rotation decouples completely. In the co-rotating
frame, $x$ and $y$ obey the same equation, generated by $H_A$.

## A.4 The axis orbit

On $\rho=0$ with $L_z=0$, the constraint reads $\tfrac12(f_0p_z^2-E^2/f_0)=-\tfrac12\mu^2$, so
$p_z^2=P/f_0^2$. Because $\dot z=g^{zz}p_z=f_0p_z$ [4a],
$$
\dot z^{\,2}=P(z),\qquad P\equiv E^2-\mu^2 f_0(z),
$$
and consistently $\ddot z=\tfrac12 P'(z)$ [5e].

## A.5 The NVE and its reduction

Inserting the vacuum relations of §A.2 together with $p_z^2=P/f_0^2$ into $\Omega$, **the twist cancels
term by term** [5a]. In the $p_z^2$ coefficient,
$f_2-2f_0\gamma_2=(2f_0'^2-f_0f_0'')/(4f_0)$, because the $-\chi_0'^2$ in $f_2$ cancels the $+\chi_0'^2$
from $\gamma_2$. In the $E^2$ terms, $f_2+f_0^3\omega_2^2=(f_0'^2-f_0f_0'')/(4f_0)$, because the
frame-dragging term $f_0\omega_2^2E^2$ cancels the $-\chi_0'^2$ in $f_2$. So [5b]
$$
\Omega=\frac{P\,(2f_0'^2-f_0f_0'')+E^2\,(f_0'^2-f_0f_0'')}{4f_0^3}.
$$
From $H_A$ we have $\dot x=f_0p_x$ and $\dot p_x=-\Omega x$, which gives [5c]
$$
\ddot x-\frac{\dot f_0}{f_0}\,\dot x+f_0\,\Omega\,x=0\qquad(\text{identically for }y).
$$

**Change of independent variable.** Away from turning points ($P\neq0$), set
$d/d\tau=\dot z\,d/dz$ with $\dot z^2=P$, so that $d^2/d\tau^2=P\,d^2/dz^2+\tfrac12P'\,d/dz$ [5d]:
$$
x''+a(z)\,x'+b(z)\,x=0,\qquad a=\frac{P'}{2P}-\frac{f_0'}{f_0},\qquad b=\frac{f_0\Omega}{P}.
$$

**Gauge.** The factor that removes the first-derivative term is $A=\exp(-\tfrac12\int a\,dz)$,
which evaluates to [5f, 5g]
$$
x=f_0^{1/2}\,P^{-1/4}\,v .
$$
Then $v''+I\,v=0$ with $I=b-\tfrac12a'-\tfrac14a^2$. Collecting terms: the $f_0'^2/f_0^2$ coefficients
add to $\tfrac34-\tfrac12-\tfrac14=0$, the $f_0''/f_0$ terms cancel, and the remaining $\mu^2$ terms
cancel once $P'=-\mu^2f_0'$ and $P''=-\mu^2f_0''$ are used. What survives is $\tfrac14-\tfrac1{16}$ of
$(P'/P)^2$:
$$
\boxed{\;v''+\frac{3}{16}\Big(\frac{P'}{P}\Big)^2 v=0,\qquad P=E^2-\mu^2 f_0(z)\;}
$$
This holds exactly, for arbitrary axis data $f_0(z)$, $\chi_0(z)$, energy $E$ and mass $\mu$ [5h].

The vacuum relations are essential to this result. With generic, non-vacuum $f_2,\gamma_2,\omega_2$ the
identity fails, and the residual is exactly $(f_0/P)\,(\Omega_{\rm generic}-\Omega_{\rm vac})$
[5i, 5j]. As an end-to-end check on exact Kerr, $\Omega$ is built from the metric's own expansion
coefficients, with no vacuum relations used, at $z=3$, $E=\tfrac{19}{20}$, $\mu=1$; it reproduces
$I=\tfrac3{16}(P'/P)^2$ [6g]. The same check fails if the frame-dragging term $f_0\omega_2^2E^2$ is
dropped [6h].

## A.6 Remarks

1. **Role of the twist.** The twist ($\omega_2$, equivalently $\chi_0'$) does not enter the reduced
   equation at all. It appears in two places only, and drops out of both:
   * a pure rotation of the transverse plane, $c=-Ef_0\omega_2=-E\chi_0'/(2f_0)$, which factors out
     because $\{H_A,L_z\}=0$;
   * three contributions to $\Omega$, which cancel by the vacuum relations.

   The NVE depends on the solution only through $f_0(z)$, via $P$, and is the same for static and
   stationary vacua with the same $f_0$.
2. **Turning points.** At a simple zero $z_*$ of $P$, where $\dot z=0$, the reduced equation has a regular
   singular point with exponents given by $s(s-1)+\tfrac3{16}=0$, so $s=\tfrac14,\tfrac34$. The
   $\tau\to z$ change of variable is only valid between turning points. The $\tau$-form NVE of §A.5 is
   regular there.
3. **Null geodesics.** For $\mu=0$, $P=E^2$ is constant and the equation reduces to $v''=0$.

## A.7 Assumptions beyond the statement

* $f_0>0$ on the segment (no ergoregion on the axis), so that $g^{zz}=f_0>0$ and $f_0^{1/2}$ is real.
* Regularity: $f,\omega,\gamma$ are smooth functions of $\rho^2$, with $\omega=O(\rho^2)$, i.e. no
  Misner string on the segment. We use the twist-potential sign convention
  $f^2\omega_\rho=\rho\chi_z$; only the sign of $c$ written in terms of $\chi_0'$ depends on it.
* $P>0$ on the stretch considered, and a fixed branch $\dot z=+\sqrt P$; the result depends only on
  $\dot z^2$.
