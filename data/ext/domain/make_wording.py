#!/usr/bin/env python3
"""Proposed replacement wording (nothing in paper/ is changed). Writes WORDING_PROPOSAL.md, and applies every replacement to a
COPY of paper/ given as argv[1], refusing unless each old text occurs exactly once."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
R = []   # (id, file, why, old, new)
R.append(("B1", "appendix_B.tex", "explicit tree; crossing moved, so that the chain's square at spin 0.9 does not meet it",
r"""Let $K_k$ be a compact tree joining every finite branch point of $c_0$ (the zeros of $B$
and $\pm ia$), crossing $\mathbb R$ only at $u=z/a=1$ (inside the rod, for every $0<a<1$), and $U_a=\mathbb P^1
\setminus K_k$.""",
r"""Let $0<k\le30/7$ and let $K_k$ be the union of the straight segments from $z_*=\tfrac9{10}a$ to
every finite singular point of $c_0$ (the zeros of $B$ and $\pm ia$). It is compact and star-shaped about $z_*$, hence a tree. No
singular point is real, so $K_k$ meets $\mathbb R$ only at $z_*$, which lies inside the rod at each of our spins
($1-\sqrt{1-a^2}<z_*<1+\sqrt{1-a^2}$). For $0<k\le4$ all singular points lie in $|z|\le a$, so $K_k\subset\{|z|\le a\}$; at
$a=0.9$ and $2\le k\le4$ their real parts are at most $0.517$, so $K_k\subset\{\operatorname{Re}z\le0.81\}$. For $4\le k\le30/7$
they are imaginary and $K_k\subset\{0\le\operatorname{Re}z\le z_*\}$. Put $U_a=\mathbb P^1\setminus K_k$."""))
R.append(("B2", "appendix_B.tex", "the crossing point in the proof of the lemma on omega and gamma",
r"""the tree $K_k$ meets $\mathbb R$ only at
$u=1$, inside the rod""", r"""the tree $K_k$ meets $\mathbb R$ only at
$z_*$, inside the rod"""))
R.append(("C1", "appendix_C.tex", "the domains must be bounded and lie in W; the fourth one is replaced",
r"""(Appendix~\ref{app:analytic}); and the end-sliver loops in the half-plane $\operatorname{Re}z>0$
(Appendix~\ref{app:sliver}). Each domain is connected, contains a piece of the real lower outer axis (so a piece of
$\Gamma_0$), and on each $c_0$ is single-valued (shown in the appendix named).""",
r"""(Appendix~\ref{app:analytic}); and the end-sliver loops in the bounded domain $D_k\subset W$ of
Appendix~\ref{app:sliver}. The first three are cut off at a large radius $|z|<R$, so that $D$ is bounded; they miss $K_k$
(Appendix~\ref{app:prop2}) and contain a stretch of the real axis near $z=-R$. Each domain is connected, contains a piece of the real
lower outer axis (so a piece of $\Gamma_0$) on which $c_0$ is the branch continued through $z=\infty$ that
Lemma~\ref{lem:eminus} requires, and on each $c_0$ is single-valued (shown in the appendix named). If the double cover $y^2=P$ is
disconnected over a domain, each component carries both the loops and the real piece."""))
R.append(("H1", "appendix_H.tex", "the domain paragraph: H does not carry a piece of the physical axis; replaced by a bounded domain in W",
r"""So the open half-plane $H=\{\operatorname{Re}z>0\}$ contains no
singular point of $c_0''$; it is simply connected, and $c_0$, $c_0'$, normalised by integration from $+\infty$ along
paths in $H$, are single-valued and holomorphic on $H$. $H$ contains the piece $(0,1-\sqrt{1-a^2})$ of the real lower
outer axis, so the domain $H\setminus\{G_1G_2=0\}$ is connected, contains a piece of $\Gamma_0$, and contains the loops.""",
r"""So $K_k\subset\{0\le\operatorname{Re}u\le9/10\}$ (Appendix~\ref{app:prop2}), and the open half-plane $H=\{\operatorname{Re}z>0\}$
contains no singular point of $c_0''$. Let $s_k$ be the largest modulus $|u|$ of a singular point ($s_k=|w_-|^{1/2}$ with $w_-$ the root of
larger modulus for $4<k<30/7$, and $s_k=1$ at $k=4$ and at $k=30/7$), fix a finite $R_k>\max(s_k,10)$, and set
\[
D_k=\{|u|<R_k\}\setminus\big(K_k\cup\{f_0=0\}\cup\{G_1G_2=0\}\big)\subset W .
\]
$D_k$ is bounded and connected (a disc minus a compact tree minus isolated points), and $c_0$, $c_0'$ are single-valued on it
(Appendix~\ref{app:prop2}). It contains the loops: every box on which the coefficient is enclosed has $\operatorname{Re}u\ge6.41$,
$2.90$, $1.90$, $1.51$ at $a=0.3,0.6,0.8,0.9$, to the right of $K_k$, and the points $f_0G_1G_2=0$ are removed as in
Appendix~\ref{app:reduction}. It contains $(-R_ka,1-\sqrt{1-a^2})$, a piece of the real lower outer axis, reached from the loops by going
round all the singular points at $s_k<|u|<R_k$; there $c_0$ is the branch continued through $\infty$ that Lemma~\ref{lem:eminus} requires
($U_a$ is simply connected). On $\operatorname{Re}u>9/10$, where the certificates work, this $c_0$ is the one obtained by integrating from
$+\infty$ in that half-plane.

\emph{The half-plane itself is not such a domain.} On $(0,1-\sqrt{1-a^2})$ the branch continued straight in $H$ is
$c_H(z)=\int_z^\infty(s-z)c_0''\,ds$ and the physical one is $c_L$, the continuation through $\infty$. With $I=\int_{\mathbb R}c_0''\,ds<0$ (the
straight branch of $c_0''$, even and negative), $c_H-c_L=-zI$ for $4\le k<30/7$, where both are negative, and $c_H+c_L=-zI$ at $k=30/7$, where
$c_L>0$; so $c_H^2\ne c_L^2$ and the equation differs. Versions~2 and~3 of this paper used $H$; the loops, the certificates and the
numbers are the same.

\emph{The size of the surface.} For $k<30/7$ the surface $\Gamma_0$ over $D_k$ is continued round the outermost pair at $|u|=s_k$, with
$s_k^2\sim120/(7L)$ as $L\to0$; at the lower ends $k=30/7-\delta_a$ this is $s_k\approx1.05\times10^7$, $2.4\times10^5$,
$5.8\times10^4$, $4.8\times10^4$ at $a=0.3,0.6,0.8,0.9$. It grows without bound as $k\to30/7^-$, so nothing is uniform there, and nothing below needs
uniformity; at $k=30/7$ the pair is absent and $D_k$ is of fixed size. A path from the loops to the lower axis that crosses the imaginary
axis at most once, and at $|u|<s_k$, arrives on another branch ($c_H$, or one with $c_0''$ of the opposite sign), so such a shortcut is not available."""))
R.append(("H2", "appendix_H.tex", "the sentence on where the loops lie",
r"""all loops are based at a real point $u_0$ and lie in $\operatorname{Re}u>0$: two""",
r"""all loops are based at a real point $u_0$ and lie in $\operatorname{Re}u>9/10$: two"""))
R.append(("D1", "appendix_D.tex", "the sign on the left at the endpoint, and that the equation sees the twist squared",
r"""$c_0^-=-c_0/(f_0^2+c_0^2)$.""",
r"""$c_0^-=-c_0/(f_0^2+c_0^2)$. At $k=30/7$ the leading coefficient of $B$ vanishes, $\sqrt B\sim\sqrt{120/7}\,u$ is odd
at infinity, and $\sqrt B<0$ on the lower outer axis, while for $k<30/7$ it is even and $\sqrt B>0$ there; so the lower-axis twist
changes sign as $k\to30/7^-$. The equation \eqref{eq:nve} depends on $c_0$ only through $c_0^2$, so it is unaffected."""))
R.append(("M1", "main.tex", "the loops paragraph of section 2",
r"""three loops in the open half-plane $\operatorname{Re}z>0$, which is free
of $c_0$'s singularities (Appendix~\ref{app:sliver}).""",
r"""three loops to the right of the tree $K_k$ that joins
$c_0$'s singularities (Appendices~\ref{app:prop2} and~\ref{app:sliver}).""" ))
R.append(("M2", "main.tex", "the counts: the half-plane is not free of branch points for k < 4 or complex k",
r"""at $a=0.9$). Three degenerate cases were resolved after the counts""",
r"""at $a=0.9$). For $k<4$, and for complex $k$, some singular points of $c_0$ have positive real part; in this picture $c_0$ is
continued in a disc that contains the loops and has the branch points outside it, a condition the code checks in floating point at each sampled $k$. Three degenerate cases were resolved after the counts"""))
R.append(("M3", "main.tex", "the remark on spin 0.6: the same surface",
r"""possible finitely many exceptions on $[3,4]$ remain.""",
r"""possible finitely many exceptions on $[3,4]$ remain. For these $k$ the surface is the one of Appendix~\ref{app:sliver}, continued round
the outermost singular points of $c_0$ (Limits)."""))
R.append(("M4", "main.tex", "Limits: the class of integrals on the end sliver and in the remark",
r"""\item Only integrals meromorphic near the complexified orbit are excluded; integrals real-analytic on the physical""",
r"""\item On the end sliver (and, at spin $0.6$, on $[4,30/7]$ in the remark after Theorem~\ref{thm:main}) ``the complexified orbit'' is
the surface over the domain $D_k$ of Appendix~\ref{app:sliver}, continued round all the singular points of $c_0$. For $k<30/7$ the outermost pair is
at $|z|=a\,s_k$, between $4.8\times10^4$ and $1.05\times10^7$ times $a$ at the lower ends of the slivers and unbounded as $k\to30/7^-$, so
the class of excluded integrals is smaller than one would expect from the loops alone; at $k=30/7$ the pair is absent. Versions~2 and~3 described a half-plane instead, which does not
contain a piece of the physical orbit (Appendix~\ref{app:sliver}).
\item Only integrals meromorphic near the complexified orbit are excluded; integrals real-analytic on the physical"""))

if __name__ == "__main__":
    out = ["# Proposed replacement wording (for the cold reader; `paper/` is unchanged)", "",
           "*Generated by `make_wording.py`, which also applies every replacement to a copy of `paper/` and refuses unless each old",
           "text occurs exactly once. Old text is as at f0c4b9d.*", ""]
    for i, f, why, o, n in R:
        out += [f"## {i}: {f}", f"*{why}*", "", "OLD", "```latex", o, "```", "NEW", "```latex", n, "```", ""]
    open(os.path.join(HERE, "WORDING_PROPOSAL.md"), "w").write("\n".join(out))
    if len(sys.argv) > 1:
        for i, f, why, o, n in R:
            p = os.path.join(sys.argv[1], f); s = open(p).read()
            c = s.count(o)
            print(i, f, "occurrences", c)
            if c != 1:
                sys.exit("REFUSED: " + i)
            open(p, "w").write(s.replace(o, n))
        print("all applied to the copy", sys.argv[1])
