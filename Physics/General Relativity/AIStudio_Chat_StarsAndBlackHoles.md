**Source:** https://aistudio.google.com/prompts/1zHGHMhFQ_d-t0U_kNjl6HzIGXeQJad6H

## System Instructions

Optional tone and style instructions for the model

---

### User

docs
progress_activity
192,114 tokens

can you give me a recap on all the main tensors and pseudo tensor to have in mind, ricci, etc
and the core properties of them, mostly about symmetries and stuff

---

### Model

Here is a recap of all the main tensors and non-tensor (“pseudo-tensor”) objects from these lecture notes, following the exact conventions of the course (signature 
(
−
,
+
,
+
,
+
)
(−,+,+,+)
, 4D spacetime unless stated otherwise).

1. Quick-Reference Summary Table
Object	Symbol	Type 
(
𝑟
,
𝑠
)
(r,s)
	True Tensor?	Key Symmetries	Indep. Comp. (4D)
Metric tensor	
𝑔
g
 (
𝑔
𝜇
𝜈
g
μν
	​

)	
(
0
,
2
)
(0,2)
	Yes	Symmetric: 
𝑔
𝜇
𝜈
=
𝑔
𝜈
𝜇
g
μν
	​

=g
νμ
	​

	
10
10

Connection / Christoffel	
Γ
𝜇
𝜈
𝜌
Γ
μ
νρ
	​

	—	No	Symmetric in lower indices: 
Γ
𝜇
𝜈
𝜌
=
Γ
𝜇
𝜌
𝜈
Γ
μ
νρ
	​

=Γ
μ
ρν
	​

	
40
40
 (of 
64
64
)
Riemann curvature	
𝑅
R
 (
𝑅
𝜇
𝜈
𝜌
𝜎
R
μ
νρσ
	​

)	
(
1
,
3
)
(1,3)
 / 
(
0
,
4
)
(0,4)
	Yes	Antisym. 
(
1
,
2
)
(1,2)
 & 
(
3
,
4
)
(3,4)
; pair-sym.; 1st Bianchi	
20
20
 (of 
256
256
)
Ricci tensor	
𝑅
𝜇
𝜈
R
μν
	​

	
(
0
,
2
)
(0,2)
	Yes	Symmetric: 
𝑅
𝜇
𝜈
=
𝑅
𝜈
𝜇
R
μν
	​

=R
νμ
	​

	
10
10

Ricci scalar	
𝑅
R
	
(
0
,
0
)
(0,0)
	Yes (scalar)	—	
1
1

Einstein tensor	
𝐺
G
 (
𝐺
𝜇
𝜈
G
μν
	​

)	
(
0
,
2
)
(0,2)
	Yes	Symmetric: 
𝐺
𝜇
𝜈
=
𝐺
𝜈
𝜇
G
μν
	​

=G
νμ
	​

	
10
10

Energy-momentum	
𝑇
T
 (
𝑇
𝜇
𝜈
T
μν
	​

)	
(
0
,
2
)
(0,2)
	Yes	Symmetric: 
𝑇
𝜇
𝜈
=
𝑇
𝜈
𝜇
T
μν
	​

=T
νμ
	​

	
10
10

Maxwell tensor	
𝐹
F
 (
𝐹
𝜇
𝜈
F
μν
	​

)	
(
0
,
2
)
(0,2)
	Yes	Antisymmetric: 
𝐹
𝜇
𝜈
=
−
𝐹
𝜈
𝜇
F
μν
	​

=−F
νμ
	​

	
6
6

Levi-Civita tensor	
𝜀
ε
 (
𝜀
𝜇
𝜈
𝜌
𝜎
ε
μνρσ
	​

)	
(
0
,
4
)
(0,4)
	Yes	Totally antisymmetric	
1
1

Kretschmann scalar	
𝐾
K
	
(
0
,
0
)
(0,0)
	Yes (scalar)	—	
1
1
2. Core Tensors of Spacetime & Gravitation
Metric Tensor (
𝑔
g
) and Inverse Metric (
𝑔
−
1
g
−1
) (Sec. 3.4)

Definition: A 
(
0
,
2
)
(0,2)
 pseudo-Riemannian (Lorentzian, index 
1
1
) tensor field; 
𝑔
−
1
g
−1
 is a 
(
2
,
0
)
(2,0)
 tensor satisfying 
𝑔
𝜇
𝜌
𝑔
𝜌
𝜈
=
𝛿
𝜇
𝜈
g
μρ
	​

g
ρν
=δ
μ
ν
	​

.

Symmetries & Properties:

Symmetric: 
𝑔
𝜇
𝜈
=
𝑔
𝜈
𝜇
g
μν
	​

=g
νμ
	​

 (
10
10
 independent components).

Non-degenerate: 
det
⁡
(
𝑔
𝜇
𝜈
)
≠
0
det(g
μν
	​

)

=0
, ensuring 
𝑔
−
1
g
−1
 exists and providing an isomorphism between tangent vectors and one-forms (metric duality: raising/lowering indices).

Metric compatibility: 
∇
𝜌
𝑔
𝜇
𝜈
=
0
∇
ρ
	​

g
μν
	​

=0
 (you can pull 
𝑔
𝜇
𝜈
g
μν
	​

 and 
𝑔
𝜇
𝜈
g
μν
 in and out of covariant derivatives freely).

Local Inertial Frame (LIF): At any event 
𝐶
C
, you can choose coordinates 
𝑋
𝜇
X
μ
 where 
𝑔
𝜇
𝜈
(
𝐶
)
=
𝜂
𝜇
𝜈
g
μν
	​

(C)=η
μν
	​

 and 
∂
𝜌
𝑔
𝜇
𝜈
(
𝐶
)
=
0
∂
ρ
	​

g
μν
	​

(C)=0
 (the second derivatives cannot all be set to zero).

Riemann Curvature Tensor (
𝑅
R
) (Sec. 3.7.2)

Definition: Measures the failure of covariant derivatives to commute (or the mismatch when parallel transporting a vector around an infinitesimal closed loop):

𝑅
𝛼
𝜌
𝛽
𝛾
=
∂
𝛽
Γ
𝛼
𝛾
𝜌
−
∂
𝛾
Γ
𝛼
𝛽
𝜌
+
Γ
𝜎
𝛾
𝜌
Γ
𝛼
𝛽
𝜎
−
Γ
𝜎
𝛽
𝜌
Γ
𝛼
𝛾
𝜎
R
α
ρβγ
	​

=∂
β
	​

Γ
α
γρ
	​

−∂
γ
	​

Γ
α
βρ
	​

+Γ
σ
γρ
	​

Γ
α
βσ
	​

−Γ
σ
βρ
	​

Γ
α
γσ
	​


Algebraic Symmetries (Eqs. 3.244–3.247) — lowering the first index (
𝑅
𝜇
𝜈
𝜌
𝜎
=
𝑔
𝜇
𝜆
𝑅
𝜆
𝜈
𝜌
𝜎
R
μνρσ
	​

=g
μλ
	​

R
λ
νρσ
	​

):

Antisymmetry in last two indices: 
𝑅
𝜇
𝜈
𝜎
𝜌
=
−
𝑅
𝜇
𝜈
𝜌
𝜎
R
μνσρ
	​

=−R
μνρσ
	​

.

Antisymmetry in first two indices: 
𝑅
𝜇
𝜈
𝜌
𝜎
=
−
𝑅
𝜈
𝜇
𝜌
𝜎
R
μνρσ
	​

=−R
νμρσ
	​

.

Pair symmetry: 
𝑅
𝜇
𝜈
𝜌
𝜎
=
𝑅
𝜌
𝜎
𝜇
𝜈
R
μνρσ
	​

=R
ρσμν
	​

.

First (algebraic) Bianchi identity: 
𝑅
𝜇
𝜈
𝜌
𝜎
+
𝑅
𝜇
𝜎
𝜈
𝜌
+
𝑅
𝜇
𝜌
𝜎
𝜈
=
0
R
μ
νρσ
	​

+R
μ
σνρ
	​

+R
μ
ρσν
	​

=0
 (cyclic permutation of the last three indices).

Result: Out of 
4
4
=
256
4
4
=256
 components, only 
20
20
 are independent.

Differential Identity — Second Bianchi Identity (Eq. 3.249):

∇
𝜇
𝑅
𝜈
𝜆
𝜌
𝜎
+
∇
𝜌
𝑅
𝜈
𝜆
𝜎
𝜇
+
∇
𝜎
𝑅
𝜈
𝜆
𝜇
𝜌
=
0
∇
μ
	​

R
ν
λρσ
	​

+∇
ρ
	​

R
ν
λσμ
	​

+∇
σ
	​

R
ν
λμρ
	​

=0

Key Role: 
𝑅
=
0
⟺
R=0⟺
 spacetime is flat. Encodes tidal forces via the geodesic deviation equation 
D
2
𝜉
𝛼
D
𝜆
2
=
𝑅
𝛼
𝜌
𝛽
𝛾
𝑋
𝜌
𝑋
𝛽
𝜉
𝛾
Dλ
2
D
2
ξ
α
	​

=R
α
ρβγ
	​

X
ρ
X
β
ξ
γ
.

Ricci Tensor (
𝑅
𝜇
𝜈
R
μν
	​

) (Sec. 3.9)

Definition: 
(
0
,
2
)
(0,2)
 tensor formed by contracting the first (upper) and third (second lower) indices of the Riemann tensor:

𝑅
𝜇
𝜈
=
𝑅
𝜌
𝜇
𝜌
𝜈
R
μν
	​

=R
ρ
μρν
	​


Symmetries & Properties:

Symmetric: 
𝑅
𝜇
𝜈
=
𝑅
𝜈
𝜇
R
μν
	​

=R
νμ
	​

 (
10
10
 independent components), which follows from the pair symmetry and antisymmetries of 
𝑅
𝛼
𝛽
𝛾
𝛿
R
αβγδ
	​

.

Note: Because of the antisymmetries of Riemann, contracting the 1st and 2nd indices gives 
0
0
 (
𝑅
𝜌
𝜌
𝜇
𝜈
=
0
R
ρ
ρμν
	​

=0
), and contracting 1st and 4th gives 
−
𝑅
𝜇
𝜈
−R
μν
	​

.

Vacuum EFE (with 
Λ
=
0
Λ=0
): 
𝑅
𝜇
𝜈
=
0
R
μν
	​

=0
 (note that 
𝑅
𝜇
𝜈
=
0
R
μν
	​

=0
 does not imply 
𝑅
𝜇
𝜈
𝜌
𝜎
=
0
R
μ
νρσ
	​

=0
—e.g. Schwarzschild and gravitational waves have 
𝑅
𝜇
𝜈
=
0
R
μν
	​

=0
 but nonzero Riemann curvature!).

Ricci Scalar (
𝑅
R
) (Sec. 3.9)

Definition: 
(
0
,
0
)
(0,0)
 scalar invariant obtained as the trace of the Ricci tensor:

𝑅
=
𝑔
𝜇
𝜈
𝑅
𝜇
𝜈
R=g
μν
R
μν
	​


Properties: Coordinate-invariant. Constant for maximally symmetric spaces: 
𝑅
=
𝑛
(
𝑛
−
1
)
𝜅
R=n(n−1)κ
 in 
𝑛
n
 dimensions (e.g., 
6
𝜅
6κ
 for 3D FLRW spatial slices; 
12
𝜅
12κ
 for 4D de Sitter/anti-de Sitter).

Einstein Tensor (
𝐺
G
) (Sec. 3.9)

Definition: 
(
0
,
2
)
(0,2)
 tensor defined as:

𝐺
𝜇
𝜈
=
𝑅
𝜇
𝜈
−
1
2
𝑅
𝑔
𝜇
𝜈
G
μν
	​

=R
μν
	​

−
2
1
	​

Rg
μν
	​


Symmetries & Properties:

Symmetric: 
𝐺
𝜇
𝜈
=
𝐺
𝜈
𝜇
G
μν
	​

=G
νμ
	​

 (
10
10
 independent components).

Divergence-free (Contracted Bianchi identity): 
∇
𝜇
𝐺
𝜇
𝜈
=
0
∇
μ
	​

G
μ
ν
	​

=0
. This is the crucial property that makes the Einstein field equations compatible with energy-momentum conservation.

Trace in 4D: 
𝐺
𝜇
𝜇
=
𝑅
−
1
2
(
4
𝑅
)
=
−
𝑅
G
μ
μ
	​

=R−
2
1
	​

(4R)=−R
.

Energy-Momentum Tensor (
𝑇
T
) (Sec. 3.8)

Definition: 
(
0
,
2
)
(0,2)
 tensor field encoding the coarse-grained distribution of matter/energy (energy density 
𝜌
𝑂
ρ
O
	​

, momentum density 
𝑝
𝑂
p
O
	​

, energy flux 
𝑞
𝑂
q
O
	​

, and stress 
𝛱
𝑂
Π
O
	​

).

Symmetries & Properties:

Symmetric: 
𝑇
𝜇
𝜈
=
𝑇
𝜈
𝜇
T
μν
	​

=T
νμ
	​

 (
10
10
 independent components). Physically, symmetry implies energy flux equals momentum density (
𝑞
𝑂
=
𝑝
𝑂
q
O
	​

=p
O
	​

 for 
𝑐
=
1
c=1
).

Covariant Conservation: 
∇
𝜇
𝑇
𝜇
𝜈
=
0
∇
μ
	​

T
μ
ν
	​

=0
.

Perfect Fluid Form: 
𝑇
𝜇
𝜈
=
(
𝜌
+
𝑃
)
𝑢
𝜇
𝑢
𝜈
+
𝑃
𝑔
𝜇
𝜈
T
μν
	​

=(ρ+P)u
μ
	​

u
ν
	​

+Pg
μν
	​

 (general fluids add 
2
𝑞
(
𝜇
𝑢
𝜈
)
+
Π
^
𝜇
𝜈
2q
(μ
	​

u
ν)
	​

+
Π
^
μν
	​

 with 
Π
^
𝜇
𝜈
Π
^
μν
	​

 traceless and orthogonal to 
𝑢
u
).

Kretschmann Scalar (
𝐾
K
) (Sec. 6.4.1)

Definition: 
𝐾
=
𝑅
𝜇
𝜈
𝜌
𝜎
𝑅
𝜇
𝜈
𝜌
𝜎
K=R
μνρσ
	​

R
μνρσ
.

Properties: True scalar invariant; used to distinguish genuine physical curvature singularities (where 
𝐾
→
∞
K→∞
, such as 
𝑟
=
0
r=0
 in Schwarzschild or 
𝑡
→
0
t→0
 Big Bang) from coordinate singularities (such as 
𝑟
=
𝑅
𝑆
r=R
S
	​

).

3. The Key Non-Tensor (“Pseudo-Tensor”) Objects

Strictly speaking, the notes emphasize "if an object carrying indices transforms like a tensor, it is one, if not, it is not" (Sec. 3.3.5). The most important non-tensor carrying indices is:

Connection Coefficients / Christoffel Symbols (
Γ
𝜇
𝜈
𝜌
Γ
μ
νρ
	​

) (Sec. 3.6)

Definition (Levi-Civita connection in GR):

Γ
𝜇
𝜈
𝜌
=
1
2
𝑔
𝜇
𝜆
(
∂
𝜈
𝑔
𝜆
𝜌
+
∂
𝜌
𝑔
𝜈
𝜆
−
∂
𝜆
𝑔
𝜈
𝜌
)
Γ
μ
νρ
	​

=
2
1
	​

g
μλ
(∂
ν
	​

g
λρ
	​

+∂
ρ
	​

g
νλ
	​

−∂
λ
	​

g
νρ
	​

)

Why it is NOT a tensor: Under a coordinate transformation 
𝑥
𝜇
↦
𝑥
~
𝜇
x
μ
↦
x
~
μ
, it transforms inhomogeneously (Eq. 3.152):

Γ
~
𝜇
𝜈
𝜌
=
∂
𝑥
𝜆
∂
𝑥
~
𝜈
∂
𝑥
𝜎
∂
𝑥
~
𝜌
∂
𝑥
~
𝜇
∂
𝑥
𝛿
Γ
𝛿
𝜆
𝜎
+
∂
𝑥
~
𝜇
∂
𝑥
𝜎
∂
2
𝑥
𝜎
∂
𝑥
~
𝜈
∂
𝑥
~
𝜌
Γ
~
μ
νρ
	​

=
∂
x
~
ν
∂x
λ
	​

∂
x
~
ρ
∂x
σ
	​

∂x
δ
∂
x
~
μ
	​

Γ
δ
λσ
	​

+
∂x
σ
∂
x
~
μ
	​

∂
x
~
ν
∂
x
~
ρ
∂
2
x
σ
	​


Because of the second term, 
Γ
𝜇
𝜈
𝜌
Γ
μ
νρ
	​

 can be zero in one coordinate system (e.g., Cartesian coordinates in 
𝐸
2
E
2
, or a Local Inertial Frame / Fermi normal coordinates along a geodesic) and non-zero in another (e.g., polar coordinates).

Symmetries (in GR):

A general affine connection has 
4
3
=
64
4
3
=64
 components and can include an antisymmetric contorsion tensor 
𝐾
𝜇
𝜈
𝜌
K
μ
νρ
	​

 (Eq. 3.169).

In GR, we require a torsion-free (
𝐾
𝜇
𝜈
𝜌
=
0
K
μ
νρ
	​

=0
) and metric-compatible connection. Thus 
Γ
𝜇
𝜈
𝜌
Γ
μ
νρ
	​

 is symmetric in its lower two indices: 
Γ
𝜇
𝜈
𝜌
=
Γ
𝜇
𝜌
𝜈
Γ
μ
νρ
	​

=Γ
μ
ρν
	​

, reducing the number of independent components from 
64
64
 to 
40
40
.

Key trick: While 
∂
𝜈
𝑋
𝜇
∂
ν
	​

X
μ
 and 
Γ
𝜇
𝜈
𝜌
𝑋
𝜌
Γ
μ
νρ
	​

X
ρ
 are not tensors individually, their inhomogeneous transformation terms cancel out so that the covariant derivative 
∇
𝜈
𝑋
𝜇
=
∂
𝜈
𝑋
𝜇
+
Γ
𝜇
𝜈
𝜌
𝑋
𝜌
∇
ν
	​

X
μ
=∂
ν
	​

X
μ
+Γ
μ
νρ
	​

X
ρ
 is a true tensor. (Similarly, the difference between two connections is a tensor, and in 1st-order perturbation theory on Minkowski, 
Γ
𝜇
𝜈
𝜌
Γ
μ
νρ
	​

 acts like a tensor under global Lorentz transformations.)

(Other non-covariant objects flagged in the notes: coordinate partial derivatives of vectors/tensors 
∂
𝜇
𝑉
𝜈
∂
μ
	​

V
ν
, and the 3D electric/magnetic fields 
𝐸
⃗
,
𝐵
⃗
E
,
B
 when treated separately outside the 4-tensor 
𝐹
𝜇
𝜈
F
μν
	​

, Sec. 2.6.2.)

4. Other Important Tensors in the Notes

Maxwell Tensor (
𝐹
F
) & Dual (
𝐹
∗
F
∗
) (Sec. 2.6.2): 
𝐹
𝜇
𝜈
=
∂
𝜇
𝐴
𝜈
−
∂
𝜈
𝐴
𝜇
F
μν
	​

=∂
μ
	​

A
ν
	​

−∂
ν
	​

A
μ
	​

. Type 
(
0
,
2
)
(0,2)
, antisymmetric (
𝐹
𝜇
𝜈
=
−
𝐹
𝜈
𝜇
F
μν
	​

=−F
νμ
	​

, 
6
6
 components encoding 
𝐸
⃗
E
 and 
𝐵
⃗
B
).

Levi-Civita Tensor (
𝜀
ε
) (Sec. 2.7.1, 3.7.5): Type 
(
0
,
4
)
(0,4)
, totally antisymmetric (
𝜀
0123
=
1
ε
0123
	​

=1
 in an orthonormal frame). Used to define spatial cross products (
𝜔
∧
𝑢
𝑣
ω∧
u
	​

v
) and rotations in local rest frames.

Frame Transport Tensor (
𝛺
‾
Ω
	​

) (Sec. 2.7.1): Type 
(
0
,
2
)
(0,2)
, antisymmetric (
Ω
‾
(
𝑣
,
𝑤
)
=
−
Ω
‾
(
𝑤
,
𝑣
)
Ω
	​

(v,w)=−
Ω
	​

(w,v)
). Governs how an accelerated/rotating observer's orthonormal frame evolves; splits into Fermi-Walker transport (from 
𝐴
A
) and spatial rotation (from 
𝜔
ω
).

Orthogonal Projector (
𝑃
𝑟
Pr
) & Spatial Metric (
𝛾
γ
) (Sec. 3.5.3, 6.1.1):

𝑃
𝑟
𝜇
𝜈
=
𝛿
𝜈
𝜇
+
𝑢
𝜇
𝑢
𝜈
Pr
μ
ν
	​

=δ
ν
μ
	​

+u
μ
u
ν
	​

 (type 
(
1
,
1
)
(1,1)
) projects vectors onto the local rest space orthogonal to 
𝑢
u
 (
𝑃
𝑟
𝜇
𝜈
𝑢
𝜈
=
0
Pr
μ
ν
	​

u
ν
=0
, 
𝑃
𝑟
𝜇
𝜌
𝑃
𝑟
𝜌
𝜈
=
𝑃
𝑟
𝜇
𝜈
Pr
μ
ρ
	​

Pr
ρ
ν
	​

=Pr
μ
ν
	​

).

Lowering the index gives the induced spatial metric 
𝛾
𝜇
𝜈
=
𝑔
𝜇
𝜈
+
𝑢
𝜇
𝑢
𝜈
γ
μν
	​

=g
μν
	​

+u
μ
	​

u
ν
	​

 (symmetric 
(
0
,
2
)
(0,2)
).

Metric Perturbation (
ℎ
h
) & Trace-Reversed (
ℎ
ˉ
h
ˉ
) (Ch. 5):

ℎ
𝜇
𝜈
h
μν
	​

 (and 
ℎ
ˉ
𝜇
𝜈
=
ℎ
𝜇
𝜈
−
1
2
ℎ
𝜂
𝜇
𝜈
h
ˉ
μν
	​

=h
μν
	​

−
2
1
	​

hη
μν
	​

) are symmetric 
(
0
,
2
)
(0,2)
 tensors on the background manifold 
𝑀
ˉ
M
ˉ
 (
10
10
 components), though they are gauge-dependent under infinitesimal diffeomorphisms (
ℎ
𝜇
𝜈
(
𝜖
)
=
ℎ
𝜇
𝜈
+
2
𝜖
∇
(
𝜇
𝜉
ˉ
𝜈
)
h
μν
(ϵ)
	​

=h
μν
	​

+2ϵ∇
(μ
	​

ξ
ˉ
	​

ν)
	​

).

In the SVT decomposition, the tensor mode 
𝐸
^
𝑖
𝑗
E
^
ij
	​

 is symmetric, transverse (
∂
𝑖
𝐸
^
𝑖
𝑗
=
0
∂
i
	​

E
^
i
j
	​

=0
), and traceless (
𝐸
^
𝑖
𝑖
=
0
E
^
i
i
	​

=0
), leaving 
2
2
 gauge-invariant degrees of freedom (
ℎ
+
h
+
	​

 and 
ℎ
×
h
×
	​

 polarisations).

Mass Quadrupole Moment (
𝑄
𝑖
𝑗
Q
ij
	​

) (Sec. 5.5.1): Defined by 
𝑄
𝑖
𝑗
=
𝐼
𝑖
𝑗
−
1
3
𝐼
𝑘
𝑘
𝛿
𝑖
𝑗
Q
ij
	​

=I
ij
	​

−
3
1
	​

I
k
k
	​

δ
ij
	​

, a symmetric, traceless spatial 3-tensor (
5
5
 independent components) that sources gravitational waves in the quadrupole formula.

5. Core Rules & Symmetries to Keep in Mind for Calculations

Index Symmetry Contraction Rule: Contracting a symmetric tensor (
𝑆
𝜇
𝜈
=
𝑆
𝜈
𝜇
S
μν
=S
νμ
) with an antisymmetric tensor (
𝐴
𝜇
𝜈
=
−
𝐴
𝜈
𝜇
A
μν
	​

=−A
νμ
	​

) always gives zero: 
𝑆
𝜇
𝜈
𝐴
𝜇
𝜈
=
0
S
μν
A
μν
	​

=0
.

Examples: 
𝑅
𝜌
𝜌
𝜇
𝜈
=
0
R
ρ
ρμν
	​

=0
; 
∂
𝜇
∂
𝜈
𝐹
𝜇
𝜈
=
0
∂
μ
	​

∂
ν
	​

F
μν
=0
; 
𝑔
𝜇
𝜈
Ω
𝜇
𝜈
=
0
g
μν
Ω
μν
	​

=0
.

Test for Tensoriality: An object vanishes in all charts iff it vanishes in one chart. (This immediately tells you 
Γ
𝜇
𝜈
𝜌
Γ
μ
νρ
	​

 is not a tensor, whereas 
𝑅
𝜇
𝜈
𝜌
𝜎
R
μ
νρσ
	​

 is.)

Vanishing of 
∇
𝑔
∇g
: Because 
∇
𝛼
𝑔
𝜇
𝜈
=
0
∇
α
	​

g
μν
	​

=0
, metric duality (raising/lowering indices) commutes with covariant differentiation: 
∇
𝛼
(
𝑔
𝜇
𝜈
𝑉
𝜈
)
=
𝑔
𝜇
𝜈
∇
𝛼
𝑉
𝜈
∇
α
	​

(g
μν
	​

V
ν
)=g
μν
	​

∇
α
	​

V
ν
.

Degree-of-Freedom Counting in EFE: 
𝐺
𝜇
𝜈
+
Λ
𝑔
𝜇
𝜈
=
8
𝜋
𝐺
𝑇
𝜇
𝜈
G
μν
	​

+Λg
μν
	​

=8πGT
μν
	​

 gives 
10
10
 symmetric equations for 
10
10
 metric components, minus 
4
4
 coordinate (gauge) freedoms, minus 
4
4
 contracted Bianchi identities (
∇
𝜇
𝐺
𝜇
𝜈
=
0
∇
μ
	​

G
μ
ν
	​

=0
), leaving 
2
2
 physical propagating degrees of freedom (gravitational waves).

---

### User

docs
Larena_2026_GeneralRelativity.pdf
192,114 tokens

when can I swap g^m nu * a tensor to a tensor * g^mu nu ?

---

### Model

It depends on what kind of expression you are working in (component algebra, derivatives, or matrix/tensor products). Here are the exact rules for every case:

1. Ordinary Component Multiplication: Always

In index notation, components like 
𝑔
𝜇
𝜈
g
μν
 and 
𝑇
𝛼
𝛽
T
αβ
	​

 at a given point are just real numbers. Therefore, multiplying components always commutes:

𝑔
𝜇
𝜈
𝑇
𝜈
𝜌
=
𝑇
𝜈
𝜌
𝑔
𝜇
𝜈
=
𝑇
𝜇
𝜌
g
μν
T
νρ
	​

=T
νρ
	​

g
μν
=T
μ
ρ
	​


(Just make sure the indices match—never drop or move an index slot without checking symmetry, see #3 below.)

2. Across Derivatives (
∇
𝛼
∇
α
	​

 vs. 
∂
𝛼
∂
α
	​

): The Most Important GR Rule

This is where people usually get tripped up when trying to move 
𝑔
𝜇
𝜈
g
μν
 in or out of an expression:

Covariant derivative (
∇
𝛼
∇
α
	​

): ALWAYS allowed.
Because the General Relativistic connection is metric-compatible (
∇
𝛼
𝑔
𝜇
𝜈
=
0
∇
α
	​

g
μν
	​

=0
, Eq. 3.167, which also implies 
∇
𝛼
𝑔
𝜇
𝜈
=
0
∇
α
	​

g
μν
=0
), the inverse metric acts like a constant under 
∇
𝛼
∇
α
	​

:

∇
𝛼
(
𝑔
𝜇
𝜈
𝑇
𝜈
𝜌
)
=
𝑔
𝜇
𝜈
(
∇
𝛼
𝑇
𝜈
𝜌
)
∇
α
	​

(g
μν
T
νρ
	​

)=g
μν
(∇
α
	​

T
νρ
	​

)

(As noted in footnote 16 on p. 162, you are always free to raise/lower indices and take traces inside covariant derivatives.)

Partial derivative (
∂
𝛼
∂
α
	​

): NOT allowed in general.
In curved spacetime (or curvilinear coordinates like spherical/polar coordinates), 
∂
𝛼
𝑔
𝜇
𝜈
≠
0
∂
α
	​

g
μν

=0
, so by the product rule:

∂
𝛼
(
𝑔
𝜇
𝜈
𝑇
𝜈
𝜌
)
=
(
∂
𝛼
𝑔
𝜇
𝜈
)
𝑇
𝜈
𝜌
+
𝑔
𝜇
𝜈
(
∂
𝛼
𝑇
𝜈
𝜌
)
≠
𝑔
𝜇
𝜈
∂
𝛼
𝑇
𝜈
𝜌
∂
α
	​

(g
μν
T
νρ
	​

)=(∂
α
	​

g
μν
)T
νρ
	​

+g
μν
(∂
α
	​

T
νρ
	​

)

=g
μν
∂
α
	​

T
νρ
	​


Exception: You can only pull 
𝑔
𝜇
𝜈
g
μν
 across 
∂
𝛼
∂
α
	​

 if the metric components are constant (e.g., Minkowski 
𝜂
𝜇
𝜈
η
μν
 in Cartesian coordinates) or at the single point 
𝐶
C
 of a Local Inertial Frame / Riemann normal coordinates where 
∂
𝛼
𝑔
𝜇
𝜈
(
𝐶
)
=
0
∂
α
	​

g
μν
	​

(C)=0
 (Eq. 3.58).

3. Swapping Which Index Gets Contracted (
𝑇
𝜇
𝜌
T
μ
ρ
	​

 vs. 
𝑇
𝜌
𝜇
T
ρ
	​

μ
): Only if 
𝑇
T
 is symmetric

Because 
𝑔
𝜇
𝜈
g
μν
 itself is symmetric (
𝑔
𝜇
𝜈
=
𝑔
𝜈
𝜇
g
μν
=g
νμ
), you can always swap the indices on 
𝑔
g
:

𝑔
𝜇
𝜈
𝑇
𝜈
𝜌
=
𝑔
𝜈
𝜇
𝑇
𝜈
𝜌
=
𝑇
𝜇
𝜌
g
μν
T
νρ
	​

=g
νμ
T
νρ
	​

=T
μ
ρ
	​


However, you cannot swap which index of 
𝑇
T
 is contracted unless 
𝑇
T
 is symmetric (
𝑇
𝜈
𝜌
=
𝑇
𝜌
𝜈
T
νρ
	​

=T
ρν
	​

):

In general: 
𝑔
𝜇
𝜈
𝑇
𝜈
𝜌
=
𝑇
𝜇
𝜌
≠
𝑇
𝜌
𝜇
=
𝑔
𝜇
𝜈
𝑇
𝜌
𝜈
g
μν
T
νρ
	​

=T
μ
ρ
	​


=T
ρ
	​

μ
=g
μν
T
ρν
	​

.

For symmetric tensors (like 
𝑅
𝜇
𝜈
R
μν
	​

, 
𝐺
𝜇
𝜈
G
μν
	​

, 
𝑇
𝜇
𝜈
T
μν
	​

): 
𝑇
𝜇
𝜌
=
𝑇
𝜌
𝜇
T
μ
ρ
	​

=T
ρ
	​

μ
, so we often just write 
𝑇
𝜌
𝜇
T
ρ
μ
	​

.

For antisymmetric tensors (like 
𝐹
𝜇
𝜈
F
μν
	​

): swapping the index gives a minus sign: 
𝐹
𝜇
𝜌
=
−
𝐹
𝜌
𝜇
F
μ
ρ
	​

=−F
ρ
	​

μ
.

4. Matrix Multiplication & Tensor Products (
⊗
⊗
): Usually NO

Matrix multiplication: If you treat 
(
𝑔
−
1
)
(g
−1
)
 and 
𝑇
T
 as 
4
×
4
4×4
 matrices (e.g., 
𝑀
𝜇
𝜌
=
𝑔
𝜇
𝜈
𝑇
𝜈
𝜌
M
μ
ρ
	​

=g
μν
T
νρ
	​

 vs. 
𝑁
𝜌
𝜇
=
𝑇
𝜌
𝜈
𝑔
𝜈
𝜇
N
ρ
	​

μ
=T
ρν
	​

g
νμ
), matrix multiplication does not commute unless the matrices happen to commute (
𝑔
−
1
𝑇
=
𝑇
𝑔
−
1
g
−1
T=Tg
−1
), which is false in general.

Note that 
(
𝑔
−
1
𝑇
)
𝑇
=
𝑇
𝑇
(
𝑔
−
1
)
𝑇
=
𝑇
𝑇
𝑔
−
1
(g
−1
T)
T
=T
T
(g
−1
)
T
=T
T
g
−1
, which equals 
𝑇
𝑔
−
1
Tg
−1
 only if 
𝑇
T
 is symmetric.

Abstract tensor product (
⊗
⊗
): As warned in Appendix A.3.3 (p. 302), the tensor product is not commutative:

𝑔
−
1
⊗
𝑇
≠
𝑇
⊗
𝑔
−
1
g
−1
⊗T

=T⊗g
−1

swapping them changes the order of the argument slots.

---

### User

einstein field equation in empty space, T is zero, gamma is neglected, so I end up with R_mun - 4/2 R_munu = 0 => R_munu = 0 ?

---

### Model

The final result 
𝑅
𝜇
𝜈
=
0
R
μν
	​

=0
 is completely right (assuming you meant the cosmological constant 
Λ
Λ
 is neglected, not 
Γ
Γ
), but be careful with the middle step—
𝑅
𝜇
𝜈
−
4
2
𝑅
𝜇
𝜈
R
μν
	​

−
2
4
	​

R
μν
	​

 is not quite right because 
𝑅
𝑔
𝜇
𝜈
≠
4
𝑅
𝜇
𝜈
Rg
μν
	​


=4R
μν
	​

.

The 
4
2
2
4
	​

 factor appears when you take the trace of the equation first, acting on the Ricci scalar 
𝑅
R
, not on 
𝑅
𝜇
𝜈
R
μν
	​

. Here is the exact derivation (see Section 3.9, Eqs. 3.358–3.361 of the notes):

Step-by-step derivation (with 
𝑇
𝜇
𝜈
=
0
T
μν
	​

=0
 and 
Λ
=
0
Λ=0
)

Start from the vacuum Einstein Field Equations:

𝑅
𝜇
𝜈
−
1
2
𝑅
𝑔
𝜇
𝜈
=
0
R
μν
	​

−
2
1
	​

Rg
μν
	​

=0

Take the trace by contracting both sides with the inverse metric 
𝑔
𝜇
𝜈
g
μν
:

𝑔
𝜇
𝜈
𝑅
𝜇
𝜈
−
1
2
𝑅
(
𝑔
𝜇
𝜈
𝑔
𝜇
𝜈
)
=
0
g
μν
R
μν
	​

−
2
1
	​

R(g
μν
g
μν
	​

)=0

By definition, 
𝑔
𝜇
𝜈
𝑅
𝜇
𝜈
=
𝑅
g
μν
R
μν
	​

=R
.

In 4D spacetime, 
𝑔
𝜇
𝜈
𝑔
𝜇
𝜈
=
𝛿
𝜇
𝜇
=
4
g
μν
g
μν
	​

=δ
μ
μ
	​

=4
.

So this gives (here is where your 
4
2
2
4
	​

 comes from!):

𝑅
−
4
2
𝑅
=
0
⟹
−
𝑅
=
0
⟹
𝑅
=
0
R−
2
4
	​

R=0⟹−R=0⟹R=0

Plug 
𝑅
=
0
R=0
 back into the original equation:

𝑅
𝜇
𝜈
−
1
2
(
0
)
𝑔
𝜇
𝜈
=
0
⟹
𝑅
𝜇
𝜈
=
0
R
μν
	​

−
2
1
	​

(0)g
μν
	​

=0⟹R
μν
	​

=0

Two quick things to keep in mind

If 
Λ
Λ
 is NOT neglected (
𝑇
𝜇
𝜈
=
0
,
Λ
≠
0
T
μν
	​

=0,Λ

=0
):
The trace of 
𝑅
𝜇
𝜈
−
1
2
𝑅
𝑔
𝜇
𝜈
+
Λ
𝑔
𝜇
𝜈
=
0
R
μν
	​

−
2
1
	​

Rg
μν
	​

+Λg
μν
	​

=0
 gives 
−
𝑅
+
4
Λ
=
0
⟹
𝑅
=
4
Λ
−R+4Λ=0⟹R=4Λ
. Plugging that back in gives 
𝑅
𝜇
𝜈
=
Λ
𝑔
𝜇
𝜈
R
μν
	​

=Λg
μν
	​

 (Eq. 3.361).

Note on dimensions: In 
𝑛
n
 dimensions (if 
𝑛
≠
2
n

=2
), 
𝑔
𝜇
𝜈
𝑔
𝜇
𝜈
=
𝑛
g
μν
g
μν
	​

=n
, so the trace gives 
𝑅
(
1
−
𝑛
2
)
=
0
⟹
𝑅
=
0
⟹
𝑅
𝜇
𝜈
=
0
R(1−
2
n
	​

)=0⟹R=0⟹R
μν
	​

=0
 as well. (Only in 
𝑛
=
2
n=2
 does 
𝐺
𝜇
𝜈
G
μν
	​

 vanish identically!)

Physical meaning: 
𝑅
𝜇
𝜈
=
0
R
μν
	​

=0
 is the vacuum field equation (used in Ch. 4 for Schwarzschild and Ch. 5 for gravitational waves), and it does not mean spacetime is flat—the full Riemann tensor 
𝑅
𝛼
𝛽
𝛾
𝛿
R
α
βγδ
	​

 is still nonzero!

---

### User

cant I instead of the trace rewrite R in the second terms in terms of R_mu nu with g ?

---

### Model

You can rewrite 
𝑅
=
𝑔
𝛼
𝛽
𝑅
𝛼
𝛽
R=g
αβ
R
αβ
	​

 in the second term, but you cannot simplify 
𝑔
𝜇
𝜈
(
𝑔
𝛼
𝛽
𝑅
𝛼
𝛽
)
g
μν
	​

(g
αβ
R
αβ
	​

)
 to 
4
𝑅
𝜇
𝜈
4R
μν
	​

!

Here is why, and what actually happens if you do it that way.

1. Why 
𝑔
𝜇
𝜈
(
𝑔
𝛼
𝛽
𝑅
𝛼
𝛽
)
≠
4
𝑅
𝜇
𝜈
g
μν
	​

(g
αβ
R
αβ
	​

)

=4R
μν
	​


When you write 
𝑅
=
𝑔
𝛼
𝛽
𝑅
𝛼
𝛽
R=g
αβ
R
αβ
	​

, you must use fresh dummy indices (
𝛼
,
𝛽
α,β
) that are different from the free indices (
𝜇
,
𝜈
μ,ν
):

𝑅
𝜇
𝜈
−
1
2
(
𝑔
𝛼
𝛽
𝑅
𝛼
𝛽
)
𝑔
𝜇
𝜈
=
0
R
μν
	​

−
2
1
	​

(g
αβ
R
αβ
	​

)g
μν
	​

=0

Notice that:

𝛼
α
 and 
𝛽
β
 are summed inside 
𝑔
𝛼
𝛽
𝑅
𝛼
𝛽
g
αβ
R
αβ
	​

 (producing a single scalar number 
𝑅
R
).

𝜇
μ
 and 
𝜈
ν
 are free indices sitting on 
𝑔
𝜇
𝜈
g
μν
	​

.

Because 
𝛼
,
𝛽
α,β
 are contracted with 
𝑅
𝛼
𝛽
R
αβ
	​

 and not with 
𝑔
𝜇
𝜈
g
μν
	​

, you cannot combine 
𝑔
𝛼
𝛽
g
αβ
 with 
𝑔
𝜇
𝜈
g
μν
	​

 to get 
4
4
. In fact, 
𝑅
𝑔
𝜇
𝜈
Rg
μν
	​

 and 
4
𝑅
𝜇
𝜈
4R
μν
	​

 are completely different tensors!

(Quick sanity check: suppose in Minkowski coordinates 
𝑔
𝜇
𝜈
=
diag
(
−
1
,
1
,
1
,
1
)
g
μν
	​

=diag(−1,1,1,1)
 and 
𝑅
𝜇
𝜈
=
diag
(
0
,
1
,
0
,
0
)
R
μν
	​

=diag(0,1,0,0)
. Then 
𝑅
=
𝑔
𝛼
𝛽
𝑅
𝛼
𝛽
=
1
R=g
αβ
R
αβ
	​

=1
, so 
𝑅
𝑔
𝜇
𝜈
=
diag
(
−
1
,
1
,
1
,
1
)
Rg
μν
	​

=diag(−1,1,1,1)
, whereas 
4
𝑅
𝜇
𝜈
=
diag
(
0
,
4
,
0
,
0
)
4R
μν
	​

=diag(0,4,0,0)
.)

2. What happens if you DO rewrite 
𝑅
R
 instead of taking the trace?

If you write:

𝑅
𝜇
𝜈
=
1
2
𝑅
𝑔
𝜇
𝜈
where 
𝑅
=
𝑔
𝛼
𝛽
𝑅
𝛼
𝛽
R
μν
	​

=
2
1
	​

Rg
μν
	​

where R=g
αβ
R
αβ
	​


this tells you that 
𝑅
𝜇
𝜈
R
μν
	​

 must be proportional to 
𝑔
𝜇
𝜈
g
μν
	​

 (with proportionality constant 
𝑐
=
1
2
𝑅
c=
2
1
	​

R
).

Now, if you substitute 
𝑅
𝛼
𝛽
=
1
2
𝑅
𝑔
𝛼
𝛽
R
αβ
	​

=
2
1
	​

Rg
αβ
	​

 back into the definition of 
𝑅
R
, you get:

𝑅
=
𝑔
𝛼
𝛽
𝑅
𝛼
𝛽
=
𝑔
𝛼
𝛽
(
1
2
𝑅
𝑔
𝛼
𝛽
)
=
1
2
𝑅
(
𝑔
𝛼
𝛽
𝑔
𝛼
𝛽
)
⏟
=
4
=
2
𝑅
R=g
αβ
R
αβ
	​

=g
αβ
(
2
1
	​

Rg
αβ
	​

)=
2
1
	​

R
=4
(g
αβ
g
αβ
	​

)
	​

	​

=2R

Therefore 
𝑅
=
2
𝑅
⟹
𝑅
=
0
R=2R⟹R=0
, and plugging 
𝑅
=
0
R=0
 back into 
𝑅
𝜇
𝜈
=
1
2
𝑅
𝑔
𝜇
𝜈
R
μν
	​

=
2
1
	​

Rg
μν
	​

 gives:

𝑅
𝜇
𝜈
=
0
R
μν
	​

=0

So you can do it by substituting 
𝑅
𝛼
𝛽
=
1
2
𝑅
𝑔
𝛼
𝛽
R
αβ
	​

=
2
1
	​

Rg
αβ
	​

 into 
𝑅
=
𝑔
𝛼
𝛽
𝑅
𝛼
𝛽
R=g
αβ
R
αβ
	​

—it's just the exact same trace operation done in reverse order!

---

### User

does the fact that the whole tensor = 0 always means that R_mu nu for exemple is zero ?

---

### Model

It depends on whether you mean the components of that same tensor or the smaller pieces inside a sum (like 
𝑅
𝜇
𝜈
R
μν
	​

 inside 
𝐺
𝜇
𝜈
G
μν
	​

):

1. Whole tensor 
=
0
⟺
=0⟺
 All its own components 
=
0
=0
 (Always True)

If a tensor itself is zero, all of its components are zero in every coordinate system (and conversely, if all components are zero in one chart, they are zero in every chart—Section 3.3.5, p. 107):

𝐺
=
0
⟺
𝐺
𝜇
𝜈
=
0
G=0⟺G
μν
	​

=0
 for all 
𝜇
,
𝜈
μ,ν
 in all charts.

Ric
=
0
⟺
𝑅
𝜇
𝜈
=
0
Ric=0⟺R
μν
	​

=0
 for all 
𝜇
,
𝜈
μ,ν
 in all charts.

𝑅
=
0
⟺
𝑅
𝛼
𝛽
𝛾
𝛿
=
0
R=0⟺R
α
βγδ
	​

=0
 for all 
𝛼
,
𝛽
,
𝛾
,
𝛿
α,β,γ,δ
 in all charts.

2. Sum of tensors 
=
0
⇏
=0

⇒
 Each term 
=
0
=0
 (In General, False!)

If a combination of tensors is zero, the individual tensors inside it do not automatically have to be zero—they only have to cancel each other out.

Case 1: Vacuum EFE with 
Λ
=
0
Λ=0
 in 4D
Here 
𝐺
𝜇
𝜈
=
𝑅
𝜇
𝜈
−
1
2
𝑅
𝑔
𝜇
𝜈
=
0
G
μν
	​

=R
μν
	​

−
2
1
	​

Rg
μν
	​

=0
.
In 4D, taking the trace happens to force 
𝑅
=
0
R=0
, which then forces 
𝑅
𝜇
𝜈
=
0
R
μν
	​

=0
.

Case 2: Vacuum EFE with 
Λ
≠
0
Λ

=0
 in 4D
Here 
𝐺
𝜇
𝜈
+
Λ
𝑔
𝜇
𝜈
=
0
G
μν
	​

+Λg
μν
	​

=0
.
Even though the LHS tensor is zero, 
𝐺
𝜇
𝜈
≠
0
G
μν
	​


=0
 and 
𝑅
𝜇
𝜈
≠
0
R
μν
	​


=0
! Instead, they cancel the 
Λ
𝑔
𝜇
𝜈
Λg
μν
	​

 term: 
𝑅
𝜇
𝜈
=
Λ
𝑔
𝜇
𝜈
R
μν
	​

=Λg
μν
	​

 (Eq. 3.361).

Case 3: 2D curved surfaces (like a sphere 
𝑆
2
S
2
)
In 
𝑛
=
2
n=2
 dimensions, 
𝐺
𝜇
𝜈
=
𝑅
𝜇
𝜈
−
1
2
𝑅
𝑔
𝜇
𝜈
=
0
G
μν
	​

=R
μν
	​

−
2
1
	​

Rg
μν
	​

=0
 identically for every metric, even though 
𝑅
𝜇
𝜈
≠
0
R
μν
	​


=0
 and 
𝑅
≠
0
R

=0
! Taking the trace in 2D gives 
𝑅
−
2
2
𝑅
=
0
R−
2
2
	​

R=0
 (which is 
0
=
0
0=0
 and gives no constraint on 
𝑅
R
).

3. Contraction 
=
0
⇏
=0

⇒
 Full tensor 
=
0
=0

Even when 
𝑅
𝜇
𝜈
=
0
R
μν
	​

=0
 (the Ricci tensor vanishes), the Riemann curvature tensor 
𝑅
𝛼
𝛽
𝛾
𝛿
R
α
βγδ
	​

 does not have to be zero, because 
𝑅
𝜇
𝜈
=
𝑅
𝜌
𝜇
𝜌
𝜈
R
μν
	​

=R
ρ
μρν
	​

 is only a trace (contraction) of Riemann.

For example, outside a spherical star/black hole (Schwarzschild) or in a gravitational wave, 
𝑅
𝜇
𝜈
=
0
R
μν
	​

=0
 everywhere, yet 
𝑅
𝛼
𝛽
𝛾
𝛿
≠
0
R
α
βγδ
	​


=0
 (tidal forces and curvature are still present!).

---

### User

R_mu nu are not just the components of R right ?

---

### Model

Exactly right! It is a very common point of confusion because physicists reuse the same letter 
𝑅
R
 for three different objects, distinguished only by how many indices they have:

Riemann curvature tensor (
𝑅
R
) — 4 indices: 
𝑅
𝛼
𝜌
𝛽
𝛾
R
α
ρβγ
	​

 (or 
𝑅
𝛼
𝜌
𝛽
𝛾
R
αρβγ
	​

)

A 
(
1
,
3
)
(1,3)
 (or 
(
0
,
4
)
(0,4)
) tensor with 
20
20
 independent components in 4D.

Contains the complete information about spacetime curvature (tidal forces, gravitational waves, etc.).

Ricci tensor — 2 indices: 
𝑅
𝜇
𝜈
R
μν
	​


A different tensor of type 
(
0
,
2
)
(0,2)
 with 
10
10
 independent components in 4D.

It is not "the components of 
𝑅
R
"; rather, it is a contraction (partial trace) of the Riemann tensor (Eq. 3.332):

𝑅
𝜇
𝜈
=
𝑅
𝜌
𝜇
𝜌
𝜈
=
𝑅
0
𝜇
0
𝜈
+
𝑅
1
𝜇
1
𝜈
+
𝑅
2
𝜇
2
𝜈
+
𝑅
3
𝜇
3
𝜈
R
μν
	​

=R
ρ
μρν
	​

=R
0
μ0ν
	​

+R
1
μ1ν
	​

+R
2
μ2ν
	​

+R
3
μ3ν
	​


Because taking a trace sums components together and throws away information, 
𝑅
𝜇
𝜈
R
μν
	​

 only captures part of the curvature (specifically, the part directly coupled to matter 
𝑇
𝜇
𝜈
T
μν
	​

 in the Einstein field equations).

Ricci scalar (
𝑅
R
) — 0 indices: 
𝑅
R

A single number (scalar field) at each point, obtained by taking the trace of the Ricci tensor (Eq. 3.336):

𝑅
=
𝑔
𝜇
𝜈
𝑅
𝜇
𝜈
R=g
μν
R
μν
	​


Good analogy

Think of an ordinary 
4
×
4
4×4
 matrix 
𝑀
𝑖
𝑗
M
ij
	​

 and its trace 
Tr
(
𝑀
)
=
∑
𝑖
𝑀
𝑖
𝑖
Tr(M)=∑
i
	​

M
ii
	​

:

Tr
(
𝑀
)
Tr(M)
 is not "the components of 
𝑀
M
"; it is a sum of some of its components.

Knowing 
Tr
(
𝑀
)
=
0
Tr(M)=0
 does not mean 
𝑀
=
0
M=0
.

In the exact same way, 
𝑅
𝜇
𝜈
R
μν
	​

 is a contraction of 
𝑅
𝛼
𝜌
𝛽
𝛾
R
α
ρβγ
	​

, so knowing 
𝑅
𝜇
𝜈
=
0
R
μν
	​

=0
 (vacuum) does not mean 
𝑅
𝛼
𝜌
𝛽
𝛾
=
0
R
α
ρβγ
	​

=0
!

---

### User

wdym g^mu nu takes the trace ?

---

### Model

In linear algebra, the trace of a matrix 
𝑀
M
 is the sum of its diagonal entries, 
𝑀
𝜇
𝜇
=
𝑀
0
0
+
𝑀
1
1
+
𝑀
2
2
+
𝑀
3
3
M
μ
μ
	​

=M
0
0
	​

+M
1
1
	​

+M
2
2
	​

+M
3
3
	​

. To do that sum in tensor calculus, you need one upper index and one lower index.

Here is why 
𝑔
𝜇
𝜈
g
μν
 is needed to take the trace of a 
(
0
,
2
)
(0,2)
 tensor like 
𝑅
𝜇
𝜈
R
μν
	​

 (or 
𝑇
𝜇
𝜈
T
μν
	​

, or 
𝑔
𝜇
𝜈
g
μν
	​

):

1. Why you can't just write 
𝑅
𝜇
𝜇
R
μμ
	​


𝑅
𝜇
𝜈
R
μν
	​

 has two lower indices. Simply adding 
𝑅
00
+
𝑅
11
+
𝑅
22
+
𝑅
33
R
00
	​

+R
11
	​

+R
22
	​

+R
33
	​

 does not give a scalar invariant—it changes when you change coordinates (for example, in spherical coordinates 
𝑔
𝜃
𝜃
=
𝑟
2
g
θθ
	​

=r
2
, or in Minkowski 
𝑔
00
=
−
1
g
00
	​

=−1
).

2. What multiplying by 
𝑔
𝜇
𝜈
g
μν
 actually does (2 steps in 1)

Contracting with 
𝑔
𝜇
𝜈
g
μν
 automatically performs two operations:

Raise one index to turn the 
(
0
,
2
)
(0,2)
 tensor into a 
(
1
,
1
)
(1,1)
 tensor (a true linear operator / matrix):

𝑅
𝜈
𝜇
=
𝑔
𝜈
𝛼
𝑅
𝛼
𝜇
R
ν
μ
	​

=g
να
R
αμ
	​


Sum the diagonal entries (set 
𝜈
=
𝜇
ν=μ
 and sum from 
0
0
 to 
3
3
):

𝑅
=
𝑅
𝜇
𝜇
=
𝑔
𝜇
𝛼
𝑅
𝛼
𝜇
(or simply 
𝑔
𝜇
𝜈
𝑅
𝜇
𝜈
)
R=R
μ
μ
	​

=g
μα
R
αμ
	​

(or simply g
μν
R
μν
	​

)

Because 
𝑅
𝜇
𝜇
R
μ
μ
	​

 has no free indices left, it is a true scalar (coordinate-independent).

Concrete Examples

In a Local Inertial Frame / Minkowski, where 
𝑔
𝜇
𝜈
=
diag
(
−
1
,
1
,
1
,
1
)
g
μν
=diag(−1,1,1,1)
:

𝑔
𝜇
𝜈
𝑅
𝜇
𝜈
=
𝑔
00
𝑅
00
+
𝑔
11
𝑅
11
+
𝑔
22
𝑅
22
+
𝑔
33
𝑅
33
=
−
𝑅
00
+
𝑅
11
+
𝑅
22
+
𝑅
33
g
μν
R
μν
	​

=g
00
R
00
	​

+g
11
R
11
	​

+g
22
R
22
	​

+g
33
R
33
	​

=−R
00
	​

+R
11
	​

+R
22
	​

+R
33
	​


(Notice how 
𝑔
𝜇
𝜈
g
μν
 puts the right minus sign on the time component and accounts for the metric weights!)

In 3D Cartesian space, where 
𝑔
𝑖
𝑗
=
𝛿
𝑖
𝑗
=
diag
(
1
,
1
,
1
)
g
ij
=δ
ij
=diag(1,1,1)
:

𝛿
𝑖
𝑗
𝐴
𝑖
𝑗
=
𝐴
11
+
𝐴
22
+
𝐴
33
δ
ij
A
ij
	​

=A
11
	​

+A
22
	​

+A
33
	​


It reduces to the exact ordinary matrix trace you already know.

Trace of the metric itself:

𝑔
𝜇
𝜈
𝑔
𝜇
𝜈
=
𝑔
𝜇
𝜇
=
𝛿
𝜇
𝜇
=
1
+
1
+
1
+
1
=
4
g
μν
g
μν
	​

=g
μ
μ
	​

=δ
μ
μ
	​

=1+1+1+1=4

(Literally the trace of the 
4
×
4
4×4
 identity matrix!)

In the notes, this is exactly why Eq. (3.336) defines 
𝑅
=
𝑔
𝜇
𝜈
𝑅
𝜇
𝜈
R=g
μν
R
μν
	​

 as "the trace of the Ricci tensor", and Eq. (3.360) writes 
𝑇
=
𝑇
𝜇
𝜇
=
𝑔
𝜇
𝜈
𝑇
𝜇
𝜈
T=T
μ
μ
	​

=g
μν
T
μν
	​

 as "the trace of the energy-momentum tensor".

---

### User

I wanted to develop GAMMAsigma_00GAMMABETA_BETAsigma knowing which symbols are non zero

how do I do this properly, do I take a possible value of the first GAMMA, then takes its product with every compatible second GAMMA symbol), and do this for every possible first GAMMA ?

---

### Model

Yes, your method is 100% right!

Because both 
𝜎
σ
 and 
𝛽
β
 are dummy (summed) indices, the expression is a double sum:

Γ
𝜎
00
Γ
𝛽
𝛽
𝜎
=
∑
𝜎
=
0
3
∑
𝛽
=
0
3
Γ
𝜎
00
Γ
𝛽
𝛽
𝜎
=
∑
𝜎
=
0
3
Γ
𝜎
00
(
∑
𝛽
=
0
3
Γ
𝛽
𝛽
𝜎
)
Γ
σ
00
	​

Γ
β
βσ
	​

=
σ=0
∑
3
	​

β=0
∑
3
	​

Γ
σ
00
	​

Γ
β
βσ
	​

=
σ=0
∑
3
	​

Γ
σ
00
	​

	​

β=0
∑
3
	​

Γ
β
βσ
	​

	​


The Cleanest Step-by-Step Procedure

Fix 
𝜎
σ
 first (look at the non-zero 
Γ
𝜎
00
Γ
σ
00
	​

):
Go through 
𝜎
=
0
,
1
,
2
,
3
σ=0,1,2,3
 and keep only the values of 
𝜎
σ
 for which 
Γ
𝜎
00
≠
0
Γ
σ
00
	​


=0
. (Whenever 
Γ
𝜎
00
=
0
Γ
σ
00
	​

=0
, the entire term for that 
𝜎
σ
 vanishes, so you skip it.)

For each surviving 
𝜎
σ
, sum over 
𝛽
∈
{
0
,
1
,
2
,
3
}
β∈{0,1,2,3}
 in the second factor:
Factor out 
Γ
𝜎
00
Γ
σ
00
	​

 and add all non-zero 
Γ
𝛽
𝛽
𝜎
Γ
β
βσ
	​

:

Γ
𝜎
00
(
Γ
0
0
𝜎
+
Γ
1
1
𝜎
+
Γ
2
2
𝜎
+
Γ
3
3
𝜎
)
Γ
σ
00
	​

(Γ
0
0σ
	​

+Γ
1
1σ
	​

+Γ
2
2σ
	​

+Γ
3
3σ
	​

)

(Tip: Remember 
Γ
𝛽
𝛽
𝜎
=
Γ
𝛽
𝜎
𝛽
Γ
β
βσ
	​

=Γ
β
σβ
	​

 by symmetry of the lower indices, in case your list of non-zero symbols only wrote one ordering!)

Add the results from each surviving 
𝜎
σ
.

Concrete Example from the Notes (Schwarzschild Metric, Eqs. 4.48–4.52)

Let's apply your exact method to 
Γ
𝜎
00
Γ
𝛽
𝛽
𝜎
Γ
σ
00
	​

Γ
β
βσ
	​

 for the Schwarzschild metric (p. 177):

Which 
Γ
𝜎
00
Γ
σ
00
	​

 are non-zero?
Looking at Eqs. (4.48)–(4.52), the only non-zero one is for 
𝜎
=
1
σ=1
:

Γ
1
00
=
𝑅
𝑆
(
𝑟
−
𝑅
𝑆
)
2
𝑟
3
Γ
1
00
	​

=
2r
3
R
S
	​

(r−R
S
	​

)
	​


(
Γ
0
00
=
Γ
2
00
=
Γ
3
00
=
0
Γ
0
00
	​

=Γ
2
00
	​

=Γ
3
00
	​

=0
.) So only 
𝜎
=
1
σ=1
 survives!

For 
𝜎
=
1
σ=1
, find all non-zero 
Γ
𝛽
𝛽
1
Γ
β
β1
	​

 (
𝛽
=
0
,
1
,
2
,
3
β=0,1,2,3
):

𝛽
=
0
β=0
: 
Γ
0
01
=
𝑅
𝑆
2
𝑟
(
𝑟
−
𝑅
𝑆
)
Γ
0
01
	​

=
2r(r−R
S
	​

)
R
S
	​

	​


𝛽
=
1
β=1
: 
Γ
1
11
=
−
𝑅
𝑆
2
𝑟
(
𝑟
−
𝑅
𝑆
)
Γ
1
11
	​

=−
2r(r−R
S
	​

)
R
S
	​

	​


𝛽
=
2
β=2
: 
Γ
2
21
=
1
𝑟
Γ
2
21
	​

=
r
1
	​


𝛽
=
3
β=3
: 
Γ
3
31
=
Γ
3
13
=
1
𝑟
Γ
3
31
	​

=Γ
3
13
	​

=
r
1
	​


Multiply and sum:

Γ
𝜎
00
Γ
𝛽
𝛽
𝜎
=
Γ
1
00
(
Γ
0
01
+
Γ
1
11
+
Γ
2
21
+
Γ
3
31
)
Γ
σ
00
	​

Γ
β
βσ
	​

=Γ
1
00
	​

(Γ
0
01
	​

+Γ
1
11
	​

+Γ
2
21
	​

+Γ
3
31
	​

)


=
𝑅
𝑆
(
𝑟
−
𝑅
𝑆
)
2
𝑟
3
(
𝑅
𝑆
2
𝑟
(
𝑟
−
𝑅
𝑆
)
−
𝑅
𝑆
2
𝑟
(
𝑟
−
𝑅
𝑆
)
+
1
𝑟
+
1
𝑟
)
=
𝑅
𝑆
(
𝑟
−
𝑅
𝑆
)
2
𝑟
3
⋅
2
𝑟
=
𝑅
𝑆
(
𝑟
−
𝑅
𝑆
)
𝑟
4
=
2r
3
R
S
	​

(r−R
S
	​

)
	​

(
2r(r−R
S
	​

)
R
S
	​

	​

−
2r(r−R
S
	​

)
R
S
	​

	​

+
r
1
	​

+
r
1
	​

)=
2r
3
R
S
	​

(r−R
S
	​

)
	​

⋅
r
2
	​

=
r
4
R
S
	​

(r−R
S
	​

)
	​


One Extra Tip for Other Products (like 
Γ
𝛽
0
𝜎
Γ
𝜎
𝛽
0
Γ
β
0σ
	​

Γ
σ
β0
	​

)

In 
Γ
𝜎
00
Γ
𝛽
𝛽
𝜎
Γ
σ
00
	​

Γ
β
βσ
	​

, 
𝛽
β
 only appears in the second factor, so you can factor out 
Γ
𝜎
00
Γ
σ
00
	​

 and sum 
𝛽
β
 inside parentheses.

If you encounter the other quadratic term in 
𝑅
00
R
00
	​

, namely 
Γ
𝛽
0
𝜎
Γ
𝜎
𝛽
0
Γ
β
0σ
	​

Γ
σ
β0
	​

, both 
𝛽
β
 and 
𝜎
σ
 appear in both factors. There, your original phrasing works word-for-word:

Take each non-zero 
Γ
𝛽
0
𝜎
Γ
β
0σ
	​

 (which fixes a pair 
(
𝛽
,
𝜎
)
(β,σ)
),

Multiply it by 
Γ
𝜎
𝛽
0
Γ
σ
β0
	​

 for that exact 
(
𝜎
,
𝛽
)
(σ,β)
 pair,

Sum over all surviving pairs.

(In Schwarzschild, only 
(
𝛽
,
𝜎
)
=
(
0
,
1
)
(β,σ)=(0,1)
 and 
(
1
,
0
)
(1,0)
 survive, giving 
2
Γ
0
01
Γ
1
00
2Γ
0
01
	​

Γ
1
00
	​

.)

---

### User

where is 4.35 coming from ?

---

### Model

Equation (4.35) on p. 174:

𝛻
𝑢
𝑢
=
0
⟺
𝑢
𝛼
∂
𝛼
𝑢
𝜇
+
Γ
𝜇
𝛼
𝛽
𝑢
𝛼
𝑢
𝛽
=
0
∇
u
	​

u=0⟺u
α
∂
α
	​

u
μ
+Γ
μ
αβ
	​

u
α
u
β
=0

is simply the geodesic equation for a free-falling massive test particle, written directly from the definition of the covariant derivative.

Here is where each piece comes from in Chapter 3:

Physics — Why 
𝛻
𝑢
𝑢
=
0
∇
u
	​

u=0
?
In Section 3.6.3 (p. 136), you saw that free-falling massive particles follow timelike geodesics, meaning their 4-velocity 
𝑢
u
 is parallel-transported along itself:

𝛻
𝑢
𝑢
=
0
(Eq. 3.158 / Eq. 3.177)
∇
u
	​

u=0(Eq. 3.158 / Eq. 3.177)

Math — Expanding 
𝛻
𝑢
𝑢
∇
u
	​

u
 in components:
In Section 3.6.2, Eq. (3.132) (p. 128) gives the components of the covariant derivative of any vector field 
𝑌
Y
 along 
𝑋
X
:

(
∇
𝑋
𝑌
)
𝜇
=
𝑋
𝛼
(
∂
𝛼
𝑌
𝜇
+
Γ
𝜇
𝛼
𝛽
𝑌
𝛽
)
(∇
X
	​

Y)
μ
=X
α
(∂
α
	​

Y
μ
+Γ
μ
αβ
	​

Y
β
)

Setting both 
𝑋
=
𝑢
X=u
 and 
𝑌
=
𝑢
Y=u
 immediately gives:

(
∇
𝑢
𝑢
)
𝜇
=
𝑢
𝛼
(
∂
𝛼
𝑢
𝜇
+
Γ
𝜇
𝛼
𝛽
𝑢
𝛽
)
=
𝑢
𝛼
∂
𝛼
𝑢
𝜇
+
Γ
𝜇
𝛼
𝛽
𝑢
𝛼
𝑢
𝛽
=
0
(∇
u
	​

u)
μ
=u
α
(∂
α
	​

u
μ
+Γ
μ
αβ
	​

u
β
)=u
α
∂
α
	​

u
μ
+Γ
μ
αβ
	​

u
α
u
β
=0

Link to the more familiar 
d
𝑢
𝜇
d
𝜏
dτ
du
μ
	​

 form:
Since 
𝑢
𝛼
=
d
𝑥
𝛼
d
𝜏
u
α
=
dτ
dx
α
	​

 along the particle's worldline, the chain rule gives:

𝑢
𝛼
∂
𝛼
𝑢
𝜇
=
d
𝑥
𝛼
d
𝜏
∂
𝑢
𝜇
∂
𝑥
𝛼
=
d
𝑢
𝜇
d
𝜏
=
d
2
𝑥
𝜇
d
𝜏
2
u
α
∂
α
	​

u
μ
=
dτ
dx
α
	​

∂x
α
∂u
μ
	​

=
dτ
du
μ
	​

=
dτ
2
d
2
x
μ
	​


which is why Eq. (4.35) is completely equivalent to Eq. (3.177) (
d
2
𝑥
𝜇
d
𝜏
2
+
Γ
𝜇
𝛼
𝛽
𝑢
𝛼
𝑢
𝛽
=
0
dτ
2
d
2
x
μ
	​

+Γ
μ
αβ
	​

u
α
u
β
=0
).

(Note why the author wrote it with 
𝑢
𝛼
∂
𝛼
𝑢
𝜇
u
α
∂
α
	​

u
μ
 here: in the very next step, Eq. 4.36, he expands 
𝑢
𝜇
=
𝑢
ˉ
𝜇
+
𝛿
𝑢
𝜇
u
μ
=
u
ˉ
μ
+δu
μ
 around a particle initially at rest 
𝑢
ˉ
𝜇
=
𝛿
0
𝜇
u
ˉ
μ
=δ
0
μ
	​

, so at first order 
𝑢
𝛼
∂
𝛼
𝑢
𝜇
≃
𝑢
ˉ
0
∂
0
𝛿
𝑢
𝜇
=
d
𝛿
𝑢
𝜇
d
𝑡
u
α
∂
α
	​

u
μ
≃
u
ˉ
0
∂
0
	​

δu
μ
=
dt
dδu
μ
	​

!)

---

### User

whats delta GAMMA^mu_00 in 4.36, im confused

---

### Model

𝛿
Γ
𝜇
00
δΓ
μ
00
	​

 is the first-order perturbation to the Christoffel symbol 
Γ
𝜇
00
Γ
μ
00
	​

 caused by the presence of the star (i.e., the 
𝐶
𝑟
r
C
	​

 terms in the metric far from the star, Eq. 4.34).

Here is exactly what it means and where Eq. (4.36) and Eq. (4.37) come from.

1. Splitting 
Γ
𝜇
𝛼
𝛽
Γ
μ
αβ
	​

 into Background + Perturbation

Far from the star (
𝑟
≫
𝑅
𝑆
r≫R
S
	​

), Eq. (4.34) splits the metric into two parts:

𝑔
≃
[
−
d
𝑡
2
+
d
𝑟
2
+
𝑟
2
(
d
𝜃
2
+
sin
⁡
2
𝜃
d
𝜙
2
)
]
⏟
𝑔
ˉ
 (Minkowski in spherical coords)
+
[
−
𝐶
𝑟
d
𝑡
2
−
𝐶
𝑟
d
𝑟
2
]
⏟
𝛿
𝑔
 (order 
1
/
𝑟
 perturbation)
g≃
g
ˉ
	​

 (Minkowski in spherical coords)
[−dt
2
+dr
2
+r
2
(dθ
2
+sin
2
θdϕ
2
)]
	​

	​

+
δg (order 1/r perturbation)
[−
r
C
	​

dt
2
−
r
C
	​

dr
2
]
	​

	​


Because 
Γ
Γ
 depends on the metric and its derivatives, it splits the exact same way:

Γ
𝜇
𝛼
𝛽
=
Γ
ˉ
𝜇
𝛼
𝛽
+
𝛿
Γ
𝜇
𝛼
𝛽
Γ
μ
αβ
	​

=
Γ
ˉ
μ
αβ
	​

+δΓ
μ
αβ
	​


Γ
ˉ
𝜇
𝛼
𝛽
Γ
ˉ
μ
αβ
	​

: the Christoffel symbols of empty Minkowski space in spherical coordinates (order 
0
0
 in 
𝐶
/
𝑟
C/r
).

𝛿
Γ
𝜇
𝛼
𝛽
δΓ
μ
αβ
	​

: the extra piece of order 
𝑂
(
𝐶
/
𝑟
)
O(C/r)
 coming from 
𝛿
𝑔
δg
 (the star's gravity).

2. Why only 
𝛿
Γ
𝜇
00
δΓ
μ
00
	​

 survives in Eq. (4.36)

Plug 
𝑢
𝜇
=
𝑢
ˉ
𝜇
+
𝛿
𝑢
𝜇
u
μ
=
u
ˉ
μ
+δu
μ
 (with 
𝑢
ˉ
𝜇
=
𝛿
0
𝜇
u
ˉ
μ
=δ
0
μ
	​

, particle at rest) and 
Γ
𝜇
𝛼
𝛽
=
Γ
ˉ
𝜇
𝛼
𝛽
+
𝛿
Γ
𝜇
𝛼
𝛽
Γ
μ
αβ
	​

=
Γ
ˉ
μ
αβ
	​

+δΓ
μ
αβ
	​

 into Eq. (4.35):

𝑢
𝛼
∂
𝛼
𝑢
𝜇
+
Γ
𝜇
𝛼
𝛽
𝑢
𝛼
𝑢
𝛽
=
0
u
α
∂
α
	​

u
μ
+Γ
μ
αβ
	​

u
α
u
β
=0

Keep only terms up to first order in the small perturbations (
𝛿
𝑢
𝜇
δu
μ
 and 
𝛿
Γ
δΓ
):

First term (
𝑢
𝛼
∂
𝛼
𝑢
𝜇
u
α
∂
α
	​

u
μ
):
Since 
𝑢
ˉ
𝜇
=
𝛿
0
𝜇
u
ˉ
μ
=δ
0
μ
	​

 is constant (
∂
𝛼
𝑢
ˉ
𝜇
=
0
∂
α
	​

u
ˉ
μ
=0
), and dropping the second-order term 
𝛿
𝑢
𝛼
∂
𝛼
𝛿
𝑢
𝜇
δu
α
∂
α
	​

δu
μ
:

𝑢
𝛼
∂
𝛼
𝑢
𝜇
≃
𝑢
ˉ
𝛼
∂
𝛼
𝛿
𝑢
𝜇
=
𝛿
0
𝛼
∂
𝛼
𝛿
𝑢
𝜇
=
∂
0
𝛿
𝑢
𝜇
=
d
𝛿
𝑢
𝜇
d
𝑡
u
α
∂
α
	​

u
μ
≃
u
ˉ
α
∂
α
	​

δu
μ
=δ
0
α
	​

∂
α
	​

δu
μ
=∂
0
	​

δu
μ
=
dt
dδu
μ
	​


Second term (
Γ
𝜇
𝛼
𝛽
𝑢
𝛼
𝑢
𝛽
Γ
μ
αβ
	​

u
α
u
β
):
Expanding to first order gives:

Γ
ˉ
𝜇
00
+
2
Γ
ˉ
𝜇
0
𝛽
𝛿
𝑢
𝛽
+
𝛿
Γ
𝜇
00
Γ
ˉ
μ
00
	​

+2
Γ
ˉ
μ
0β
	​

δu
β
+δΓ
μ
00
	​


In flat Minkowski space in spherical coordinates, 
𝑔
ˉ
00
=
−
1
g
ˉ
	​

00
	​

=−1
 is constant, 
𝑔
ˉ
0
𝑖
=
0
g
ˉ
	​

0i
	​

=0
, and no metric component depends on 
𝑡
=
𝑥
0
t=x
0
, so 
Γ
ˉ
𝜇
0
𝛽
=
0
Γ
ˉ
μ
0β
	​

=0
 for all 
𝜇
,
𝛽
μ,β
! That kills both 
Γ
ˉ
𝜇
00
Γ
ˉ
μ
00
	​

 and 
2
Γ
ˉ
𝜇
0
𝛽
𝛿
𝑢
𝛽
2
Γ
ˉ
μ
0β
	​

δu
β
.

What remains is Eq. (4.36):

d
𝛿
𝑢
𝜇
d
𝑡
+
𝛿
Γ
𝜇
00
=
0
dt
dδu
μ
	​

+δΓ
μ
00
	​

=0

3. How to compute 
𝛿
Γ
𝜇
00
δΓ
μ
00
	​

 explicitly (Eq. 4.37)

Use the Christoffel formula (Eq. 3.171):

Γ
𝜇
00
=
1
2
𝑔
𝜇
𝜆
(
∂
0
𝑔
𝜆
0
+
∂
0
𝑔
0
𝜆
−
∂
𝜆
𝑔
00
)
Γ
μ
00
	​

=
2
1
	​

g
μλ
(∂
0
	​

g
λ0
	​

+∂
0
	​

g
0λ
	​

−∂
λ
	​

g
00
	​

)

The metric (4.34) is static (
∂
0
=
0
∂
0
	​

=0
) and diagonal (
𝑔
𝜇
𝜆
=
0
g
μλ
=0
 for 
𝜆
≠
𝜇
λ

=μ
), so:

Γ
𝜇
00
=
−
1
2
𝑔
𝜇
𝜇
∂
𝜇
𝑔
00
(
no sum on 
𝜇
)
Γ
μ
00
	​

=−
2
1
	​

g
μμ
∂
μ
	​

g
00
	​

(no sum on μ)

Since 
𝑔
00
=
−
(
1
+
𝐶
𝑟
)
g
00
	​

=−(1+
r
C
	​

)
 depends only on 
𝑟
=
𝑥
1
r=x
1
:

For 
𝜇
=
0
,
2
,
3
μ=0,2,3
: 
∂
𝜇
𝑔
00
=
0
⟹
𝛿
Γ
𝜇
00
=
0
∂
μ
	​

g
00
	​

=0⟹δΓ
μ
00
	​

=0
.

For 
𝜇
=
1
μ=1
 (
𝑟
r
): 
∂
𝑟
𝑔
00
=
+
𝐶
𝑟
2
∂
r
	​

g
00
	​

=+
r
2
C
	​

, and at leading order 
𝑔
11
≃
1
g
11
≃1
, so:

𝛿
Γ
1
00
≃
−
1
2
(
1
)
(
𝐶
𝑟
2
)
=
−
𝐶
2
𝑟
2
δΓ
1
00
	​

≃−
2
1
	​

(1)(
r
2
C
	​

)=−
2r
2
C
	​


Writing all four components together with 
𝛿
𝜇
1
δ
μ1
 gives Eq. (4.37):

𝛿
Γ
𝜇
00
≃
−
𝐶
2
𝑟
2
𝛿
𝜇
1
δΓ
μ
00
	​

≃−
2r
2
C
	​

δ
μ1

Plugging 
𝜇
=
1
μ=1
 into Eq. (4.36) (with 
𝛿
𝑢
1
≃
d
𝑟
d
𝑡
δu
1
≃
dt
dr
	​

) gives 
d
2
𝑟
d
𝑡
2
=
𝐶
2
𝑟
2
dt
2
d
2
r
	​

=
2r
2
C
	​

, which matches Newton's law 
−
𝐺
𝑀
𝑟
2
−
r
2
GM
	​

 when 
𝐶
=
−
2
𝐺
𝑀
C=−2GM
.

---

### User

im confused, if  C = -2GM
and Rs = 2GM, then C = - Rs
but then why if I compare 4.34, and 4.40 (or 4.42), only the first term of the metric has its sign flipped, shouldnt the second one be positive aswell ?

---

### Model

Look closely at the exponent 
−
1
−1
 on the 
d
𝑟
2
dr
2
 term!

Eq. (4.33) is the exact solution, with an exponent 
−
1
−1
 on the second term:

𝑔
𝑟
𝑟
=
(
1
+
𝐶
𝑟
)
−
1
g
rr
	​

=(1+
r
C
	​

)
−1

Eq. (4.34) is a first-order Taylor approximation for large 
𝑟
r
 (using 
(
1
+
𝑥
)
−
1
≃
1
−
𝑥
(1+x)
−1
≃1−x
 for 
∣
𝑥
∣
≪
1
∣x∣≪1
), which removes the exponent by flipping the sign inside:

𝑔
𝑟
𝑟
=
(
1
+
𝐶
𝑟
)
−
1
≃
1
−
𝐶
𝑟
g
rr
	​

=(1+
r
C
	​

)
−1
≃1−
r
C
	​


Eqs. (4.40) and (4.42) go back to the exact metric (no Taylor expansion), so the 
−
1
−1
 exponent is back:

𝑔
𝑟
𝑟
=
(
1
−
𝑅
𝑆
𝑟
)
−
1
g
rr
	​

=(1−
r
R
S
	​

	​

)
−1

If you substitute 
𝐶
=
−
𝑅
𝑆
C=−R
S
	​

 consistently:

Into the exact Eq. (4.33): 
(
1
+
𝐶
𝑟
)
−
1
⟶
(
1
−
𝑅
𝑆
𝑟
)
−
1
(1+
r
C
	​

)
−1
⟶(1−
r
R
S
	​

	​

)
−1
, which is Eq. (4.40)/(4.42).

Into the expanded Eq. (4.34): 
(
1
−
𝐶
𝑟
)
⟶
(
1
+
𝑅
𝑆
𝑟
)
(1−
r
C
	​

)⟶(1+
r
R
S
	​

	​

)
, which is positive—and matches the first-order expansion of 
(
1
−
𝑅
𝑆
𝑟
)
−
1
≃
1
+
𝑅
𝑆
𝑟
(1−
r
R
S
	​

	​

)
−1
≃1+
r
R
S
	​

	​

!

---

### User

i didnt quite get the equality in the sentence right before 4.46

---

### Model

That equality comes from the normalisation of the 4-velocity—and there is actually a subtle caveat in the notes (it only works for timelike geodesics, not lightlike ones!).

1. Where 
d
𝜆
=
−
𝑢
𝜇
d
𝑥
𝜇
dλ=−u
μ
	​

dx
μ
 comes from (Timelike case: 
𝜆
=
𝜏
λ=τ
, 
𝜀
=
−
1
ε=−1
)

For a timelike geodesic parametrised by proper time 
𝜆
=
𝜏
λ=τ
, we have:

𝑢
𝜇
=
d
𝑥
𝜇
d
𝜏
⟹
d
𝑥
𝜇
=
𝑢
𝜇
d
𝜏
u
μ
=
dτ
dx
μ
	​

⟹dx
μ
=u
μ
dτ

Normalisation (Eq. 4.47 with 
𝜀
=
−
1
ε=−1
): 
𝑔
𝜇
𝜈
𝑢
𝜇
𝑢
𝜈
=
𝑢
𝜇
𝑢
𝜇
=
−
1
g
μν
	​

u
μ
u
ν
=u
μ
	​

u
μ
=−1

Now multiply 
d
𝑥
𝜇
=
𝑢
𝜇
d
𝜏
dx
μ
=u
μ
dτ
 by 
−
𝑢
𝜇
−u
μ
	​

:

−
𝑢
𝜇
d
𝑥
𝜇
=
−
𝑢
𝜇
(
𝑢
𝜇
d
𝜏
)
=
−
(
𝑢
𝜇
𝑢
𝜇
)
⏟
=
−
1
d
𝜏
=
d
𝜏
−u
μ
	​

dx
μ
=−u
μ
	​

(u
μ
dτ)=−
=−1
(u
μ
	​

u
μ
)
	​

	​

dτ=dτ

Geometrically, since 
d
𝑝
=
d
𝑥
𝜇
𝑒
(
𝜇
)
=
d
𝜏
𝑢
dp=dx
μ
e
(μ)
	​

=dτu
 is an infinitesimal step along the worldline, projecting it onto 
−
𝑢
−u
 via the metric gives the proper time elapsed: 
−
𝑔
(
𝑢
,
d
𝑝
)
=
−
𝑢
𝜇
d
𝑥
𝜇
=
d
𝜏
−g(u,dp)=−u
μ
	​

dx
μ
=dτ
.

2. Why it might look confusing (Lightlike case: 
𝜀
=
0
ε=0
)

In general, for 
𝜀
∈
{
−
1
,
0
}
ε∈{−1,0}
 in Eq. (4.47), plugging 
d
𝑥
𝜇
=
𝑢
𝜇
d
𝜆
dx
μ
=u
μ
dλ
 into 
−
𝑢
𝜇
d
𝑥
𝜇
−u
μ
	​

dx
μ
 gives:

−
𝑢
𝜇
d
𝑥
𝜇
=
−
(
𝑢
𝜇
𝑢
𝜇
)
d
𝜆
=
−
𝜀
d
𝜆
−u
μ
	​

dx
μ
=−(u
μ
	​

u
μ
)dλ=−εdλ

For timelike geodesics (
𝜀
=
−
1
ε=−1
, 
𝜆
=
𝜏
λ=τ
): 
−
𝑢
𝜇
d
𝑥
𝜇
=
d
𝜏
−u
μ
	​

dx
μ
=dτ
.

For lightlike geodesics (
𝜀
=
0
ε=0
): 
𝑢
𝜇
𝑢
𝜇
=
0
u
μ
	​

u
μ
=0
, so 
−
𝑢
𝜇
d
𝑥
𝜇
=
0
≠
d
𝜆
−u
μ
	​

dx
μ
=0

=dλ
.

So that remark before Eq. (4.46) is strictly true for timelike geodesics with proper time 
𝜆
=
𝜏
λ=τ
, and is just a slight slip in the notes when writing timelike and lightlike geodesics together (like the small index typo in Eq. 4.45 right above it, where 
Γ
𝜇
𝜈
𝜌
𝑢
𝜇
𝑢
𝜌
Γ
μ
νρ
	​

u
μ
u
ρ
 should be 
Γ
𝜇
𝜈
𝜌
𝑢
𝜈
𝑢
𝜌
Γ
μ
νρ
	​

u
ν
u
ρ
).

---

### User

the rewriting of the onnection coefficient, do you just rederive them using the new metric, or is there a way to quickly convert them ? cause obviously those who didnt rely on nu and lambda will be unchanged, but the one that relies on them, a direct swap of lambda or nu ... well I guess I just say like lambda = -ln(1 - Rs/r) = nu, and I just take those  ?derivative ?

---

### Model

Yes, you can convert them directly! There is no need to rederive the Christoffel symbols from scratch—that is the whole reason Section 4.2.1 computed Eqs. (4.15)–(4.19) in terms of 
𝜈
(
𝑡
,
𝑟
)
ν(t,r)
 and 
𝜆
(
𝑡
,
𝑟
)
λ(t,r)
 first.

Just watch out for one minus sign in what you wrote: 
𝜆
=
−
𝜈
λ=−ν
, not 
+
𝜈
+ν
!

1. The exact matching between Eqs. (4.12) and (4.40)

Compare the general metric (4.12) with the Schwarzschild metric (4.40):

𝑒
𝜈
=
1
−
𝑅
𝑆
𝑟
,
𝑒
𝜆
=
(
1
−
𝑅
𝑆
𝑟
)
−
1
e
ν
=1−
r
R
S
	​

	​

,e
λ
=(1−
r
R
S
	​

	​

)
−1

Taking the logarithm (and noticing there is no 
𝑡
t
-dependence):

𝜈
(
𝑟
)
=
+
ln
⁡
(
1
−
𝑅
𝑆
𝑟
)
,
𝜆
(
𝑟
)
=
−
ln
⁡
(
1
−
𝑅
𝑆
𝑟
)
=
−
𝜈
(
𝑟
)
ν(r)=+ln(1−
r
R
S
	​

	​

),λ(r)=−ln(1−
r
R
S
	​

	​

)=−ν(r)

So immediately:

Time derivatives vanish: 
∂
𝜈
∂
𝑡
=
∂
𝜆
∂
𝑡
=
0
∂t
∂ν
	​

=
∂t
∂λ
	​

=0
, which kills 
Γ
0
00
Γ
0
00
	​

, 
Γ
0
11
Γ
0
11
	​

, and 
Γ
1
01
=
Γ
1
10
Γ
1
01
	​

=Γ
1
10
	​

.

Radial derivatives:

∂
𝜈
∂
𝑟
=
𝑅
𝑆
/
𝑟
2
1
−
𝑅
𝑆
/
𝑟
=
𝑅
𝑆
𝑟
(
𝑟
−
𝑅
𝑆
)
,
∂
𝜆
∂
𝑟
=
−
∂
𝜈
∂
𝑟
=
−
𝑅
𝑆
𝑟
(
𝑟
−
𝑅
𝑆
)
∂r
∂ν
	​

=
1−R
S
	​

/r
R
S
	​

/r
2
	​

=
r(r−R
S
	​

)
R
S
	​

	​

,
∂r
∂λ
	​

=−
∂r
∂ν
	​

=−
r(r−R
S
	​

)
R
S
	​

	​


Exponentials:

𝑒
−
𝜆
=
1
−
𝑅
𝑆
𝑟
=
𝑟
−
𝑅
𝑆
𝑟
,
𝑒
𝜈
−
𝜆
=
(
1
−
𝑅
𝑆
𝑟
)
2
=
(
𝑟
−
𝑅
𝑆
)
2
𝑟
2
e
−λ
=1−
r
R
S
	​

	​

=
r
r−R
S
	​

	​

,e
ν−λ
=(1−
r
R
S
	​

	​

)
2
=
r
2
(r−R
S
	​

)
2
	​


2. Plugging straight into Eqs. (4.15)–(4.19)

Eq. (4.15): 
Γ
0
01
=
Γ
0
10
=
1
2
∂
𝜈
∂
𝑟
=
𝑅
𝑆
2
𝑟
(
𝑟
−
𝑅
𝑆
)
Γ
0
01
	​

=Γ
0
10
	​

=
2
1
	​

∂r
∂ν
	​

=
2r(r−R
S
	​

)
R
S
	​

	​

 
⟶
⟶
 Eq. (4.48)

Eq. (4.16):

Γ
1
00
=
𝑒
𝜈
−
𝜆
2
∂
𝜈
∂
𝑟
=
1
2
(
𝑟
−
𝑅
𝑆
)
2
𝑟
2
⋅
𝑅
𝑆
𝑟
(
𝑟
−
𝑅
𝑆
)
=
𝑅
𝑆
(
𝑟
−
𝑅
𝑆
)
2
𝑟
3
Γ
1
00
	​

=
2
e
ν−λ
	​

∂r
∂ν
	​

=
2
1
	​

r
2
(r−R
S
	​

)
2
	​

⋅
r(r−R
S
	​

)
R
S
	​

	​

=
2r
3
R
S
	​

(r−R
S
	​

)
	​

 
⟶
⟶
 Eq. (4.49)

Γ
1
11
=
1
2
∂
𝜆
∂
𝑟
=
−
𝑅
𝑆
2
𝑟
(
𝑟
−
𝑅
𝑆
)
Γ
1
11
	​

=
2
1
	​

∂r
∂λ
	​

=−
2r(r−R
S
	​

)
R
S
	​

	​

 
⟶
⟶
 Eq. (4.49)

Eq. (4.17):

Γ
1
22
=
−
𝑟
𝑒
−
𝜆
=
−
𝑟
(
1
−
𝑅
𝑆
𝑟
)
=
𝑅
𝑆
−
𝑟
Γ
1
22
	​

=−re
−λ
=−r(1−
r
R
S
	​

	​

)=R
S
	​

−r
 
⟶
⟶
 Eq. (4.50)

Γ
1
33
=
−
𝑟
𝑒
−
𝜆
sin
⁡
2
𝜃
=
(
𝑅
𝑆
−
𝑟
)
sin
⁡
2
𝜃
Γ
1
33
	​

=−re
−λ
sin
2
θ=(R
S
	​

−r)sin
2
θ
 
⟶
⟶
 Eq. (4.50)

Eqs. (4.18)–(4.19): Independent of 
𝜈
ν
 and 
𝜆
λ
, so they stay identical in Eqs. (4.51)–(4.52) (note a tiny typo in Eq. 4.52 of the PDF: it printed 
Γ
3
12
Γ
3
12
	​

 instead of 
Γ
3
13
Γ
3
13
	​

 as in Eq. 4.19).

(Quick shortcut: you don't even need 
ln
⁡
ln
 if you remember 
∂
𝑟
𝜈
=
(
𝑒
𝜈
)
′
𝑒
𝜈
∂
r
	​

ν=
e
ν
(e
ν
)
′
	​

—just differentiate 
1
−
𝑅
𝑆
/
𝑟
1−R
S
	​

/r
 and divide by 
1
−
𝑅
𝑆
/
𝑟
1−R
S
	​

/r
!)

---

### User

4.54 is wrong right ?

---

### Model

Yes, good catch—Eq. (4.54) has a typo!

In the second term, it is missing a factor of 
(
𝑟
−
𝑅
𝑆
)
(r−R
S
	​

)
:

What the notes wrote (4.54):

d
2
𝑟
d
𝜆
2
+
𝑅
𝑆
2
𝑟
3
(
d
𝑡
d
𝜆
)
2
−
…
dλ
2
d
2
r
	​

+
2r
3
R
S
	​

	​

(
dλ
dt
	​

)
2
−…

What it should be (using 
Γ
1
00
=
𝑅
𝑆
(
𝑟
−
𝑅
𝑆
)
2
𝑟
3
Γ
1
00
	​

=
2r
3
R
S
	​

(r−R
S
	​

)
	​

 from Eq. 4.49):

d
2
𝑟
d
𝜆
2
+
𝑅
𝑆
(
𝑟
−
𝑅
𝑆
)
2
𝑟
3
(
d
𝑡
d
𝜆
)
2
−
𝑅
𝑆
2
𝑟
(
𝑟
−
𝑅
𝑆
)
(
d
𝑟
d
𝜆
)
2
−
(
𝑟
−
𝑅
𝑆
)
[
(
d
𝜃
d
𝜆
)
2
+
sin
⁡
2
𝜃
(
d
𝜙
d
𝜆
)
2
]
=
0
dλ
2
d
2
r
	​

+
2r
3
R
S
	​

(r−R
S
	​

)
	​

(
dλ
dt
	​

)
2
−
2r(r−R
S
	​

)
R
S
	​

	​

(
dλ
dr
	​

)
2
−(r−R
S
	​

)[(
dλ
dθ
	​

)
2
+sin
2
θ(
dλ
dϕ
	​

)
2
]=0

Two fast ways to be 100% sure it's a typo

Check the units/dimensions:
In 
𝑐
=
1
c=1
 units, 
𝑟
r
 and 
𝑅
𝑆
R
S
	​

 have units of length 
𝐿
L
, and 
𝑡
t
 has units of 
𝐿
L
.

d
2
𝑟
d
𝜆
2
dλ
2
d
2
r
	​

 has units 
𝐿
/
[
𝜆
]
2
L/[λ]
2
.

𝑅
𝑆
2
𝑟
3
(
d
𝑡
d
𝜆
)
2
2r
3
R
S
	​

	​

(
dλ
dt
	​

)
2
 has units 
𝐿
𝐿
3
𝐿
2
[
𝜆
]
2
=
1
/
[
𝜆
]
2
L
3
L
	​

[λ]
2
L
2
	​

=1/[λ]
2
 — missing a length 
𝐿
L
!

With 
(
𝑟
−
𝑅
𝑆
)
(r−R
S
	​

)
 restored, 
𝑅
𝑆
(
𝑟
−
𝑅
𝑆
)
2
𝑟
3
(
d
𝑡
d
𝜆
)
2
2r
3
R
S
	​

(r−R
S
	​

)
	​

(
dλ
dt
	​

)
2
 has units 
𝐿
/
[
𝜆
]
2
L/[λ]
2
, matching all the other terms.

Watch how it propagates into Eq. (4.73):
On p. 179, when substituting 
d
𝑡
d
𝜆
=
𝑟
𝑒
𝑟
−
𝑅
𝑆
dλ
dt
	​

=
r−R
S
	​

re
	​

 into Eq. (4.54), the typo causes Eq. (4.73) to read 
+
𝑒
2
𝑅
𝑆
2
𝑟
(
𝑟
−
𝑅
𝑆
)
2
+
2r(r−R
S
	​

)
2
e
2
R
S
	​

	​

, whereas the true term is 
+
𝑒
2
𝑅
𝑆
2
𝑟
(
𝑟
−
𝑅
𝑆
)
+
2r(r−R
S
	​

)
e
2
R
S
	​

	​

. (Fortunately, the rest of Chapter 4 doesn't use Eq. 4.73—it uses the master equation 4.75 derived directly from 
𝑔
(
𝑢
,
𝑢
)
=
𝜀
g(u,u)=ε
, which is completely unaffected and correct!)

(Bonus heads-up on that same block of equations: Eq. (4.55) right below it is also missing a square on 
(
d
𝜙
d
𝜆
)
2
(
dλ
dϕ
	​

)
2
, and Eq. (4.56) is missing the factor of 
d
𝜙
d
𝜆
dλ
dϕ
	​

? No, Eq. (4.56) is fine—it has 
2
cos
⁡
𝜃
sin
⁡
𝜃
d
𝜃
d
𝜆
d
𝜙
d
𝜆
2
sinθ
cosθ
	​

dλ
dθ
	​

dλ
dϕ
	​

.)

---

### User

okey now working at 4.58 etc
first, im confused by the starting formula, shouldnt the brackets be with an indice aswell since we have the u^alpha in front ? im always a little bit confused by this, like the different way of writing the geodesic equation

also the ualpha_nabla_alphaubeta, is it zero bcs u is a geodesic, thus it equals zero by definition
also explain this splitting in symmetric thing

---

### Model

Every single piece of Eqs. (4.58)–(4.62) makes total sense once you unpack the indices. Let's go through your three questions one by one:

1. Why are there NO free indices on the brackets in Eq. (4.58)?

Look at what is inside the brackets:

𝑔
(
𝜉
,
𝑢
)
=
𝑔
𝛽
𝛾
𝜉
𝛽
𝑢
𝛾
=
𝜉
𝛽
𝑢
𝛽
g(ξ,u)=g
βγ
	​

ξ
β
u
γ
=ξ
β
	​

u
β

Both 
𝛽
β
 and 
𝛾
γ
 are summed (dummy) indices, so 
𝑔
(
𝜉
,
𝑢
)
g(ξ,u)
 has no free indices—it is a scalar function (a single number at each point along the curve).

How does 
∇
𝑢
∇
u
	​

 act on a scalar function 
𝑓
f
? By Eq. (3.134) (p. 129):

∇
𝑢
𝑓
=
𝑢
𝛼
∂
𝛼
𝑓
=
𝑢
𝛼
∇
𝛼
𝑓
∇
u
	​

f=u
α
∂
α
	​

f=u
α
∇
α
	​

f

Again, 
𝛼
α
 is summed with 
𝑢
𝛼
u
α
, so the result is still a scalar! That is why there is no extra free index on the brackets.

The 4 equivalent ways of writing the geodesic equation

It helps to keep this "translation dictionary" in mind—they all say the exact same thing (
𝛽
β
 is the single free index in all component forms):

Abstract (index-free): 
∇
𝑢
𝑢
=
0
∇
u
	​

u=0

Covariant derivative components: 
(
∇
𝑢
𝑢
)
𝛽
=
𝑢
𝛼
∇
𝛼
𝑢
𝛽
=
0
(∇
u
	​

u)
β
=u
α
∇
α
	​

u
β
=0

Expanded with 
∂
𝛼
∂
α
	​

 and 
Γ
Γ
 (Eq. 4.35): 
𝑢
𝛼
∂
𝛼
𝑢
𝛽
+
Γ
𝛽
𝛼
𝜌
𝑢
𝛼
𝑢
𝜌
=
0
u
α
∂
α
	​

u
β
+Γ
β
αρ
	​

u
α
u
ρ
=0

With parameter 
𝜆
λ
 (Eq. 4.45 / 3.159): 
d
𝑢
𝛽
d
𝜆
+
Γ
𝛽
𝛼
𝜌
𝑢
𝛼
𝑢
𝜌
=
0
dλ
du
β
	​

+Γ
β
αρ
	​

u
α
u
ρ
=0
 
⟺
⟺
 
d
2
𝑥
𝛽
d
𝜆
2
+
Γ
𝛽
𝛼
𝜌
d
𝑥
𝛼
d
𝜆
d
𝑥
𝜌
d
𝜆
=
0
dλ
2
d
2
x
β
	​

+Γ
β
αρ
	​

dλ
dx
α
	​

dλ
dx
ρ
	​

=0

In Eq. (4.58)–(4.60), form (2) is used because 
∇
𝛼
∇
α
	​

 obeys the ordinary product rule, letting you differentiate 
𝜉
𝛽
𝑢
𝛽
ξ
β
	​

u
β
 without writing any 
Γ
Γ
's.

2. Why is 
𝑢
𝛼
∇
𝛼
𝑢
𝛽
=
0
u
α
∇
α
	​

u
β
=0
 in Eq. (4.60)?

Yes, exactly! By definition, a geodesic has 
∇
𝑢
𝑢
=
0
∇
u
	​

u=0
, which in components (form #2 above) is literally:

𝑢
𝛼
∇
𝛼
𝑢
𝛽
=
0
u
α
∇
α
	​

u
β
=0

So the second term of the product rule drops out immediately, leaving only:

(
𝑢
𝛼
∇
𝛼
𝜉
𝛽
)
𝑢
𝛽
=
(
∇
𝛼
𝜉
𝛽
)
𝑢
𝛼
𝑢
𝛽
(u
α
∇
α
	​

ξ
β
	​

)u
β
=(∇
α
	​

ξ
β
	​

)u
α
u
β

3. How does the symmetrisation splitting in Eqs. (4.61)–(4.62) work?

Start from what survived in Eq. (4.60):

(
∇
𝛼
𝜉
𝛽
)
𝑢
𝛼
𝑢
𝛽
(∇
α
	​

ξ
β
	​

)u
α
u
β

Notice two things:

𝛼
α
 and 
𝛽
β
 are dummy indices (both summed from 
0
0
 to 
3
3
), so we can rename them 
𝛼
↔
𝛽
α↔β
 without changing the value.

The product 
𝑢
𝛼
𝑢
𝛽
u
α
u
β
 is symmetric: 
𝑢
𝛼
𝑢
𝛽
=
𝑢
𝛽
𝑢
𝛼
u
α
u
β
=u
β
u
α
.

So we split the term into two halves and rename 
𝛼
↔
𝛽
α↔β
 in the second half:

(
∇
𝛼
𝜉
𝛽
)
𝑢
𝛼
𝑢
𝛽
=
1
2
(
∇
𝛼
𝜉
𝛽
)
𝑢
𝛼
𝑢
𝛽
+
1
2
(
∇
𝛽
𝜉
𝛼
)
𝑢
𝛽
𝑢
𝛼
⏟
renamed 
𝛼
↔
𝛽
(∇
α
	​

ξ
β
	​

)u
α
u
β
=
2
1
	​

(∇
α
	​

ξ
β
	​

)u
α
u
β
+
2
1
	​

renamed α↔β
(∇
β
	​

ξ
α
	​

)u
β
u
α
	​

	​


Since 
𝑢
𝛽
𝑢
𝛼
=
𝑢
𝛼
𝑢
𝛽
u
β
u
α
=u
α
u
β
, we factor it out:

=
1
2
(
∇
𝛼
𝜉
𝛽
+
∇
𝛽
𝜉
𝛼
)
𝑢
𝛼
𝑢
𝛽
(Eq. 4.61)
=
2
1
	​

(∇
α
	​

ξ
β
	​

+∇
β
	​

ξ
α
	​

)u
α
u
β
(Eq. 4.61)

Finally, round parentheses around indices is the standard shorthand for the symmetric part:

∇
(
𝛼
𝜉
𝛽
)
≡
1
2
(
∇
𝛼
𝜉
𝛽
+
∇
𝛽
𝜉
𝛼
)
∇
(α
	​

ξ
β)
	​

≡
2
1
	​

(∇
α
	​

ξ
β
	​

+∇
β
	​

ξ
α
	​

)

which gives Eq. (4.62):

∇
(
𝛼
𝜉
𝛽
)
𝑢
𝛼
𝑢
𝛽
=
0
∇
(α
	​

ξ
β)
	​

u
α
u
β
=0

Why do we do this? Because Killing's equation (Eq. 4.57) is 
∇
(
𝛼
𝜉
𝛽
)
=
0
∇
(α
	​

ξ
β)
	​

=0
! You don't need 
∇
𝛼
𝜉
𝛽
∇
α
	​

ξ
β
	​

 itself to be zero—only its symmetric part has to vanish (the antisymmetric part 
∇
[
𝛼
𝜉
𝛽
]
∇
[α
	​

ξ
β]
	​

 automatically gives 
0
0
 when contracted with the symmetric tensor 
𝑢
𝛼
𝑢
𝛽
u
α
u
β
).

---

### User

wait but this I want to clarify, is the parenthesis here to say "we take the symmetric part only"
but we derived it from the equation bcs everything was symmetric, wasnt it ? ooooh no, we only used the symmetry for the u product, right ?

---

### Model

Yes—you nailed it!

The parentheses always mean "take the symmetric part":

∇
(
𝛼
𝜉
𝛽
)
≡
1
2
(
∇
𝛼
𝜉
𝛽
+
∇
𝛽
𝜉
𝛼
)
∇
(α
	​

ξ
β)
	​

≡
2
1
	​

(∇
α
	​

ξ
β
	​

+∇
β
	​

ξ
α
	​

)

∇
𝛼
𝜉
𝛽
∇
α
	​

ξ
β
	​

 itself is NOT symmetric!
Any 2-index tensor splits into a symmetric part plus an antisymmetric part:

∇
𝛼
𝜉
𝛽
=
∇
(
𝛼
𝜉
𝛽
)
+
∇
[
𝛼
𝜉
𝛽
]
∇
α
	​

ξ
β
	​

=∇
(α
	​

ξ
β)
	​

+∇
[α
	​

ξ
β]
	​


(In fact, for a Killing vector, 
∇
(
𝛼
𝜉
𝛽
)
=
0
∇
(α
	​

ξ
β)
	​

=0
, which means 
∇
𝛼
𝜉
𝛽
∇
α
	​

ξ
β
	​

 is actually purely antisymmetric!)

We ONLY used the symmetry of 
𝑢
𝛼
𝑢
𝛽
u
α
u
β
:
Because 
𝑢
𝛼
𝑢
𝛽
=
𝑢
𝛽
𝑢
𝛼
u
α
u
β
=u
β
u
α
 is symmetric, when you contract it with 
∇
𝛼
𝜉
𝛽
∇
α
	​

ξ
β
	​

, the antisymmetric part vanishes identically (
∇
[
𝛼
𝜉
𝛽
]
𝑢
𝛼
𝑢
𝛽
=
0
∇
[α
	​

ξ
β]
	​

u
α
u
β
=0
) and only the symmetric part survives:

(
∇
𝛼
𝜉
𝛽
)
𝑢
𝛼
𝑢
𝛽
=
∇
(
𝛼
𝜉
𝛽
)
𝑢
𝛼
𝑢
𝛽
(∇
α
	​

ξ
β
	​

)u
α
u
β
=∇
(α
	​

ξ
β)
	​

u
α
u
β

That's why the dummy-index swap 
𝛼
↔
𝛽
α↔β
 in Eq. (4.61) pulls out 
∇
(
𝛼
𝜉
𝛽
)
∇
(α
	​

ξ
β)
	​

 automatically—and then Killing's equation 
∇
(
𝛼
𝜉
𝛽
)
=
0
∇
(α
	​

ξ
β)
	​

=0
 makes the whole thing zero!

---

### User

show me how the antisym gives zeo

---

### Model

Here are two ways to see it—first the quick algebraic proof, then written out explicitly with numbers/indices so you can watch the terms cancel.

1. The 3-line algebraic proof

Remember the antisymmetric part is defined with square brackets:

∇
[
𝛼
𝜉
𝛽
]
≡
1
2
(
∇
𝛼
𝜉
𝛽
−
∇
𝛽
𝜉
𝛼
)
∇
[α
	​

ξ
β]
	​

≡
2
1
	​

(∇
α
	​

ξ
β
	​

−∇
β
	​

ξ
α
	​

)

Call 
𝐴
𝛼
𝛽
=
∇
[
𝛼
𝜉
𝛽
]
A
αβ
	​

=∇
[α
	​

ξ
β]
	​

. Its defining property is 
𝐴
𝛽
𝛼
=
−
𝐴
𝛼
𝛽
A
βα
	​

=−A
αβ
	​

.

Now let 
𝑆
=
𝐴
𝛼
𝛽
𝑢
𝛼
𝑢
𝛽
S=A
αβ
	​

u
α
u
β
:

Rename the dummy indices 
𝛼
↔
𝛽
α↔β
:

𝑆
=
𝐴
𝛽
𝛼
𝑢
𝛽
𝑢
𝛼
S=A
βα
	​

u
β
u
α

Use antisymmetry (
𝐴
𝛽
𝛼
=
−
𝐴
𝛼
𝛽
A
βα
	​

=−A
αβ
	​

) and symmetry of 
𝑢
𝛽
𝑢
𝛼
=
𝑢
𝛼
𝑢
𝛽
u
β
u
α
=u
α
u
β
:

𝑆
=
(
−
𝐴
𝛼
𝛽
)
(
𝑢
𝛼
𝑢
𝛽
)
=
−
𝑆
S=(−A
αβ
	​

)(u
α
u
β
)=−S

The only number equal to minus itself is zero:

𝑆
=
−
𝑆
⟹
2
𝑆
=
0
⟹
𝑆
=
0
S=−S⟹2S=0⟹S=0

(Equivalently, directly from the definition: 
1
2
∇
𝛼
𝜉
𝛽
𝑢
𝛼
𝑢
𝛽
−
1
2
∇
𝛽
𝜉
𝛼
𝑢
𝛼
𝑢
𝛽
2
1
	​

∇
α
	​

ξ
β
	​

u
α
u
β
−
2
1
	​

∇
β
	​

ξ
α
	​

u
α
u
β
. Swapping 
𝛼
↔
𝛽
α↔β
 in the second term turns it into 
−
1
2
∇
𝛼
𝜉
𝛽
𝑢
𝛽
𝑢
𝛼
=
−
1
2
∇
𝛼
𝜉
𝛽
𝑢
𝛼
𝑢
𝛽
−
2
1
	​

∇
α
	​

ξ
β
	​

u
β
u
α
=−
2
1
	​

∇
α
	​

ξ
β
	​

u
α
u
β
, which directly cancels the first term!)

2. Writing out the sum explicitly (e.g., for indices 
0
0
 and 
1
1
)

If you expand 
∑
𝛼
,
𝛽
𝐴
𝛼
𝛽
𝑢
𝛼
𝑢
𝛽
∑
α,β
	​

A
αβ
	​

u
α
u
β
 term by term:

𝐴
00
𝑢
0
𝑢
0
+
𝐴
11
𝑢
1
𝑢
1
+
𝐴
01
𝑢
0
𝑢
1
+
𝐴
10
𝑢
1
𝑢
0
A
00
	​

u
0
u
0
+A
11
	​

u
1
u
1
+A
01
	​

u
0
u
1
+A
10
	​

u
1
u
0

Diagonal terms (
𝛼
=
𝛽
α=β
):
Antisymmetry forces 
𝐴
00
=
−
𝐴
00
⟹
𝐴
00
=
0
A
00
	​

=−A
00
	​

⟹A
00
	​

=0
 (and 
𝐴
11
=
0
A
11
	​

=0
). So every diagonal term is individually zero.

Off-diagonal pairs (
𝛼
≠
𝛽
α

=β
):
Since 
𝐴
10
=
−
𝐴
01
A
10
	​

=−A
01
	​

 and 
𝑢
1
𝑢
0
=
𝑢
0
𝑢
1
u
1
u
0
=u
0
u
1
:

𝐴
01
𝑢
0
𝑢
1
+
𝐴
10
𝑢
1
𝑢
0
=
𝐴
01
𝑢
0
𝑢
1
−
𝐴
01
𝑢
0
𝑢
1
=
0
A
01
	​

u
0
u
1
+A
10
	​

u
1
u
0
=A
01
	​

u
0
u
1
−A
01
	​

u
0
u
1
=0

Every diagonal term vanishes, and every off-diagonal pair 
(
𝛼
,
𝛽
)
(α,β)
 cancels with 
(
𝛽
,
𝛼
)
(β,α)
—so the whole sum is identically 
0
0
!

---

### User

alright, now explain the intuition behind killing vector

---

### Model

A Killing vector field is simply a mathematical arrow pointing along a symmetry direction of spacetime—a direction in which you can slide or rotate everything without stretching or warping any distances or angles.

Here are the three best ways to build intuition for it (matching Appendix B and Section 4.3.2 of the notes):

1. Geometric Picture: "Directions where the landscape looks identical"

Imagine walking across a surface:

On a flat plane (
𝑅
2
R
2
): You can shift everything right (
∂
𝑥
∂
x
	​

), shift everything up (
∂
𝑦
∂
y
	​

), or rotate around a point. Every distance and angle stays identical. Those 3 motions correspond to 3 Killing vector fields.

On a sphere (
𝑆
2
S
2
, Appendix B.4): You can't shift it linearly without noticing, unless you rotate around the 
𝑥
x
, 
𝑦
y
, or 
𝑧
z
 axis. Every point moves along circles of constant 
𝑥
x
, 
𝑦
y
, or 
𝑧
z
, and the sphere matches itself perfectly. Those 3 rotations (
𝐿
1
,
𝐿
2
,
𝐿
3
L
1
	​

,L
2
	​

,L
3
	​

) are its 3 Killing vector fields.

On a bumpy, irregular potato: No matter how you shift or rotate it, the curvature changes from place to place. It has no symmetries 
⟹
⟹
 0 Killing vectors.

Formally, nudging every point 
𝑝
↦
𝑝
+
𝜖
𝜉
(
𝑝
)
p↦p+ϵξ(p)
 is an infinitesimal isometry (a rigid motion that leaves the metric 
𝑔
g
 unchanged).

2. Why the Killing Equation is 
∇
(
𝛼
𝜉
𝛽
)
=
0
∇
(α
	​

ξ
β)
	​

=0
 (and why the symmetric part matters!)

Think about what happens to a tiny grid of points when you push them along a vector field 
𝜉
ξ
:

The symmetric part 
∇
(
𝛼
𝜉
𝛽
)
∇
(α
	​

ξ
β)
	​

 measures stretching / squashing / shearing (change in lengths and angles—just like strain in a material!).

The antisymmetric part 
∇
[
𝛼
𝜉
𝛽
]
∇
[α
	​

ξ
β]
	​

 measures pure local rotation (turning without changing any lengths or angles).

For a motion along 
𝜉
ξ
 to preserve the metric (be rigid), there must be zero stretching, while rotation is totally fine! That is why the Killing equation only sets the symmetric part to zero:

∇
(
𝛼
𝜉
𝛽
)
=
0
∇
(α
	​

ξ
β)
	​

=0

(For example, a rotation vector field 
𝜉
=
−
𝑦
∂
𝑥
+
𝑥
∂
𝑦
ξ=−y∂
x
	​

+x∂
y
	​

 has 
∂
𝑥
𝜉
𝑦
=
1
∂
x
	​

ξ
y
	​

=1
 and 
∂
𝑦
𝜉
𝑥
=
−
1
∂
y
	​

ξ
x
	​

=−1
: they are non-zero, so 
∇
𝛼
𝜉
𝛽
≠
0
∇
α
	​

ξ
β
	​


=0
, yet their symmetric average 
1
2
(
1
−
1
)
=
0
2
1
	​

(1−1)=0
 vanishes!)

3. Physics Picture: How to spot them & why we care (Noether's Theorem!)

The Golden Shortcut (Appendix B.3, p. 310):
If you write the metric 
𝑔
𝜇
𝜈
g
μν
	​

 in some coordinates and a coordinate 
𝑥
𝜇
x
μ
 does not appear anywhere in 
𝑔
𝜇
𝜈
g
μν
	​

, then shifting 
𝑥
𝜇
↦
𝑥
𝜇
+
const
x
μ
↦x
μ
+const
 changes nothing—so 
𝑒
(
𝜇
)
=
∂
∂
𝑥
𝜇
e
(μ)
	​

=
∂x
μ
∂
	​

 is automatically a Killing vector field!

Why this is super useful (Section 4.3.2):
Every symmetry (Killing vector 
𝜉
ξ
) gives a conserved quantity 
𝑔
(
𝜉
,
𝑢
)
=
const
g(ξ,u)=const
 along every geodesic (as proved in Eqs. 4.58–4.62). This is General Relativity's version of Noether's Theorem:

Schwarzschild doesn't depend on 
𝑡
t
 (time-translation symmetry) 
⟹
𝜉
(
0
)
=
∂
∂
𝑡
⟹ξ
(0)
	​

=
∂t
∂
	​

 is a Killing vector 
⟹
⟹
 Energy 
𝑒
e
 is conserved.

Schwarzschild doesn't depend on 
𝜙
ϕ
 (rotational symmetry around the 
𝑧
z
-axis) 
⟹
𝜉
(
3
)
=
∂
∂
𝜙
⟹ξ
(3)
	​

=
∂ϕ
∂
	​

 is a Killing vector 
⟹
⟹
 Angular momentum 
𝑙
l
 is conserved (and the other two rotational Killing vectors 
𝜉
(
1
)
,
𝜉
(
2
)
ξ
(1)
	​

,ξ
(2)
	​

 guarantee the orbit stays in a single plane!).

Without Killing vectors, solving the 4 coupled second-order geodesic equations (4.53)–(4.56) would be hopeless; Killing vectors immediately integrate two of them for free!

---

### User

im a bit confused as to how one apply the geodesic equation (symmetric part) to drond/drond t ?

---

### Model

(Quick terminology note: 
∇
(
𝜇
𝜉
𝜈
)
=
0
∇
(μ
	​

ξ
ν)
	​

=0
 is the Killing equation—Eq. 4.57—not the geodesic equation!)

Let's apply the Killing equation 
∇
(
𝜇
𝜉
𝜈
)
=
0
∇
(μ
	​

ξ
ν)
	​

=0
 directly to 
𝜉
(
0
)
=
∂
∂
𝑡
=
𝑒
(
0
)
ξ
(0)
	​

=
∂t
∂
	​

=e
(0)
	​

 in the Schwarzschild metric. You can do it in two ways: the fast coordinate formula (Appendix B.3) or by plugging in the 
Γ
Γ
's directly (which lets you watch the symmetric part cancel!).

Method 1: Fast Coordinate Formula (Eq. B.12, p. 310)

When you expand 
∇
𝜇
𝜉
𝜈
+
∇
𝜈
𝜉
𝜇
=
0
∇
μ
	​

ξ
ν
	​

+∇
ν
	​

ξ
μ
	​

=0
 in coordinates (using 
𝜉
𝜈
=
𝑔
𝜈
𝜅
𝜉
𝜅
ξ
ν
	​

=g
νκ
	​

ξ
κ
 and the Christoffel formula), it always simplifies to Eq. (B.12):

𝜉
𝜅
∂
𝜅
𝑔
𝜇
𝜈
+
𝑔
𝜅
𝜈
∂
𝜇
𝜉
𝜅
+
𝑔
𝜇
𝜅
∂
𝜈
𝜉
𝜅
=
0
ξ
κ
∂
κ
	​

g
μν
	​

+g
κν
	​

∂
μ
	​

ξ
κ
+g
μκ
	​

∂
ν
	​

ξ
κ
=0

Now plug in 
𝜉
(
0
)
=
∂
∂
𝑡
ξ
(0)
	​

=
∂t
∂
	​

. In 
(
𝑡
,
𝑟
,
𝜃
,
𝜙
)
(t,r,θ,ϕ)
 coordinates, its components are constants:

𝜉
𝜅
=
(
1
,
0
,
0
,
0
)
=
𝛿
0
𝜅
ξ
κ
=(1,0,0,0)=δ
0
κ
	​


Since 
𝜉
𝜅
ξ
κ
 are constants (
1
,
0
,
0
,
0
1,0,0,0
), 
∂
𝜇
𝜉
𝜅
=
0
∂
μ
	​

ξ
κ
=0
 and 
∂
𝜈
𝜉
𝜅
=
0
∂
ν
	​

ξ
κ
=0
, so the last two terms vanish.

The first term only picks up 
𝜅
=
0
κ=0
: 
𝜉
0
∂
0
𝑔
𝜇
𝜈
=
∂
𝑔
𝜇
𝜈
∂
𝑡
ξ
0
∂
0
	​

g
μν
	​

=
∂t
∂g
μν
	​

	​

.

So the Killing equation for 
∂
∂
𝑡
∂t
∂
	​

 reduces to:

∂
𝑔
𝜇
𝜈
∂
𝑡
=
0
∂t
∂g
μν
	​

	​

=0

Because none of the Schwarzschild metric components (Eq. 4.40) depend on 
𝑡
t
, this is automatically satisfied!

Method 2: Explicit Check with 
∇
(
𝜇
𝜉
𝜈
)
=
0
∇
(μ
	​

ξ
ν)
	​

=0
 and 
Γ
Γ
's (Watching the Cancellation!)

If you want to see 
∇
𝜇
𝜉
𝜈
+
∇
𝜈
𝜉
𝜇
=
0
∇
μ
	​

ξ
ν
	​

+∇
ν
	​

ξ
μ
	​

=0
 work directly with the Christoffel symbols (Eqs. 4.48–4.52):

Lower the index on 
𝜉
𝛼
=
(
1
,
0
,
0
,
0
)
ξ
α
=(1,0,0,0)
:

𝜉
𝜈
=
𝑔
𝜈
𝛼
𝜉
𝛼
=
𝑔
𝜈
0
⟹
𝜉
0
=
−
(
1
−
𝑅
𝑆
𝑟
)
,
𝜉
1
=
𝜉
2
=
𝜉
3
=
0
ξ
ν
	​

=g
να
	​

ξ
α
=g
ν0
	​

⟹ξ
0
	​

=−(1−
r
R
S
	​

	​

),ξ
1
	​

=ξ
2
	​

=ξ
3
	​

=0

Compute 
∇
𝜇
𝜉
𝜈
=
∂
𝜇
𝜉
𝜈
−
Γ
𝜆
𝜇
𝜈
𝜉
𝜆
=
∂
𝜇
𝜉
𝜈
−
Γ
0
𝜇
𝜈
𝜉
0
∇
μ
	​

ξ
ν
	​

=∂
μ
	​

ξ
ν
	​

−Γ
λ
μν
	​

ξ
λ
	​

=∂
μ
	​

ξ
ν
	​

−Γ
0
μν
	​

ξ
0
	​

:
Remember from Eq. (4.48) that the only non-zero 
Γ
0
𝜇
𝜈
Γ
0
μν
	​

 is 
Γ
0
01
=
Γ
0
10
=
𝑅
𝑆
2
𝑟
(
𝑟
−
𝑅
𝑆
)
Γ
0
01
	​

=Γ
0
10
	​

=
2r(r−R
S
	​

)
R
S
	​

	​

.

For 
(
𝜇
,
𝜈
)
=
(
0
,
1
)
(μ,ν)=(0,1)
:

∇
0
𝜉
1
=
∂
0
𝜉
1
⏟
0
−
Γ
0
01
𝜉
0
=
−
𝑅
𝑆
2
𝑟
(
𝑟
−
𝑅
𝑆
)
(
−
𝑟
−
𝑅
𝑆
𝑟
)
=
+
𝑅
𝑆
2
𝑟
2
∇
0
	​

ξ
1
	​

=
0
∂
0
	​

ξ
1
	​

	​

	​

−Γ
0
01
	​

ξ
0
	​

=−
2r(r−R
S
	​

)
R
S
	​

	​

(−
r
r−R
S
	​

	​

)=+
2r
2
R
S
	​

	​


For 
(
𝜇
,
𝜈
)
=
(
1
,
0
)
(μ,ν)=(1,0)
:

∇
1
𝜉
0
=
∂
𝑟
(
−
1
+
𝑅
𝑆
𝑟
)
−
Γ
0
10
𝜉
0
=
−
𝑅
𝑆
𝑟
2
+
𝑅
𝑆
2
𝑟
2
=
−
𝑅
𝑆
2
𝑟
2
∇
1
	​

ξ
0
	​

=∂
r
	​

(−1+
r
R
S
	​

	​

)−Γ
0
10
	​

ξ
0
	​

=−
r
2
R
S
	​

	​

+
2r
2
R
S
	​

	​

=−
2r
2
R
S
	​

	​


For all other pairs 
(
𝜇
,
𝜈
)
(μ,ν)
: 
∂
𝜇
𝜉
𝜈
=
0
∂
μ
	​

ξ
ν
	​

=0
 and 
Γ
0
𝜇
𝜈
=
0
Γ
0
μν
	​

=0
, so 
∇
𝜇
𝜉
𝜈
=
0
∇
μ
	​

ξ
ν
	​

=0
.

Take the symmetric part 
∇
(
𝜇
𝜉
𝜈
)
=
1
2
(
∇
𝜇
𝜉
𝜈
+
∇
𝜈
𝜉
𝜇
)
∇
(μ
	​

ξ
ν)
	​

=
2
1
	​

(∇
μ
	​

ξ
ν
	​

+∇
ν
	​

ξ
μ
	​

)
:
Notice 
∇
0
𝜉
1
∇
0
	​

ξ
1
	​

 and 
∇
1
𝜉
0
∇
1
	​

ξ
0
	​

 are not zero individually, they are equal and opposite! So their symmetric combination vanishes:

∇
(
0
𝜉
1
)
=
1
2
(
+
𝑅
𝑆
2
𝑟
2
−
𝑅
𝑆
2
𝑟
2
)
=
0
∇
(0
	​

ξ
1)
	​

=
2
1
	​

(+
2r
2
R
S
	​

	​

−
2r
2
R
S
	​

	​

)=0

Hence 
∇
(
𝜇
𝜉
𝜈
)
=
0
∇
(μ
	​

ξ
ν)
	​

=0
 for all 
𝜇
,
𝜈
μ,ν
.

How this gives the conserved quantity 
𝑒
e
 (Eq. 4.66)

Once 
𝜉
(
0
)
=
∂
∂
𝑡
ξ
(0)
	​

=
∂t
∂
	​

 satisfies 
∇
(
𝜇
𝜉
𝜈
)
=
0
∇
(μ
	​

ξ
ν)
	​

=0
, the theorem in Eqs. (4.58)–(4.62) guarantees that along any geodesic with tangent 
𝑢
𝜈
=
d
𝑥
𝜈
d
𝜆
u
ν
=
dλ
dx
ν
	​

, the inner product 
𝑔
(
𝜉
(
0
)
,
𝑢
)
g(ξ
(0)
	​

,u)
 is conserved:

𝑔
(
𝜉
(
0
)
,
𝑢
)
=
𝑔
𝜇
𝜈
𝜉
(
0
)
𝜇
𝑢
𝜈
=
𝑔
00
(
1
)
𝑢
0
=
−
(
1
−
𝑅
𝑆
𝑟
)
d
𝑡
d
𝜆
=
const
g(ξ
(0)
	​

,u)=g
μν
	​

ξ
(0)
μ
	​

u
ν
=g
00
	​

(1)u
0
=−(1−
r
R
S
	​

	​

)
dλ
dt
	​

=const

Defining 
𝑒
≡
−
𝑔
(
𝜉
(
0
)
,
𝑢
)
e≡−g(ξ
(0)
	​

,u)
 gives Eq. (4.66):

𝑒
=
(
1
−
𝑅
𝑆
𝑟
)
d
𝑡
d
𝜆
e=(1−
r
R
S
	​

	​

)
dλ
dt
	​

---

### User

I dont get the argument after 4.68

---

### Model

You are right to be confused—the wording right after Eq. (4.68) in the notes is a bit sloppy! Saying "Eq. (4.68) must be satisfied for any value of 
𝜙
ϕ
" doesn't really make sense at a single initial instant 
𝜆
𝑖
λ
i
	​

 (where 
𝜙
(
𝜆
𝑖
)
ϕ(λ
i
	​

)
 has just one value), and if 
𝜃
𝑖
≠
𝜋
/
2
θ
i
	​


=π/2
 (with 
𝑙
≠
0
l

=0
), 
𝑔
(
𝜉
(
1
)
,
𝑢
)
g(ξ
(1)
	​

,u)
 and 
𝑔
(
𝜉
(
2
)
,
𝑢
)
g(ξ
(2)
	​

,u)
 are not zero anyway!

Here is what is actually going on, cleanly and without any handwaving:

1. What the two Killing products actually equal

Using the metric 
𝑔
𝜃
𝜃
=
𝑟
2
g
θθ
	​

=r
2
 and 
𝑔
𝜙
𝜙
=
𝑟
2
sin
⁡
2
𝜃
g
ϕϕ
	​

=r
2
sin
2
θ
 with 
𝜉
(
1
)
,
𝜉
(
2
)
ξ
(1)
	​

,ξ
(2)
	​

 from Eqs. (4.63)–(4.64):

𝑔
(
𝜉
(
1
)
,
𝑢
)
=
𝑟
2
sin
⁡
𝜙
d
𝜃
d
𝜆
+
𝑟
2
sin
⁡
𝜃
cos
⁡
𝜃
cos
⁡
𝜙
d
𝜙
d
𝜆
g(ξ
(1)
	​

,u)=r
2
sinϕ
dλ
dθ
	​

+r
2
sinθcosθcosϕ
dλ
dϕ
	​



𝑔
(
𝜉
(
2
)
,
𝑢
)
=
𝑟
2
cos
⁡
𝜙
d
𝜃
d
𝜆
−
𝑟
2
sin
⁡
𝜃
cos
⁡
𝜃
sin
⁡
𝜙
d
𝜙
d
𝜆
g(ξ
(2)
	​

,u)=r
2
cosϕ
dλ
dθ
	​

−r
2
sinθcosθsinϕ
dλ
dϕ
	​


(Taking 
cos
⁡
𝜙
⋅
𝑔
(
𝜉
(
2
)
,
𝑢
)
+
sin
⁡
𝜙
⋅
𝑔
(
𝜉
(
1
)
,
𝑢
)
cosϕ⋅g(ξ
(2)
	​

,u)+sinϕ⋅g(ξ
(1)
	​

,u)
 cancels the 
d
𝜙
d
𝜆
dλ
dϕ
	​

 terms and gives Eq. 4.68.)

2. The clean proof that motion happens in the plane 
𝜃
=
𝜋
/
2
θ=π/2

Step 1 — Rotate your coordinates at the start (
𝜆
=
𝜆
𝑖
λ=λ
i
	​

):
Because the Schwarzschild metric is spherically symmetric, you are free to orient your 
(
𝑥
,
𝑦
,
𝑧
)
(x,y,z)
 axes however you want. Choose the axes so that at the initial moment 
𝜆
𝑖
λ
i
	​

, the particle's position and velocity both lie in the equatorial plane:

𝜃
(
𝜆
𝑖
)
=
𝜋
2
and
d
𝜃
d
𝜆
(
𝜆
𝑖
)
=
0
θ(λ
i
	​

)=
2
π
	​

and
dλ
dθ
	​

(λ
i
	​

)=0

Step 2 — Evaluate the two conserved quantities at 
𝜆
𝑖
λ
i
	​

:
Plug 
𝜃
𝑖
=
𝜋
/
2
θ
i
	​

=π/2
 (so 
cos
⁡
𝜃
𝑖
=
0
cosθ
i
	​

=0
) and 
d
𝜃
d
𝜆
(
𝜆
𝑖
)
=
0
dλ
dθ
	​

(λ
i
	​

)=0
 directly into the two equations above:

𝑔
(
𝜉
(
1
)
,
𝑢
)
∣
𝜆
𝑖
=
0
+
0
=
0
,
𝑔
(
𝜉
(
2
)
,
𝑢
)
∣
𝜆
𝑖
=
0
−
0
=
0
g(ξ
(1)
	​

,u)
	​

λ
i
	​

	​

=0+0=0,g(ξ
(2)
	​

,u)
	​

λ
i
	​

	​

=0−0=0

(Notice you don't need "for any 
𝜙
ϕ
" at all—they vanish for whatever 
𝜙
(
𝜆
𝑖
)
ϕ(λ
i
	​

)
 happens to be!)

Step 3 — Conservation keeps the particle in the plane forever:
Since 
𝜉
(
1
)
ξ
(1)
	​

 and 
𝜉
(
2
)
ξ
(2)
	​

 are Killing vectors, 
𝑔
(
𝜉
(
1
)
,
𝑢
)
g(ξ
(1)
	​

,u)
 and 
𝑔
(
𝜉
(
2
)
,
𝑢
)
g(ξ
(2)
	​

,u)
 are conserved along the geodesic, so they remain 
0
0
 for all 
𝜆
∈
𝑅
λ∈R
.
Plugging 
𝑔
(
𝜉
(
1
)
,
𝑢
)
=
𝑔
(
𝜉
(
2
)
,
𝑢
)
=
0
g(ξ
(1)
	​

,u)=g(ξ
(2)
	​

,u)=0
 back into Eq. (4.68) then forces:

∀
𝜆
∈
𝑅
,
d
𝜃
d
𝜆
=
0
⟹
𝜃
(
𝜆
)
=
𝜋
2
 everywhere!
∀λ∈R,
dλ
dθ
	​

=0⟹θ(λ)=
2
π
	​

 everywhere!

3. Why the author added "only possible for 
𝜃
𝑖
=
𝜋
/
2
θ
i
	​

=π/2
"

If you tried to keep 
𝜃
(
𝜆
)
=
𝜃
𝑖
≠
𝜋
/
2
θ(λ)=θ
i
	​


=π/2
 constant (e.g., orbiting along a latitude circle like the Tropic of Cancer instead of the equator), Eq. (4.55) would say:

d
2
𝜃
d
𝜆
2
=
sin
⁡
𝜃
𝑖
cos
⁡
𝜃
𝑖
(
d
𝜙
d
𝜆
)
2
≠
0
dλ
2
d
2
θ
	​

=sinθ
i
	​

cosθ
i
	​

(
dλ
dϕ
	​

)
2

=0

(as long as 
𝑙
≠
0
l

=0
). Gravity pulls toward the centre, so any orbit lies in a great-circle plane passing through the centre—never a non-equatorial latitude cone 
𝜃
𝑖
≠
𝜋
/
2
θ
i
	​


=π/2
. That's why 
𝜃
𝑖
θ
i
	​

 has to be 
𝜋
/
2
π/2
 (which we can always arrange by rotating our coordinate axes).

---

### User

im so confused about where 4.75 is coming from ?

---

### Model

The notes skip the 3 lines of algebra between the last sentence of p. 179 ("Besides, using 
𝑔
(
𝑢
,
𝑢
)
=
𝜀
g(u,u)=ε
 gives:") and Eq. (4.75). Here is the exact step-by-step derivation:

Step 1: Write 
𝑔
(
𝑢
,
𝑢
)
=
𝜀
g(u,u)=ε
 in the equatorial plane (
𝜃
=
𝜋
/
2
θ=π/2
)

Since the motion is in the plane 
𝜃
=
𝜋
/
2
θ=π/2
, we have 
d
𝜃
d
𝜆
=
0
dλ
dθ
	​

=0
 and 
sin
⁡
2
𝜃
=
1
sin
2
θ=1
. Plugging 
𝑢
𝜇
=
d
𝑥
𝜇
d
𝜆
u
μ
=
dλ
dx
μ
	​

 into the Schwarzschild metric (4.42):

−
(
1
−
𝑅
𝑆
𝑟
)
(
d
𝑡
d
𝜆
)
2
+
(
1
−
𝑅
𝑆
𝑟
)
−
1
(
d
𝑟
d
𝜆
)
2
+
𝑟
2
(
d
𝜙
d
𝜆
)
2
=
𝜀
−(1−
r
R
S
	​

	​

)(
dλ
dt
	​

)
2
+(1−
r
R
S
	​

	​

)
−1
(
dλ
dr
	​

)
2
+r
2
(
dλ
dϕ
	​

)
2
=ε

(Remember 
𝜀
=
−
1
ε=−1
 for massive particles with 
𝜆
=
𝜏
λ=τ
, and 
𝜀
=
0
ε=0
 for photons.)

Step 2: Substitute the conserved quantities 
𝑒
e
 and 
𝑙
l
 (Eqs. 4.70–4.71)

From Eqs. (4.70) and (4.71):

d
𝑡
d
𝜆
=
(
1
−
𝑅
𝑆
𝑟
)
−
1
𝑒
,
d
𝜙
d
𝜆
=
𝑙
𝑟
2
dλ
dt
	​

=(1−
r
R
S
	​

	​

)
−1
e,
dλ
dϕ
	​

=
r
2
l
	​


Plug both into Step 1:

−
(
1
−
𝑅
𝑆
𝑟
)
−
1
𝑒
2
+
(
1
−
𝑅
𝑆
𝑟
)
−
1
(
d
𝑟
d
𝜆
)
2
+
𝑙
2
𝑟
2
=
𝜀
−(1−
r
R
S
	​

	​

)
−1
e
2
+(1−
r
R
S
	​

	​

)
−1
(
dλ
dr
	​

)
2
+
r
2
l
2
	​

=ε

Step 3: Multiply through by 
1
2
(
1
−
𝑅
𝑆
𝑟
)
2
1
	​

(1−
r
R
S
	​

	​

)

This clears the fraction in front of 
(
d
𝑟
d
𝜆
)
2
(
dλ
dr
	​

)
2
:

−
𝑒
2
2
+
1
2
(
d
𝑟
d
𝜆
)
2
+
𝑙
2
2
𝑟
2
(
1
−
𝑅
𝑆
𝑟
)
=
𝜀
2
(
1
−
𝑅
𝑆
𝑟
)
−
2
e
2
	​

+
2
1
	​

(
dλ
dr
	​

)
2
+
2r
2
l
2
	​

(1−
r
R
S
	​

	​

)=
2
ε
	​

(1−
r
R
S
	​

	​

)

Step 4: Expand and group constants vs. 
𝑟
r
-terms

Expand the parentheses:

−
𝑒
2
2
+
1
2
(
d
𝑟
d
𝜆
)
2
+
𝑙
2
2
𝑟
2
−
𝑅
𝑆
𝑙
2
2
𝑟
3
=
𝜀
2
−
𝜀
𝑅
𝑆
2
𝑟
−
2
e
2
	​

+
2
1
	​

(
dλ
dr
	​

)
2
+
2r
2
l
2
	​

−
2r
3
R
S
	​

l
2
	​

=
2
ε
	​

−ε
2r
R
S
	​

	​


Now move 
−
𝑒
2
2
−
2
e
2
	​

 to the right-hand side and 
−
𝜀
𝑅
𝑆
2
𝑟
−ε
2r
R
S
	​

	​

 to the left-hand side:

𝑒
2
+
𝜀
2
⏟
≡
𝐸
=
1
2
(
d
𝑟
d
𝜆
)
2
+
𝜀
𝑅
𝑆
2
𝑟
+
𝑙
2
2
𝑟
2
−
𝑅
𝑆
𝑙
2
2
𝑟
3
⏟
=
𝑉
eff
(
𝑟
)
≡E
2
e
2
+ε
	​

	​

	​

=
2
1
	​

(
dλ
dr
	​

)
2
+
=V
eff
	​

(r)
ε
2r
R
S
	​

	​

+
2r
2
l
2
	​

−
2r
3
R
S
	​

l
2
	​

	​

	​


And that is Eq. (4.75) and Eq. (4.76)!

(Quick sanity check: for a massive particle 
𝜀
=
−
1
ε=−1
, using 
𝑅
𝑆
=
2
𝐺
𝑀
R
S
	​

=2GM
, the first term of 
𝑉
eff
V
eff
	​

 is 
−
𝑅
𝑆
2
𝑟
=
−
𝐺
𝑀
𝑟
−
2r
R
S
	​

	​

=−
r
GM
	​

—the exact Newtonian gravitational potential! And 
𝐸
=
𝑒
2
−
1
2
E=
2
e
2
−1
	​

 plays the role of the Newtonian total energy per unit mass: if the particle starts at rest at 
𝑟
=
∞
r=∞
, 
𝑒
=
1
e=1
 so 
𝐸
=
0
E=0
.)

---

### User

how does one know that the potential in cas l < Rssqrt(3) is monotonously increasing with r
how does one know this movement happens along horizontal lines at epsilon = cste, with epsilon >= V_eff

---

### Model

Both facts come straight from basic calculus and the master equation (4.75). Let's look at each one:

1. Why is 
𝑉
eff
(
𝑟
)
V
eff
	​

(r)
 monotonically increasing when 
𝑙
<
𝑅
𝑆
3
l<R
S
	​

3
	​

?

Take the derivative of 
𝑉
eff
(
𝑟
^
)
V
eff
	​

(
r
^
)
 from Eq. (4.79) (where 
𝑟
^
=
𝑟
/
𝑅
𝑆
r
^
=r/R
S
	​

 and 
𝜇
=
𝑙
/
𝑅
𝑆
μ=l/R
S
	​

):

𝑉
eff
(
𝑟
^
)
=
−
1
2
𝑟
^
+
𝜇
2
2
𝑟
^
2
−
𝜇
2
2
𝑟
^
3
V
eff
	​

(
r
^
)=−
2
r
^
1
	​

+
2
r
^
2
μ
2
	​

−
2
r
^
3
μ
2
	​


Differentiating with respect to 
𝑟
^
r
^
:

∂
𝑉
eff
∂
𝑟
^
=
1
2
𝑟
^
2
−
𝜇
2
𝑟
^
3
+
3
𝜇
2
2
𝑟
^
4
=
𝑟
^
2
−
2
𝜇
2
𝑟
^
+
3
𝜇
2
2
𝑟
^
4
∂
r
^
∂V
eff
	​

	​

=
2
r
^
2
1
	​

−
r
^
3
μ
2
	​

+
2
r
^
4
3μ
2
	​

=
2
r
^
4
r
^
2
−2μ
2
r
^
+3μ
2
	​


Now check the sign of this derivative:

The denominator 
2
𝑟
^
4
2
r
^
4
 is always strictly positive (for 
𝑟
>
0
r>0
).

The numerator 
𝑟
^
2
−
2
𝜇
2
𝑟
^
+
3
𝜇
2
r
^
2
−2μ
2
r
^
+3μ
2
 is an upward-opening quadratic in 
𝑟
^
r
^
. Its discriminant (Eq. 4.81) is:

Δ
=
4
𝜇
2
(
𝜇
2
−
3
)
Δ=4μ
2
(μ
2
−3)

When 
𝑙
<
𝑅
𝑆
3
l<R
S
	​

3
	​

, we have 
𝜇
2
<
3
μ
2
<3
, so 
Δ
<
0
Δ<0
 (and if 
𝜇
=
0
μ=0
, the numerator is just 
𝑟
^
2
>
0
r
^
2
>0
).

You can even see it directly by completing the square:

𝑟
^
2
−
2
𝜇
2
𝑟
^
+
3
𝜇
2
=
(
𝑟
^
−
𝜇
2
)
2
+
𝜇
2
(
3
−
𝜇
2
)
>
0
r
^
2
−2μ
2
r
^
+3μ
2
=(
r
^
−μ
2
)
2
+μ
2
(3−μ
2
)>0

Since the derivative 
∂
𝑉
eff
∂
𝑟
^
>
0
∂
r
^
∂V
eff
	​

	​

>0
 for all 
𝑟
>
0
r>0
, 
𝑉
eff
(
𝑟
)
V
eff
	​

(r)
 is strictly increasing everywhere! (It climbs monotonically from 
−
∞
−∞
 as 
𝑟
→
0
r→0
 up to 
0
0
 as 
𝑟
→
+
∞
r→+∞
.)

2. Why does the motion happen along horizontal lines 
𝐸
=
cst
E=cst
 with 
𝐸
≥
𝑉
eff
E≥V
eff
	​

?

Look at the Master Equation (4.75) (note it is a calligraphic 
𝐸
E
, not 
𝜀
ε
):

𝐸
≡
𝑒
2
+
𝜀
2
=
1
2
(
d
𝑟
d
𝜆
)
2
+
𝑉
eff
(
𝑟
)
E≡
2
e
2
+ε
	​

=
2
1
	​

(
dλ
dr
	​

)
2
+V
eff
	​

(r)

Why a horizontal line 
𝐸
=
cst
E=cst
?

𝐸
=
𝑒
2
+
𝜀
2
E=
2
e
2
+ε
	​

 is made purely of constants: 
𝜀
=
−
1
ε=−1
 is fixed, and 
𝑒
e
 is conserved along the geodesic (from the 
∂
𝑡
∂
t
	​

 Killing vector).
So as the particle moves and 
𝑟
(
𝜏
)
r(τ)
 changes, 
𝐸
E
 never changes. On a plot of energy (vertical axis) vs. 
𝑟
/
𝑅
𝑆
r/R
S
	​

 (horizontal axis), a constant 
𝐸
E
 is literally a horizontal line (just like drawing total energy 
𝐸
=
cst
E=cst
 on a 1D potential plot in classical mechanics).

Why 
𝐸
≥
𝑉
eff
(
𝑟
(
𝜆
)
)
E≥V
eff
	​

(r(λ))
?
Rearrange Eq. (4.75):

𝐸
−
𝑉
eff
(
𝑟
)
=
1
2
(
d
𝑟
d
𝜆
)
2
E−V
eff
	​

(r)=
2
1
	​

(
dλ
dr
	​

)
2

Since 
𝑟
r
 and 
𝜆
λ
 are real numbers, the square 
(
d
𝑟
d
𝜆
)
2
(
dλ
dr
	​

)
2
 can never be negative:

1
2
(
d
𝑟
d
𝜆
)
2
≥
0
⟹
𝐸
≥
𝑉
eff
(
𝑟
(
𝜆
)
)
2
1
	​

(
dλ
dr
	​

)
2
≥0⟹E≥V
eff
	​

(r(λ))

Physically, the particle can only be at radii where the horizontal line 
𝐸
E
 is above (or touching) the 
𝑉
eff
(
𝑟
)
V
eff
	​

(r)
 curve. Wherever 
𝐸
=
𝑉
eff
(
𝑟
)
E=V
eff
	​

(r)
, we have 
d
𝑟
d
𝜆
=
0
dλ
dr
	​

=0
 (a turning point, like the right edge of the red 
𝐸
<
0
E<0
 line in Fig. 4.4, where the particle stops moving outward and plunges inward).

---

### User

for 1, cant I just say, it doesnt change sign bcs no real roots, and at 0 its obviously positive, so it stays positive ?

cause solely from delta < 0 I dont see why

its terrible, those are basics that I kinda forgot

---

### Model

Don't beat yourself up at all—that kind of quick algebra check is so easy to get rusty on when you're buried in tensors and curved spacetime!

And yes, your reasoning is 100% spot-on and completely rigorous:

The numerator 
𝑃
(
𝑟
^
)
=
𝑟
^
2
−
2
𝜇
2
𝑟
^
+
3
𝜇
2
P(
r
^
)=
r
^
2
−2μ
2
r
^
+3μ
2
 is a continuous function.

Since 
Δ
<
0
Δ<0
, 
𝑃
(
𝑟
^
)
P(
r
^
)
 has no real roots—it never crosses zero, so it cannot change sign anywhere.

Because it has the same sign everywhere, you just plug in any single point to see which sign it is:

At 
𝑟
^
=
0
r
^
=0
: 
𝑃
(
0
)
=
3
𝜇
2
>
0
P(0)=3μ
2
>0
 (for 
𝜇
≠
0
μ

=0
).

(Or as 
𝑟
^
→
+
∞
r
^
→+∞
, the 
+
𝑟
^
2
+
r
^
2
 term dominates, so 
𝑃
(
𝑟
^
)
→
+
∞
>
0
P(
r
^
)→+∞>0
, which even works if 
𝜇
=
0
μ=0
.)

Therefore 
𝑃
(
𝑟
^
)
>
0
P(
r
^
)>0
 for all 
𝑟
^
>
0
r
^
>0
, and since the denominator 
2
𝑟
^
4
>
0
2
r
^
4
>0
, the derivative is positive everywhere.

(In case you were wondering why 
Δ
<
0
Δ<0
 alone implied it earlier: for any quadratic 
𝑎
𝑥
2
+
𝑏
𝑥
+
𝑐
ax
2
+bx+c
 with 
Δ
<
0
Δ<0
, the parabola never crosses the 
𝑥
x
-axis so it always has the sign of 
𝑎
a
—here 
𝑎
=
+
1
>
0
a=+1>0
. Checking a single point like 
0
0
 or 
+
∞
+∞
 is the exact reason why that rule is true!)

---

### User

and the fact that Ve_ff < 0 ,

---

### Model

There are two super clean ways to see why 
𝑉
eff
(
𝑟
)
<
0
V
eff
	​

(r)<0
 for all 
𝑟
>
0
r>0
 when 
𝑙
<
𝑅
𝑆
3
l<R
S
	​

3
	​

:

Way 1: Using what we just proved (Fastest!)

We just showed that 
𝑉
eff
(
𝑟
)
V
eff
	​

(r)
 is strictly increasing for all 
𝑟
>
0
r>0
.

Look at Eq. (4.79) as 
𝑟
^
→
+
∞
r
^
→+∞
:

lim
⁡
𝑟
^
→
+
∞
𝑉
eff
(
𝑟
^
)
=
lim
⁡
𝑟
^
→
+
∞
(
−
1
2
𝑟
^
+
𝜇
2
2
𝑟
^
2
−
𝜇
2
2
𝑟
^
3
)
=
0
r
^
→+∞
lim
	​

V
eff
	​

(
r
^
)=
r
^
→+∞
lim
	​

(−
2
r
^
1
	​

+
2
r
^
2
μ
2
	​

−
2
r
^
3
μ
2
	​

)=0

Since 
𝑉
eff
V
eff
	​

 is always going up and only reaches 
0
0
 at 
+
∞
+∞
, it must sit strictly below 
0
0
 at every finite 
𝑟
>
0
r>0
:

𝑉
eff
(
𝑟
)
<
0
∀
𝑟
>
0
V
eff
	​

(r)<0∀r>0

Way 2: Direct algebra (which also explains the 
𝑙
>
2
𝑅
𝑆
l>2R
S
	​

 rule on p. 184!)

Factor 
−
1
2
𝑟
^
3
−
2
r
^
3
1
	​

 out of Eq. (4.79):

𝑉
eff
(
𝑟
^
)
=
−
1
2
𝑟
^
3
(
𝑟
^
2
−
𝜇
2
𝑟
^
+
𝜇
2
)
V
eff
	​

(
r
^
)=−
2
r
^
3
1
	​

(
r
^
2
−μ
2
r
^
+μ
2
)

Check the quadratic inside the parentheses:

Its discriminant is 
Δ
=
𝜇
4
−
4
𝜇
2
=
𝜇
2
(
𝜇
2
−
4
)
Δ=μ
4
−4μ
2
=μ
2
(μ
2
−4)
.

Here 
𝜇
<
3
μ<
3
	​

, so 
𝜇
2
<
3
<
4
⟹
Δ
<
0
μ
2
<3<4⟹Δ<0
.

Using your exact same trick (no real roots + positive at 
+
∞
+∞
) 
⟹
𝑟
^
2
−
𝜇
2
𝑟
^
+
𝜇
2
>
0
⟹
r
^
2
−μ
2
r
^
+μ
2
>0
 everywhere!

Multiplying by 
−
1
2
𝑟
^
3
<
0
−
2
r
^
3
1
	​

<0
 forces 
𝑉
eff
(
𝑟
^
)
<
0
V
eff
	​

(
r
^
)<0
 everywhere!

(Bonus insight: notice from 
Δ
=
𝜇
2
(
𝜇
2
−
4
)
Δ=μ
2
(μ
2
−4)
 that 
𝑉
eff
V
eff
	​

 can ONLY touch or rise above 
0
0
 when 
𝜇
>
2
μ>2
, i.e. 
𝑙
>
2
𝑅
𝑆
l>2R
S
	​

—which is exactly why p. 184 says "
𝑉
max
⁡
>
0
V
max
	​

>0
 iff 
𝑙
>
2
𝑅
𝑆
l>2R
S
	​

"!)

---

### User

but then why is the sign of EPSILON the decisive cut for bounded and not bounded ? and why do we say right before that the bound orbit from nexton disappeared

---

### Model

Both points come directly from looking at the shape of 
𝑉
eff
(
𝑟
)
V
eff
	​

(r)
 in Fig. 4.3 and Fig. 4.4 (p. 183–184):

1. Why is 
𝐸
=
0
E=0
 the cutoff between "bounded" and "free"?

Remember that 
𝑉
eff
(
𝑟
)
V
eff
	​

(r)
 climbs monotonically from 
−
∞
−∞
 (at 
𝑟
→
0
r→0
) up to 
0
0
 (at 
𝑟
→
+
∞
r→+∞
). Since the particle can only exist where 
𝐸
≥
𝑉
eff
(
𝑟
)
E≥V
eff
	​

(r)
, look at what happens when you draw a horizontal line at height 
𝐸
E
:

If 
𝐸
>
0
E>0
 (above the 
𝑟
r
-axis):
Because 
𝑉
eff
(
𝑟
)
<
0
V
eff
	​

(r)<0
 everywhere, 
𝐸
>
𝑉
eff
(
𝑟
)
E>V
eff
	​

(r)
 is true for all 
𝑟
r
 all the way to 
+
∞
+∞
.
There is no outer barrier: if the particle starts moving outward, nothing ever turns it back, so it escapes to infinity (free / unbounded).

If 
𝐸
<
0
E<0
 (below the 
𝑟
r
-axis, see the red line in Fig. 4.4):
Since 
𝑉
eff
V
eff
	​

 goes from 
−
∞
−∞
 up to 
0
0
, any horizontal line 
𝐸
<
0
E<0
 must intersect the curve at some finite maximum radius 
𝑟
max
⁡
r
max
	​

 where 
𝑉
eff
(
𝑟
max
⁡
)
=
𝐸
V
eff
	​

(r
max
	​

)=E
.
Beyond 
𝑟
max
⁡
r
max
	​

, we would have 
𝐸
<
𝑉
eff
(
𝑟
)
E<V
eff
	​

(r)
, which is forbidden. So 
𝑟
r
 can never exceed 
𝑟
max
⁡
r
max
	​

 (the particle is bounded and cannot escape to infinity).

2. Why did the Newtonian "bound orbits" disappear if 
𝐸
<
0
E<0
 is still "bounded"?

Look at the difference in words and in Fig. 4.3 (dashed blue vs. solid orange curve):

In Newtonian gravity (dashed blue curve):
For any 
𝑙
≠
0
l

=0
, the repulsive 
+
𝑙
2
/
(
2
𝑟
2
)
+l
2
/(2r
2
)
 centrifugal term dominates at small 
𝑟
r
, shooting the potential up to 
+
∞
+∞
 as 
𝑟
→
0
r→0
 and creating a valley (minimum).
So a particle with 
𝐸
<
0
E<0
 gets trapped between an inner wall 
𝑟
peri
r
peri
	​

 and an outer wall 
𝑟
apo
r
apo
	​

—it orbits around the star forever without crashing (a Newtonian bound orbit / ellipse).

In General Relativity with 
𝑙
<
𝑅
𝑆
3
l<R
S
	​

3
	​

 (solid orange curve):
The new attractive 
−
𝑅
𝑆
𝑙
2
/
(
2
𝑟
3
)
−R
S
	​

l
2
/(2r
3
)
 term completely wipes out the inner centrifugal wall and pulls 
𝑉
eff
V
eff
	​

 down to 
−
∞
−∞
 as 
𝑟
→
0
r→0
.
So for 
𝐸
<
0
E<0
:

The trajectory is still "bounded" (it hits an outer ceiling 
𝑟
max
⁡
r
max
	​

 and cannot escape to 
∞
∞
),

But there is no inner wall (
𝑟
peri
r
peri
	​

) to bounce off of, so the stable "bound orbit" disappears—the particle inevitably plunges all the way onto the central star (as illustrated by the red loop crashing into the orange star in Fig. 4.4)!

---

### User

are you saying newton couldnt explain while stuff crashed onto stars/planets instead of getting stuck in orbit ?

---

### Model

Not quite—Newtonian gravity can explain crashes in two everyday ways:

Head-on collisions (
𝑙
=
0
l=0
): With zero angular momentum, there is no centrifugal barrier at all.

Hitting the physical surface (
𝑟
peri
<
𝑅
⋆
r
peri
	​

<R
⋆
	​

): Real stars and planets aren't point masses! An asteroid or spacecraft with small 
𝑙
≠
0
l

=0
 has a Newtonian turning point 
𝑟
peri
r
peri
	​

, it's just located inside the planet/star (
𝑟
peri
<
𝑅
Earth
r
peri
	​

<R
Earth
	​

), so it smashes into the surface before ever reaching its centrifugal bounce.

What is genuinely new in General Relativity?

The difference shows up when the central object is smaller than 
3
𝑅
𝑆
3R
S
	​

 (i.e. black holes and neutron stars, not normal stars like the Sun whose 
𝑅
𝑆
≃
3
 km
≪
𝑅
⊙
≃
700,000
 km
R
S
	​

≃3 km≪R
⊙
	​

≃700,000 km
):

In Newton's theory (around a point mass):
As long as 
𝑙
>
0
l>0
 (even if 
𝑙
l
 is tiny!), the centrifugal wall goes all the way to 
+
∞
+∞
 as 
𝑟
→
0
r→0
. So in principle, you can always have a stable orbit arbitrarily close to a point mass, and a particle with 
𝑙
>
0
l>0
 can never reach 
𝑟
=
0
r=0
.

In General Relativity (around a black hole/compact star):
Because of the 
−
𝑅
𝑆
𝑙
2
/
(
2
𝑟
3
)
−R
S
	​

l
2
/(2r
3
)
 term:

If 
𝑙
<
𝑅
𝑆
3
l<R
S
	​

3
	​

, the centrifugal barrier vanishes completely—there is no radius where it can stop falling, even though 
𝑙
≠
0
l

=0
.

Even if 
𝑙
>
𝑅
𝑆
3
l>R
S
	​

3
	​

, no stable circular orbit can exist closer than the ISCO (
𝑟
ISCO
=
3
𝑅
𝑆
r
ISCO
	​

=3R
S
	​

), and the potential barrier has only a finite height 
𝑉
max
⁡
V
max
	​

—so a particle with 
𝐸
>
𝑉
max
⁡
E>V
max
	​

 still plunges right over the top instead of bouncing!

Real-world astrophysics: This is why gas swirling in an accretion disk around a black hole can only orbit stably down to 
𝑟
=
3
𝑅
𝑆
r=3R
S
	​

 (the Innermost Stable Circular Orbit)—once it crosses 
3
𝑅
𝑆
3R
S
	​

, no stable orbit exists anymore and it plunges straight into the black hole!

---

### User

how am I to visualise the trajectory of a particle on fig 4.2

---

### Model

Think of Fig. 4.2 as a "rollercoaster track" for a bead rolling back and forth only in the radial direction 
𝑟
r
, while simultaneously revolving around the star with angle 
𝜙
ϕ
.

Here is how to read any trajectory from the potential curve in 3 simple steps:

Step 1: Draw a Horizontal Line at Height 
𝐸
E

Pick the particle's conserved energy 
𝐸
=
𝑒
2
−
1
2
E=
2
e
2
−1
	​

 and draw a horizontal line across the graph at that vertical level.

The Allowed Region: The particle can only exist at radii where the horizontal line is above or touching the curve:

𝐸
≥
𝑉
eff
(
𝑟
)
E≥V
eff
	​

(r)

(Any region where the horizontal line is below the curve is forbidden because 
1
2
(
d
𝑟
/
d
𝜏
)
2
=
𝐸
−
𝑉
eff
<
0
2
1
	​

(dr/dτ)
2
=E−V
eff
	​

<0
).

Step 2: Read the Radial Speed 
d
𝑟
d
𝜏
dτ
dr
	​


The vertical gap between your horizontal line 
𝐸
E
 and the potential curve 
𝑉
eff
(
𝑟
)
V
eff
	​

(r)
 gives the radial kinetic energy:

1
2
(
d
𝑟
d
𝜏
)
2
=
𝐸
−
𝑉
eff
(
𝑟
)
2
1
	​

(
dτ
dr
	​

)
2
=E−V
eff
	​

(r)

Big gap: the particle is moving rapidly in the radial direction (speeding up inward or outward).

Zero gap (where the line hits the curve): 
d
𝑟
d
𝜏
=
0
dτ
dr
	​

=0
. This is a turning point (the particle reverses its radial direction: bounce or apastron).

Step 3: Add the Angular Motion 
d
𝜙
d
𝜏
dτ
dϕ
	​

 (The Orbit Shape)

While 
𝑟
(
𝜏
)
r(τ)
 is moving left or right according to the curve, the particle is always continuously rotating around the centre:

d
𝜙
d
𝜏
=
𝑙
𝑟
2
>
0
dτ
dϕ
	​

=
r
2
l
	​

>0

Notice that as 
𝑟
r
 gets smaller (moving left on the graph), 
d
𝜙
d
𝜏
dτ
dϕ
	​

 grows rapidly like 
1
/
𝑟
2
1/r
2
: it whips around the star faster and faster!

The 4 Concrete Cases (Look at a curve with a "hump", e.g. 
𝑙
/
𝑅
𝑆
=
2.5
l/R
S
	​

=2.5
 or 
3
3
):

Now look at one of the curves that has both a dip (minimum) and a peak (maximum):

Sitting right at the bottom of the valley (
𝑟
=
𝑟
min
⁡
r=r
min
	​

):

𝐸
=
𝑉
eff
(
𝑟
min
⁡
)
E=V
eff
	​

(r
min
	​

)
.

The particle cannot move left or right at all (
d
𝑟
/
d
𝜏
=
0
dr/dτ=0
 forever).

In space: 
𝑟
=
constant
r=constant
 while 
𝜙
ϕ
 increases at a steady rate 
⟹
⟹
 Stable Circular Orbit.

Trapped in the valley (
𝑉
min
⁡
<
𝐸
<
0
V
min
	​

<E<0
):

The horizontal line cuts the curve at two turning points: 
𝑟
peri
r
peri
	​

 (closest) and 
𝑟
apo
r
apo
	​

 (farthest).

The bead oscillates back and forth between 
𝑟
peri
r
peri
	​

 and 
𝑟
apo
r
apo
	​

 while spinning in 
𝜙
ϕ
.

In space: A bound orbit (rosette / advancing precessing ellipse, like Fig. 4.6 bottom right and Fig. 4.7).

Incoming from infinity with moderate energy (
0
<
𝐸
<
𝑉
max
⁡
0<E<V
max
	​

):

The particle comes from the far right (
𝑟
→
∞
r→∞
).

It moves left, speeds up as 
𝑉
eff
V
eff
	​

 drops, slows down as it climbs the outer slope of the peak, and hits the wall at 
𝑟
=
𝑏
r=b
 where 
𝐸
=
𝑉
eff
(
𝑏
)
E=V
eff
	​

(b)
.

It bounces off and goes back to 
𝑟
→
∞
r→∞
.

In space: A hyperbolic-like scattering/deflection (comes in, whips around the star, and flies away, Fig. 4.6 middle right).

Enough energy to clear the peak (
𝐸
>
𝑉
max
⁡
E>V
max
	​

):

The particle comes from the right with enough energy to go over the top of the barrier.

Once it passes 
𝑟
max
⁡
r
max
	​

, the potential drops steeply down to 
−
∞
−∞
!

The gap 
𝐸
−
𝑉
eff
(
𝑟
)
E−V
eff
	​

(r)
 becomes huge, so the particle accelerates violently inward while spinning furiously.

In space: A plunge orbit (spirals directly into the star / black hole horizon, Fig. 4.6 top right). This is purely relativistic and impossible in Newtonian gravity!

---

### User

but first what about a particle with negative EPSILON

---

### Model

For a particle with negative 
𝐸
E
 (
𝐸
<
0
E<0
), the horizontal line on Fig. 4.2 sits below the horizontal axis (
𝑉
eff
=
0
V
eff
	​

=0
).

Because as 
𝑟
→
∞
r→∞
, 
𝑉
eff
(
𝑟
)
→
0
V
eff
	​

(r)→0
, a horizontal line with 
𝐸
<
0
E<0
 can never reach infinity! That means the particle is gravitationally bound (it does not have enough energy to escape).

What happens to it depends entirely on whether the potential has a "valley" (dip) or not:

Case A: If 
𝑙
<
𝑅
𝑆
3
l<R
S
	​

3
	​

 (Orange curve in Fig. 4.2 / Fig. 4.4)

The potential has no minimum and no peak—it just plunges to 
−
∞
−∞
 on the left and climbs to 
0
0
 on the right.

If you draw a horizontal line at 
𝐸
<
0
E<0
 (look at the red line in Fig. 4.4):

The line hits the potential at one single point on the right: this is the maximum distance 
𝑟
max
r
max
	​

 (where 
d
𝑟
d
𝜏
=
0
dτ
dr
	​

=0
).

To the right of 
𝑟
max
r
max
	​

, the region is forbidden.

To the left of 
𝑟
max
r
max
	​

, the potential drops all the way to 
−
∞
−∞
. There is no inner wall to bounce off!

Trajectory in space:
Even if the particle starts by moving outward, it slows down, reaches 
𝑟
max
r
max
	​

, stops radially, turns around, and then falls inward. As 
𝑟
→
0
r→0
, it accelerates and spirals tighter and tighter until it crashes directly into the central star (the red spiral path in Fig. 4.4).

Case B: If 
𝑙
>
𝑅
𝑆
3
l>R
S
	​

3
	​

 (Purple & Brown curves in Fig. 4.2 / Bottom of Fig. 4.6)

Now the potential has a valley with a minimum at 
𝑉
min
⁡
=
𝑉
eff
(
𝑟
min
⁡
)
<
0
V
min
	​

=V
eff
	​

(r
min
	​

)<0
. If you choose 
𝑉
min
⁡
≤
𝐸
<
0
V
min
	​

≤E<0
:

If 
𝐸
=
𝑉
min
⁡
E=V
min
	​

 (at the very bottom of the dip):

The particle is stuck at the single point 
𝑟
=
𝑟
min
⁡
r=r
min
	​

.

d
𝑟
d
𝜏
=
0
dτ
dr
	​

=0
 permanently, but 
d
𝜙
d
𝜏
=
𝑙
𝑟
min
⁡
2
≠
0
dτ
dϕ
	​

=
r
min
2
	​

l
	​


=0
.

Trajectory: A stable circular orbit at constant radius 
𝑟
min
⁡
r
min
	​

.

If 
𝑉
min
⁡
<
𝐸
<
0
V
min
	​

<E<0
 (trapped inside the valley):

Your line intersects the potential at two points: an inner wall 
𝑟
peri
r
peri
	​

 and an outer wall 
𝑟
apo
r
apo
	​

 (look at the blue dashed lines labeled 
𝑟
peri
r
peri
	​

 and 
𝑟
apo
r
apo
	​

 in Fig. 4.6).

The particle is trapped between them: it bounces between 
𝑟
peri
r
peri
	​

 and 
𝑟
apo
r
apo
	​

 back and forth forever.

Trajectory: A bound orbit! Because of General Relativity, the ellipse does not close on itself—its periastron slowly advances after every revolution, tracing out a rosette shape (shown in Fig. 4.6 bottom right and Fig. 4.7).

Summary for 
𝐸
<
0
E<0
:

𝐸
<
0
E<0
 always means the particle cannot escape to infinity.

If 
𝑙
<
𝑅
𝑆
3
l<R
S
	​

3
	​

: it is doomed to plunge and crash.

If 
𝑙
>
𝑅
𝑆
3
l>R
S
	​

3
	​

: it can stay in a safe, stable bound orbit (or circular orbit) oscillating inside the potential well.

---

### User

and so epsilon > 0 it comes from infinity, bounces back, and go back to infinity

but if it comes fast enough (higher epsilon than the potential), it can passes above the potential, so either escape to infinity or plunge into the star

---

### Model

Yes, you understood it completely!

To make it 100% crystal clear in your mind, let's just trace the two possibilities for 
𝐸
>
0
E>0
:

1. 
0
<
𝐸
<
𝑉
max
⁡
0<E<V
max
	​

 (Not fast enough to climb over the hill)

The particle comes in from infinity (
𝑟
→
∞
r→∞
).

As it gets closer to the star, it tries to climb up the right-hand slope of the potential barrier (the "hill" at 
𝑟
max
⁡
r
max
	​

).

But because 
𝐸
<
𝑉
max
⁡
E<V
max
	​

, it runs out of radial kinetic energy before it reaches the top: at distance 
𝑟
=
𝑏
r=b
 (where 
𝐸
=
𝑉
eff
(
𝑏
)
E=V
eff
	​

(b)
), its radial speed drops to zero (
d
𝑟
d
𝜏
=
0
dτ
dr
	​

=0
).

It bounces off this outer wall and flies back out to infinity, deflected by some angle.

This is a scattering / collision-free flyby (the pink curve in Fig. 4.6).

2. 
𝐸
>
𝑉
max
⁡
E>V
max
	​

 (Fast enough to clear the peak)

Here the energy line is above the highest point of the hill (the green line in Fig. 4.6):

If it is incoming (moving inward from infinity):
Nothing stops it! It sails right over the peak at 
𝑟
max
⁡
r
max
	​

. Once it crosses 
𝑟
max
⁡
r
max
	​

, the potential drops steeply down to 
−
∞
−∞
. The particle experiences an irresistible inward pull and plunges straight into the star / black hole (the green plunge trajectory in Fig. 4.6).

Why the text also says "or escape to infinity":
That is just looking at the opposite initial direction! If a particle were launched outward from somewhere outside the peak (
𝑟
>
𝑟
max
⁡
r>r
max
	​

) with 
𝐸
>
𝑉
max
⁡
E>V
max
	​

, it easily rolls down the hill to the right and escapes to infinity.

(And if a particle starts inside the peak, 
𝑟
<
𝑟
max
⁡
r<r
max
	​

, with 
𝐸
<
𝑉
max
⁡
E<V
max
	​

, it is trapped inside the inner abyss and can never get out—it crashes no matter what!).

---

### User

what about the ISCO, if there is a peak, no matter how small, shouldnt a particle at epsilon_isco = v_isco bounces back on this peak and go back to infinity ?

---

### Model

The trick is that at the ISCO (
𝑙
=
𝑅
𝑆
3
l=R
S
	​

3
	​

), there is no peak and no valley anymore—they have merged into a single flat shelf (an inflection point, or saddle)!

Look closely at the blue curve in Fig. 4.5 (p. 185) or the green curve (
𝑙
/
𝑅
𝑆
=
3
l/R
S
	​

=
3
	​

) in Fig. 4.2:

1. The Geometry of the ISCO: An Inflection Point

When 
𝑙
>
𝑅
𝑆
3
l>R
S
	​

3
	​

, you have two separate extrema:

A peak (maximum) at 
𝑟
max
⁡
r
max
	​


A valley (minimum) at 
𝑟
min
⁡
r
min
	​


As you lower the angular momentum 
𝑙
l
 toward 
𝑅
𝑆
3
R
S
	​

3
	​

, the peak and the valley slide toward each other.

Right at 
𝑙
=
𝑅
𝑆
3
l=R
S
	​

3
	​

, they collide and merge at exactly 
𝑟
=
3
𝑅
𝑆
r=3R
S
	​

:

𝑟
max
⁡
=
𝑟
min
⁡
=
3
𝑅
𝑆
r
max
	​

=r
min
	​

=3R
S
	​


At this point:

∂
𝑉
eff
∂
𝑟
=
0
AND
∂
2
𝑉
eff
∂
𝑟
2
=
0
∂r
∂V
eff
	​

	​

=0AND
∂r
2
∂
2
V
eff
	​

	​

=0

This is a horizontal inflection point (a flat terrace/shelf). There is no hill to bounce off of and no valley to be trapped in!

2. Can a particle from infinity reach 
𝐸
ISCO
E
ISCO
	​

?

No, a particle from infinity cannot have 
𝐸
=
𝐸
ISCO
E=E
ISCO
	​

!

Look at where the ISCO shelf sits vertically:

At 
𝑟
→
∞
r→∞
, the potential approaches 
0
0
 (
𝑉
eff
→
0
V
eff
	​

→0
).

Any particle coming from infinity must have started with positive (or zero) kinetic energy, so it always has 
𝐸
≥
0
E≥0
.

But the ISCO shelf sits below zero:

𝑉
ISCO
=
𝑉
eff
(
3
𝑅
𝑆
)
=
−
1
2
(
3
)
+
3
2
(
9
)
−
3
2
(
27
)
=
−
1
18
<
0
V
ISCO
	​

=V
eff
	​

(3R
S
	​

)=−
2(3)
1
	​

+
2(9)
3
	​

−
2(27)
3
	​

=−
18
1
	​

<0

So:

𝐸
ISCO
=
−
1
18
<
0
E
ISCO
	​

=−
18
1
	​

<0

Because 
𝐸
ISCO
<
0
E
ISCO
	​

<0
, a particle with 
𝐸
=
𝐸
ISCO
E=E
ISCO
	​

 is gravitationally bound—it could never have come from infinity in the first place!

3. What does a particle at 
𝐸
=
𝐸
ISCO
E=E
ISCO
	​

 actually do?

A particle with 
𝑙
=
𝑅
𝑆
3
l=R
S
	​

3
	​

 and 
𝐸
=
𝐸
ISCO
=
−
1
/
18
E=E
ISCO
	​

=−1/18
:

It sits exactly balanced on this flat shelf at 
𝑟
=
3
𝑅
𝑆
r=3R
S
	​

.

Since 
d
𝑟
d
𝜏
=
2
(
𝐸
−
𝑉
eff
)
=
0
dτ
dr
	​

=
2(E−V
eff
	​

)
	​

=0
, it doesn't move radially: it orbits in a circle at 
𝑟
=
3
𝑅
𝑆
r=3R
S
	​

.

But why is it called "marginally stable"?

If you nudge it inward (even by a tiny fraction of a millimeter), the shelf slopes down to 
−
∞
−∞
 on the left 
⟹
⟹
 it falls off the edge and plunges into the black hole.

If you nudge it outward, the shelf slopes down to the right (toward the shallow bound region) 
⟹
⟹
 it slowly drifts outward.

There is no restorative force pushing it back to 
𝑟
=
3
𝑅
𝑆
r=3R
S
	​

, which is why circular orbits inside 
3
𝑅
𝑆
3R
S
	​

 are strictly impossible in General Relativity.

---

### User

im not quite sure I get it, could you maybe make and display a comprehensive plot of this ?

---

### Model

Here is a comprehensive diagram showing exactly what the effective potential looks like for the three regimes of angular momentum (
𝑙
>
𝑅
𝑆
3
l>R
S
	​

3
	​

, 
𝑙
=
𝑅
𝑆
3
l=R
S
	​

3
	​

, and 
𝑙
<
𝑅
𝑆
3
l<R
S
	​

3
	​

), along with how the ISCO forms when the peak and the valley merge into a flat shelf.

code
Code
download
content_copy
expand_less
EFFECTIVE POTENTIAL V_eff(r) FOR TIMELIKE PARTICLES
                  
   V_eff 
     ^
     |
+0.1 |             .---.  UNSTABLE PEAK (r_max)
     |            /     \   [V_max]
     |           /       \
 0.0 +----------/---------\---------------------------------------------> V_eff = 0 (r -> ∞)
     |         /           \                              . - - - - - -
     |        /             ' .                        . '
-0.05|       /                  ' - . _            _ . '   STABLE VALLEY (r_min)
     |      /                           ' - - - - '          [V_min]     l > Rs√3 (e.g. l/Rs = 2)
     |     /
-0.1 |    /        ISCO SHELF (r = 3 Rs) 
     |   /        -----------------------                 l = Rs√3 (Inflection point!)
     |  /        /                       ' - . _
-0.2 | /        /                                ' - - - . _
     | |       /
     | |      /
-0.3 | |     /                                            l < Rs√3 (No extrema at all!)
     | |    /
-0.4 | |   |
     | |   |
-0.5 | |   |
     +--+--+-----+---------+---------------+----------------------------> r / Rs
     0  1  1.5   2         3               6
        ^                  ^               ^
     Event              ISCO            Stable orbit
     Horizon          (r = 3 Rs)       minimum for
    (r = Rs)                           l/Rs = 2
Key Visual Takeaways:

When 
𝑙
>
𝑅
𝑆
3
l>R
S
	​

3
	​

 (top curve):

There is a peak at 
𝑟
max
⁡
r
max
	​

 (unstable circular orbit) and a valley at 
𝑟
min
⁡
r
min
	​

 (stable circular orbit).

Inside the valley, a particle with 
𝑉
min
⁡
<
𝐸
<
0
V
min
	​

<E<0
 bounces back and forth between two turning points 
⟹
⟹
 bound orbit.

An incoming particle from infinity (
𝐸
>
0
E>0
) with 
𝐸
<
𝑉
max
⁡
E<V
max
	​

 hits the right side of the peak and bounces back to 
∞
∞
.

An incoming particle with 
𝐸
>
𝑉
max
⁡
E>V
max
	​

 sails right over the peak and plunges to 
𝑟
→
0
r→0
.

How the ISCO forms (
𝑙
→
𝑅
𝑆
3
l→R
S
	​

3
	​

):

As angular momentum 
𝑙
l
 decreases, the peak moves right (toward larger 
𝑟
r
) and the valley moves left (toward smaller 
𝑟
r
).

Right at 
𝑙
=
𝑅
𝑆
3
l=R
S
	​

3
	​

, the peak and valley collide at 
𝑟
=
3
𝑅
𝑆
r=3R
S
	​

.

Instead of a barrier or a bowl, the curve has a flat shelf (inflection point):

∂
𝑉
eff
∂
𝑟
∣
3
𝑅
𝑆
=
0
,
∂
2
𝑉
eff
∂
𝑟
2
∣
3
𝑅
𝑆
=
0
∂r
∂V
eff
	​

	​

	​

3R
S
	​

	​

=0,
∂r
2
∂
2
V
eff
	​

	​

	​

3R
S
	​

	​

=0

Why no particle from infinity bounces at the ISCO:

Notice where the ISCO shelf sits: at 
𝑉
ISCO
=
−
1
/
18
≈
−
0.056
V
ISCO
	​

=−1/18≈−0.056
. It is below zero!

A particle coming from infinity always has 
𝐸
≥
0
E≥0
.

Since 
0
>
−
1
/
18
0>−1/18
, a particle from infinity with 
𝑙
=
𝑅
𝑆
3
l=R
S
	​

3
	​

 passes far above the shelf—there is no hill in its way at all, so it plunges straight into the central object.

When 
𝑙
<
𝑅
𝑆
3
l<R
S
	​

3
	​

 (bottom curve):

The shelf disappears completely. The curve is strictly increasing everywhere.

Any particle, whether 
𝐸
>
0
E>0
 or 
𝐸
<
0
E<0
, plunges straight into the centre.

---

### User

so a particle at the ISCO cant come from anywhere but here, it must have formed here right ?

---

### Model

If the particle is purely free-falling (no forces other than gravity, so it follows a geodesic), yes, you are completely right:

Because 
𝐸
E
 and 
𝑙
l
 are strictly conserved along a geodesic, a particle on the ISCO orbit could never have come from infinity (since 
𝐸
ISCO
<
0
E
ISCO
	​

<0
, while infinity requires 
𝐸
≥
0
E≥0
).

Under pure geodesic motion, it would have had to exist at 
𝑟
=
3
𝑅
𝑆
r=3R
S
	​

 from 
𝑡
=
−
∞
t=−∞
!

How real particles actually reach the ISCO in astrophysics:

In the real universe, matter (like gas in an accretion disk around a black hole) does come from far away, but it does not move purely along a single geodesic—it loses energy and angular momentum along the way:

Viscosity & Friction:
Gas falling toward the black hole rubs against adjacent gas layers (friction/viscosity) and heats up, radiating light (X-rays).

Slow inward drift:
Because it is constantly radiating away energy (
𝐸
E
) and shedding angular momentum (
𝑙
l
), it slowly cascades through a continuous sequence of stable circular orbits (
𝑟
min
⁡
r
min
	​

) from large radii down toward the centre.

The ISCO as the "Cliff Edge":
It keeps stably orbiting and slowly spiraling inward until it reaches 
𝑟
=
3
𝑅
𝑆
r=3R
S
	​

 (the ISCO).

Above 
3
𝑅
𝑆
3R
S
	​

, gas can take millions of years to slowly bleed energy and drift inward.

But once it crosses 
3
𝑅
𝑆
3R
S
	​

, there are no more stable circular orbits left. The gas literally falls off a dynamical cliff and free-falls (plunges) straight through the horizon into the black hole in a fraction of a second!

That is why the ISCO is one of the most famous landmarks in high-energy astrophysics—it marks the sharp inner edge of accretion disks around black holes!

---

### User

struggling to get started with 4.86

---

### Model

Eq. (4.86) is just using the chain rule to combine the two conserved quantities 
𝑒
e
 and 
𝑙
l
 on the circular orbit.

Here is how to build it in 3 quick steps:

Step 1: Write 
d
𝜙
d
𝑡
dt
dϕ
	​

 using the chain rule

We want the rate of change of the angle 
𝜙
ϕ
 with respect to coordinate time 
𝑡
t
. Using the particle's proper time 
𝜏
τ
 as an intermediary:

d
𝜙
d
𝑡
=
d
𝜙
d
𝜏
d
𝑡
d
𝜏
dt
dϕ
	​

=
dτ
dt
	​

dτ
dϕ
	​

	​


Step 2: Use the two conserved quantities 
𝑒
e
 and 
𝑙
l

Recall Eqs. (4.70) and (4.71) from p. 179 (for 
𝜆
=
𝜏
λ=τ
 and 
𝜃
=
𝜋
/
2
θ=π/2
):

Angular momentum 
𝑙
l
:

𝑙
=
𝑟
2
d
𝜙
d
𝜏
⟹
d
𝜙
d
𝜏
=
𝑙
𝑟
2
l=r
2
dτ
dϕ
	​

⟹
dτ
dϕ
	​

=
r
2
l
	​


Energy 
𝑒
e
:

𝑒
=
(
1
−
𝑅
𝑆
𝑟
)
d
𝑡
d
𝜏
⟹
d
𝑡
d
𝜏
=
𝑒
1
−
𝑅
𝑆
𝑟
⟹
1
d
𝑡
d
𝜏
=
1
𝑒
(
1
−
𝑅
𝑆
𝑟
)
e=(1−
r
R
S
	​

	​

)
dτ
dt
	​

⟹
dτ
dt
	​

=
1−
r
R
S
	​

	​

e
	​

⟹
dτ
dt
	​

1
	​

=
e
1
	​

(1−
r
R
S
	​

	​

)

Step 3: Put them together at the circular orbit 
𝑟
=
𝑟
min
⁡
r=r
min
	​


Substitute both into the chain rule from Step 1:

d
𝜙
d
𝑡
=
(
1
d
𝑡
d
𝜏
)
(
d
𝜙
d
𝜏
)
=
1
𝑒
(
1
−
𝑅
𝑆
𝑟
)
d
𝜙
d
𝜏
dt
dϕ
	​

=(
dτ
dt
	​

1
	​

)(
dτ
dϕ
	​

)=
e
1
	​

(1−
r
R
S
	​

	​

)
dτ
dϕ
	​


Now evaluate this on the circular orbit, where the radius is fixed at 
𝑟
=
𝑟
min
⁡
r=r
min
	​

:

d
𝜙
d
𝑡
=
1
𝑒
(
1
−
𝑅
𝑆
𝑟
min
⁡
)
(
𝑙
𝑟
min
⁡
2
)
=
𝑙
𝑒
𝑟
min
⁡
2
(
1
−
𝑅
𝑆
𝑟
min
⁡
)
dt
dϕ
	​

=
e
1
	​

(1−
r
min
	​

R
S
	​

	​

)(
r
min
2
	​

l
	​

)=
er
min
2
	​

l
	​

(1−
r
min
	​

R
S
	​

	​

)

Because 
𝑙
,
𝑒
,
𝑅
𝑆
,
l,e,R
S
	​

,
 and 
𝑟
min
⁡
r
min
	​

 are all constant numbers along this orbit, the entire expression is constant in time (
=
cst
=cst
).

And that is exactly Eq. (4.86)!

---

### User

whats a "radial null geodesic" ?

---

### Model

A "radial null geodesic" is simply the path of a light ray (photon) moving purely straight in or straight out, directly toward or directly away from the centre.

Breaking down the three words:

"Null" (or lightlike):
It is the trajectory of a massless particle (a photon), which means the spacetime interval along its path is zero:

d
𝑠
2
=
0
ds
2
=0

"Radial":
The light ray has no angular motion—it moves purely along the radius 
𝑟
r
 at fixed angles 
𝜃
θ
 and 
𝜙
ϕ
:

d
𝜃
=
0
and
d
𝜙
=
0
dθ=0anddϕ=0

"Geodesic":
It is in free fall (no forces acting on it except gravity).

How this gives Eq. (4.88) immediately:

Take the Schwarzschild line element (Eq. 4.42):

d
𝑠
2
=
−
(
1
−
𝑅
𝑆
𝑟
)
d
𝑡
2
+
(
1
−
𝑅
𝑆
𝑟
)
−
1
d
𝑟
2
+
𝑟
2
(
d
𝜃
2
+
sin
⁡
2
𝜃
d
𝜙
2
)
⏟
=
0
 (radial)
ds
2
=−(1−
r
R
S
	​

	​

)dt
2
+(1−
r
R
S
	​

	​

)
−1
dr
2
+r
2
=0 (radial)
(dθ
2
+sin
2
θdϕ
2
)
	​

	​


Set 
d
𝑠
2
=
0
ds
2
=0
 (null):

0
=
−
(
1
−
𝑅
𝑆
𝑟
)
d
𝑡
2
+
(
1
−
𝑅
𝑆
𝑟
)
−
1
d
𝑟
2
0=−(1−
r
R
S
	​

	​

)dt
2
+(1−
r
R
S
	​

	​

)
−1
dr
2

Move the 
d
𝑡
2
dt
2
 term to the other side and take the square root:

(
1
−
𝑅
𝑆
𝑟
)
d
𝑡
2
=
(
1
−
𝑅
𝑆
𝑟
)
−
1
d
𝑟
2
(1−
r
R
S
	​

	​

)dt
2
=(1−
r
R
S
	​

	​

)
−1
dr
2


⟹
d
𝑡
=
±
(
1
−
𝑅
𝑆
𝑟
)
−
1
d
𝑟
⟹dt=±(1−
r
R
S
	​

	​

)
−1
dr

(Note: Eq. 4.88 in the PDF has a tiny typo where it forgot the exponent 
−
1
−1
 on the bracket, but gets the correct integral in Eq. 4.146 / 4.150!)

Why it matters in Section 4.4.2:
The test particle orbiting at 
𝑟
min
⁡
r
min
	​

 sends light pulses straight out to the distant observer at 
𝑟
→
∞
r→∞
 to signal when it has completed an orbit. Because those light signals travel along radial null geodesics, the travel time for pulse 1 and pulse 2 is identical, meaning the time delay between the two received pulses directly measures the orbit's period!

---

### User

4.97 to 4.98

---

### Model

That step is simply multiplying the numerator and denominator by the conjugate to get rid of the square root in the denominator:

1
𝐴
+
𝐵
=
𝐴
−
𝐵
𝐴
2
−
𝐵
2
A+B
1
	​

=
A
2
−B
2
A−B
	​


Here is the exact algebra:

Step 1: Identify the pieces

In Eq. (4.97), you have:

𝑅
𝑆
𝑟
min
⁡
=
𝑅
𝑆
2
𝑙
2
1
1
+
1
−
3
𝑅
𝑆
2
𝑙
2
r
min
	​

R
S
	​

	​

=
l
2
R
S
2
	​

	​

1+
1−3
l
2
R
S
2
	​

	​

	​

1
	​


Let:

𝐴
=
1
A=1

𝐵
=
1
−
3
𝑅
𝑆
2
𝑙
2
B=
1−3
l
2
R
S
2
	​

	​

	​


Step 2: Multiply top and bottom by 
(
𝐴
−
𝐵
)
(A−B)

(
𝐴
+
𝐵
)
(
𝐴
−
𝐵
)
=
𝐴
2
−
𝐵
2
=
1
2
−
(
1
−
3
𝑅
𝑆
2
𝑙
2
)
2
=
1
−
(
1
−
3
𝑅
𝑆
2
𝑙
2
)
=
3
𝑅
𝑆
2
𝑙
2
(A+B)(A−B)=A
2
−B
2
=1
2
−(
1−3
l
2
R
S
2
	​

	​

	​

)
2
=1−(1−3
l
2
R
S
2
	​

	​

)=3
l
2
R
S
2
	​

	​


So the denominator becomes:

𝑙
2
(
𝐴
+
𝐵
)
(
𝐴
−
𝐵
)
=
𝑙
2
[
1
−
(
1
−
3
𝑅
𝑆
2
𝑙
2
)
]
l
2
(A+B)(A−B)=l
2
[1−(1−3
l
2
R
S
2
	​

	​

)]

while the numerator gains the factor of 
(
𝐴
−
𝐵
)
=
1
−
1
−
3
𝑅
𝑆
2
𝑙
2
(A−B)=1−
1−3
l
2
R
S
2
	​

	​

	​

.

Step 3: Put it together

𝑅
𝑆
𝑟
min
⁡
=
𝑅
𝑆
2
𝑙
2
[
1
−
(
1
−
3
𝑅
𝑆
2
𝑙
2
)
]
[
1
−
1
−
3
𝑅
𝑆
2
𝑙
2
]
r
min
	​

R
S
	​

	​

=
l
2
[1−(1−3
l
2
R
S
2
	​

	​

)]
R
S
2
	​

	​

[1−
1−3
l
2
R
S
2
	​

	​

	​

]

And that is literally Eq. (4.98)!

(Notice that in Eq. 4.99 right below it, 
1
−
(
1
−
3
𝑅
𝑆
2
/
𝑙
2
)
=
3
𝑅
𝑆
2
/
𝑙
2
1−(1−3R
S
2
	​

/l
2
)=3R
S
2
	​

/l
2
, so the 
𝑅
𝑆
2
/
𝑙
2
R
S
2
	​

/l
2
 cancels completely, leaving just the factor of 
1
3
3
1
	​

!)

---

### User

4.100

---

### Model

Eq. (4.100) is obtained by isolating the square root in Eq. (4.99) and then squaring both sides.

Here are the 3 quick steps:

Step 1: Start from Eq. (4.99)

𝑅
𝑆
𝑟
min
⁡
=
1
3
[
1
−
1
−
3
𝑅
𝑆
2
𝑙
2
]
r
min
	​

R
S
	​

	​

=
3
1
	​

[1−
1−3
l
2
R
S
2
	​

	​

	​

]

Multiply both sides by 
3
3
:

3
𝑅
𝑆
𝑟
min
⁡
=
1
−
1
−
3
𝑅
𝑆
2
𝑙
2
3
r
min
	​

R
S
	​

	​

=1−
1−3
l
2
R
S
2
	​

	​

	​


Step 2: Isolate the square root

Move the square root to the left-hand side and 
3
𝑅
𝑆
𝑟
min
⁡
3
r
min
	​

R
S
	​

	​

 to the right-hand side:

1
−
3
𝑅
𝑆
2
𝑙
2
=
1
−
3
𝑅
𝑆
𝑟
min
⁡
1−3
l
2
R
S
2
	​

	​

	​

=1−3
r
min
	​

R
S
	​

	​


Step 3: Square both sides

(
1
−
3
𝑅
𝑆
2
𝑙
2
)
2
=
(
1
−
3
𝑅
𝑆
𝑟
min
⁡
)
2
(
1−3
l
2
R
S
2
	​

	​

	​

)
2
=(1−3
r
min
	​

R
S
	​

	​

)
2

Expand both sides:

1
−
3
𝑅
𝑆
2
𝑙
2
=
1
−
6
𝑅
𝑆
𝑟
min
⁡
+
9
(
𝑅
𝑆
𝑟
min
⁡
)
2
1−3
l
2
R
S
2
	​

	​

=1−6
r
min
	​

R
S
	​

	​

+9(
r
min
	​

R
S
	​

	​

)
2

Notice the 
1
1
 cancels from both sides:

−
3
𝑅
𝑆
2
𝑙
2
=
−
6
𝑅
𝑆
𝑟
min
⁡
+
9
(
𝑅
𝑆
𝑟
min
⁡
)
2
−3
l
2
R
S
2
	​

	​

=−6
r
min
	​

R
S
	​

	​

+9(
r
min
	​

R
S
	​

	​

)
2

Now, rearrange to group the 
(
𝑅
𝑆
𝑟
min
⁡
)
2
(
r
min
	​

R
S
	​

	​

)
2
 term on the left:

9
(
𝑅
𝑆
𝑟
min
⁡
)
2
=
6
𝑅
𝑆
𝑟
min
⁡
−
3
𝑅
𝑆
2
𝑙
2
9(
r
min
	​

R
S
	​

	​

)
2
=6
r
min
	​

R
S
	​

	​

−3
l
2
R
S
2
	​

	​


Finally, divide everything by 
9
9
:

(
𝑅
𝑆
𝑟
min
⁡
)
2
=
6
9
𝑅
𝑆
𝑟
min
⁡
−
3
9
𝑅
𝑆
2
𝑙
2
=
2
3
𝑅
𝑆
𝑟
min
⁡
−
1
3
𝑅
𝑆
2
𝑙
2
(
r
min
	​

R
S
	​

	​

)
2
=
9
6
	​

r
min
	​

R
S
	​

	​

−
9
3
	​

l
2
R
S
2
	​

	​

=
3
2
	​

r
min
	​

R
S
	​

	​

−
3
1
	​

l
2
R
S
2
	​

	​


Factor out 
1
3
3
1
	​

:

(
𝑅
𝑆
𝑟
min
⁡
)
2
=
1
3
[
2
𝑅
𝑆
𝑟
min
⁡
−
𝑅
𝑆
2
𝑙
2
]
(
r
min
	​

R
S
	​

	​

)
2
=
3
1
	​

[2
r
min
	​

R
S
	​

	​

−
l
2
R
S
2
	​

	​

]

And that is exactly Eq. (4.100)!

---

### User

quck way to remember the value of ds² and g(u,u) for timelike and lightlike particles

---

### Model

Here is the simplest, foolproof trick to remember them instantly:

The 10-Second Mental Trick: "Go to the Rest Frame"

In these notes, the metric signature is 
(
−
,
+
,
+
,
+
)
(−,+,+,+)
, meaning:

d
𝑠
2
=
−
d
𝑡
2
+
d
𝑥
2
+
d
𝑦
2
+
d
𝑧
2
ds
2
=−dt
2
+dx
2
+dy
2
+dz
2

1. Timelike Particle (Massive object) 
⟹
𝜀
=
−
1
⟹ε=−1

Mental picture: Put yourself in the particle's own rest frame.

You are sitting still, so no spatial motion: 
d
𝑥
=
d
𝑦
=
d
𝑧
=
0
dx=dy=dz=0
.

Time measured on your wristwatch is proper time: 
d
𝑡
=
d
𝜏
dt=dτ
.

Plug that into 
d
𝑠
2
ds
2
:

d
𝑠
2
=
−
d
𝜏
2
⟺
d
𝜏
2
=
−
d
𝑠
2
ds
2
=−dτ
2
⟺dτ
2
=−ds
2

Now divide by 
d
𝜏
2
dτ
2
 to get 
𝑔
(
𝑢
,
𝑢
)
g(u,u)
 (since 
𝑢
=
d
𝑥
d
𝜏
u=
dτ
dx
	​

):

𝑔
(
𝑢
,
𝑢
)
=
d
𝑠
2
d
𝜏
2
=
−
1
g(u,u)=
dτ
2
ds
2
	​

=−1

2. Lightlike / Null Particle (Photon) 
⟹
𝜀
=
0
⟹ε=0

Mental picture: Light moves at speed 
𝑐
=
1
c=1
.

In time 
d
𝑡
dt
, distance traveled is 
d
𝑥
=
d
𝑡
dx=dt
 (so 
d
𝑥
2
=
d
𝑡
2
dx
2
=dt
2
).

Plug that into 
d
𝑠
2
ds
2
:

d
𝑠
2
=
−
d
𝑡
2
+
d
𝑥
2
=
−
d
𝑡
2
+
d
𝑡
2
=
0
ds
2
=−dt
2
+dx
2
=−dt
2
+dt
2
=0

Divide by any affine parameter 
d
𝜆
2
dλ
2
:

𝑔
(
𝑢
,
𝑢
)
=
d
𝑠
2
d
𝜆
2
=
0
g(u,u)=
dλ
2
ds
2
	​

=0

(That's why lightlike is called "null"—everything is literally zero!)

Quick Cheat-Card:
Type	
d
𝑠
2
ds
2
	
𝑔
(
𝑢
,
𝑢
)
g(u,u)

Timelike (massive, 
𝑢
=
d
𝑥
d
𝜏
u=
dτ
dx
	​

)	
−
d
𝜏
2
<
0
−dτ
2
<0
	
−
1
−1

Lightlike (photon, null)	
0
0
	
0
0

Spacelike (rulers / geometry)	
>
0
>0
	
+
1
+1
 (if unit vector)

---

### User

wait whats this relation between g and ds² again ?

---

### Model

d
𝑠
2
ds
2
 is simply the metric evaluated on an infinitesimal displacement vector 
d
𝑝
dp
 (the "squared length" of a tiny step in spacetime).

Here is the exact relation from Section 2.3.2 (Eq. 2.45) and Section 3.4.2 (Eqs. 3.70–3.73):

1. The Direct Definition

Take two infinitesimally close events 
𝑝
p
 and 
𝑝
+
d
𝑝
p+dp
. The displacement vector connecting them is:

d
𝑝
=
d
𝑥
𝜇
𝑒
(
𝜇
)
dp=dx
μ
e
(μ)
	​


By definition, 
d
𝑠
2
ds
2
 is just the metric 
𝑔
g
 acting on 
d
𝑝
dp
 with itself:

d
𝑠
2
≡
𝑔
(
d
𝑝
,
d
𝑝
)
=
𝑔
𝜇
𝜈
d
𝑥
𝜇
d
𝑥
𝜈
ds
2
≡g(dp,dp)=g
μν
	​

dx
μ
dx
ν

2. How it connects to 4-velocity 
𝑢
u
 and 
𝑔
(
𝑢
,
𝑢
)
g(u,u)

Along any curve parametrised by a parameter 
𝜆
λ
, the tangent vector (velocity) is:

𝑢
=
d
𝑝
d
𝜆
⟹
d
𝑝
=
𝑢
d
𝜆
u=
dλ
dp
	​

⟹dp=udλ

Now plug 
d
𝑝
=
𝑢
d
𝜆
dp=udλ
 into the definition of 
d
𝑠
2
ds
2
:

d
𝑠
2
=
𝑔
(
𝑢
d
𝜆
,
𝑢
d
𝜆
)
=
𝑔
(
𝑢
,
𝑢
)
d
𝜆
2
ds
2
=g(udλ,udλ)=g(u,u)dλ
2

Dividing both sides by 
d
𝜆
2
dλ
2
 gives the golden link:

𝑔
(
𝑢
,
𝑢
)
=
d
𝑠
2
d
𝜆
2
g(u,u)=
dλ
2
ds
2
	​


Why this makes everything click:

For a massive particle, we choose the parameter to be its own proper time 
𝜆
=
𝜏
λ=τ
.
Since 
d
𝑠
2
=
−
d
𝜏
2
ds
2
=−dτ
2
, we get:

𝑔
(
𝑢
,
𝑢
)
=
−
d
𝜏
2
d
𝜏
2
=
−
1
g(u,u)=
dτ
2
−dτ
2
	​

=−1

For a photon, it travels along 
d
𝑠
2
=
0
ds
2
=0
, so no matter what parameter 
𝜆
λ
 you pick:

𝑔
(
𝑢
,
𝑢
)
=
0
d
𝜆
2
=
0
g(u,u)=
dλ
2
0
	​

=0

---

### User

eq 4.111 why does it feel like we differentiated with respect to x and not phi ?

---

### Model

Because of the chain rule!

When you differentiate with respect to 
𝜙
ϕ
, you have to use:

d
d
𝜙
=
d
𝑥
d
𝜙
⋅
d
d
𝑥
dϕ
d
	​

=
dϕ
dx
	​

⋅
dx
d
	​


Every single term produces a factor of 
d
𝑥
d
𝜙
dϕ
dx
	​

, which then cancels out completely, leaving behind pure derivatives with respect to 
𝑥
x
!

Here is the exact step-by-step calculation:

Step 1: Start with Eq. (4.110)

(
d
𝑥
d
𝜙
)
2
=
8
𝐸
𝑙
2
𝑅
𝑆
2
+
2
𝑥
−
𝑥
2
+
𝑅
𝑆
2
2
𝑙
2
𝑥
3
(
dϕ
dx
	​

)
2
=
R
S
2
	​

8El
2
	​

+2x−x
2
+
2l
2
R
S
2
	​

	​

x
3

Step 2: Differentiate BOTH sides with respect to 
𝜙
ϕ

Left-hand side: Using the chain rule on 
𝑓
(
𝑥
(
𝜙
)
)
2
f(x(ϕ))
2
:

d
d
𝜙
[
(
d
𝑥
d
𝜙
)
2
]
=
2
(
d
𝑥
d
𝜙
)
d
2
𝑥
d
𝜙
2
dϕ
d
	​

[(
dϕ
dx
	​

)
2
]=2(
dϕ
dx
	​

)
dϕ
2
d
2
x
	​


Right-hand side: Every term is a function of 
𝑥
(
𝜙
)
x(ϕ)
, so 
d
d
𝜙
[
𝑓
(
𝑥
)
]
=
𝑓
′
(
𝑥
)
d
𝑥
d
𝜙
dϕ
d
	​

[f(x)]=f
′
(x)
dϕ
dx
	​

:

Constant term 
8
𝐸
𝑙
2
𝑅
𝑆
2
⟶
0
R
S
2
	​

8El
2
	​

⟶0

2
𝑥
⟶
2
d
𝑥
d
𝜙
2x⟶2
dϕ
dx
	​


−
𝑥
2
⟶
−
2
𝑥
d
𝑥
d
𝜙
−x
2
⟶−2x
dϕ
dx
	​


𝑅
𝑆
2
2
𝑙
2
𝑥
3
⟶
3
𝑅
𝑆
2
2
𝑙
2
𝑥
2
d
𝑥
d
𝜙
2l
2
R
S
2
	​

	​

x
3
⟶
2l
2
3R
S
2
	​

	​

x
2
dϕ
dx
	​


Putting it together:

2
(
d
𝑥
d
𝜙
)
d
2
𝑥
d
𝜙
2
=
[
2
−
2
𝑥
+
3
𝑅
𝑆
2
2
𝑙
2
𝑥
2
]
d
𝑥
d
𝜙
2(
dϕ
dx
	​

)
dϕ
2
d
2
x
	​

=[2−2x+
2l
2
3R
S
2
	​

	​

x
2
]
dϕ
dx
	​


Step 3: Divide both sides by 
2
d
𝑥
d
𝜙
2
dϕ
dx
	​


Assuming the orbit is not strictly circular (
d
𝑥
d
𝜙
≠
0
dϕ
dx
	​


=0
), you divide by 
2
d
𝑥
d
𝜙
2
dϕ
dx
	​

:

d
2
𝑥
d
𝜙
2
=
1
−
𝑥
+
3
𝑅
𝑆
2
4
𝑙
2
𝑥
2
dϕ
2
d
2
x
	​

=1−x+
4l
2
3R
S
2
	​

	​

x
2

And that is Eq. (4.111)!

Your intuition was spot on: on the right-hand side, the chain rule pulls out 
d
𝑥
d
𝜙
dϕ
dx
	​

, so you really were just taking 
1
2
d
d
𝑥
(
RHS
)
2
1
	​

dx
d
	​

(RHS)
!

---

### User

back to basics, explan 4.115

---

### Model

Equation (4.115) is the textbook Newtonian solution for a planetary orbit (an ellipse) written in polar coordinates!

Here is the step-by-step breakdown from scratch:

1. Solving the differential equation (4.114)

The zeroth-order equation is:

d
2
𝑥
0
d
𝜙
2
=
1
−
𝑥
0
⟺
d
2
𝑥
0
d
𝜙
2
+
𝑥
0
=
1
dϕ
2
d
2
x
0
	​

	​

=1−x
0
	​

⟺
dϕ
2
d
2
x
0
	​

	​

+x
0
	​

=1

This is a standard linear 2nd-order ODE (a simple harmonic oscillator with a constant force of 
1
1
):

Homogeneous solution: 
d
2
𝑥
0
d
𝜙
2
+
𝑥
0
=
0
⟹
𝑥
hom
(
𝜙
)
=
𝐴
cos
⁡
(
𝜙
−
𝜙
0
)
dϕ
2
d
2
x
0
	​

	​

+x
0
	​

=0⟹x
hom
	​

(ϕ)=Acos(ϕ−ϕ
0
	​

)
.

Particular solution: Guess a constant 
𝑥
part
=
𝐶
x
part
	​

=C
. Plugging in gives 
0
+
𝐶
=
1
⟹
𝐶
=
1
0+C=1⟹C=1
.

So the general solution is:

𝑥
0
(
𝜙
)
=
1
+
𝐴
cos
⁡
(
𝜙
−
𝜙
0
)
x
0
	​

(ϕ)=1+Acos(ϕ−ϕ
0
	​

)

Because the problem is spherically symmetric, we are completely free to choose where 
𝜙
=
0
ϕ=0
 is. We choose 
𝜙
=
0
ϕ=0
 to be the periastron (point of closest approach), so the phase offset is 
𝜙
0
=
0
ϕ
0
	​

=0
:

𝑥
0
(
𝜙
)
=
1
+
𝐴
cos
⁡
𝜙
x
0
	​

(ϕ)=1+Acosϕ

2. Why is the constant 
𝐴
A
 called the eccentricity 
𝑒
~
e
~
?

Remember what 
𝑥
x
 actually is! Back in Eq. (4.108), the author defined Binet's variable:

𝑥
≡
2
𝑙
2
𝑅
𝑆
𝑟
=
𝑝
𝑟
x≡
R
S
	​

r
2l
2
	​

=
r
p
	​


where 
𝑝
≡
2
𝑙
2
𝑅
𝑆
=
𝑙
2
𝐺
𝑀
p≡
R
S
	​

2l
2
	​

=
GM
l
2
	​

 is a constant called the semi-latus rectum of the orbit.

Plug 
𝑥
0
(
𝜙
)
=
1
+
𝐴
cos
⁡
𝜙
x
0
	​

(ϕ)=1+Acosϕ
 into 
𝑟
(
𝜙
)
=
𝑝
/
𝑥
0
(
𝜙
)
r(ϕ)=p/x
0
	​

(ϕ)
:

𝑟
(
𝜙
)
=
𝑝
1
+
𝐴
cos
⁡
𝜙
r(ϕ)=
1+Acosϕ
p
	​


This is the standard formula for an ellipse with the focus at the origin (Kepler's first law):

The constant 
𝐴
A
 is the eccentricity of the ellipse, usually written 
𝑒
e
 in astronomy (the notes write 
𝑒
~
e
~
 to avoid confusion with the conserved energy 
𝑒
e
!).

For a closed, bound orbit (an ellipse), the eccentricity satisfies 
0
≤
𝑒
~
<
1
0≤
e
~
<1
:

𝑒
~
=
0
e
~
=0
: perfect circle (
𝑟
=
𝑝
=
const
r=p=const
).

0
<
𝑒
~
<
1
0<
e
~
<1
: ellipse stretching between 
𝑟
peri
=
𝑝
1
+
𝑒
~
r
peri
	​

=
1+
e
~
p
	​

 (at 
𝜙
=
0
ϕ=0
) and 
𝑟
apo
=
𝑝
1
−
𝑒
~
r
apo
	​

=
1−
e
~
p
	​

 (at 
𝜙
=
𝜋
ϕ=π
).

Replacing 
𝐴
A
 with 
𝑒
~
e
~
 gives Eq. (4.115):

𝑥
0
(
𝜙
)
=
1
+
𝑒
~
cos
⁡
𝜙
x
0
	​

(ϕ)=1+
e
~
cosϕ

---

### User

how do you get the cos solution again

---

### Model

Here is the classic, systematic way to solve the equation:

d
2
𝑥
d
𝜙
2
+
𝑥
=
0
dϕ
2
d
2
x
	​

+x=0

Step 1: The Exponential Guess (
𝑒
𝑟
𝜙
e
rϕ
)

For any linear differential equation with constant coefficients, you always try a solution of the form:

𝑥
(
𝜙
)
=
𝑒
𝑟
𝜙
x(ϕ)=e
rϕ

where 
𝑟
r
 is a constant to be determined.

Taking derivatives:

d
𝑥
d
𝜙
=
𝑟
𝑒
𝑟
𝜙
,
d
2
𝑥
d
𝜙
2
=
𝑟
2
𝑒
𝑟
𝜙
dϕ
dx
	​

=re
rϕ
,
dϕ
2
d
2
x
	​

=r
2
e
rϕ

Step 2: The Characteristic Equation

Plug these back into 
d
2
𝑥
d
𝜙
2
+
𝑥
=
0
dϕ
2
d
2
x
	​

+x=0
:

𝑟
2
𝑒
𝑟
𝜙
+
𝑒
𝑟
𝜙
=
0
⟹
(
𝑟
2
+
1
)
𝑒
𝑟
𝜙
=
0
r
2
e
rϕ
+e
rϕ
=0⟹(r
2
+1)e
rϕ
=0

Since 
𝑒
𝑟
𝜙
e
rϕ
 is never zero, we must have:

𝑟
2
+
1
=
0
⟹
𝑟
2
=
−
1
⟹
𝑟
=
±
𝑖
r
2
+1=0⟹r
2
=−1⟹r=±i

So there are two independent solutions:

𝑥
(
𝜙
)
=
𝐶
1
𝑒
𝑖
𝜙
+
𝐶
2
𝑒
−
𝑖
𝜙
x(ϕ)=C
1
	​

e
iϕ
+C
2
	​

e
−iϕ

Step 3: From Complex Exponentials to 
cos
⁡
cos
 and 
sin
⁡
sin
 (Euler's Formula)

Using Euler's formula 
𝑒
±
𝑖
𝜙
=
cos
⁡
𝜙
±
𝑖
sin
⁡
𝜙
e
±iϕ
=cosϕ±isinϕ
:

𝑥
(
𝜙
)
=
𝐶
1
(
cos
⁡
𝜙
+
𝑖
sin
⁡
𝜙
)
+
𝐶
2
(
cos
⁡
𝜙
−
𝑖
sin
⁡
𝜙
)
x(ϕ)=C
1
	​

(cosϕ+isinϕ)+C
2
	​

(cosϕ−isinϕ)


𝑥
(
𝜙
)
=
(
𝐶
1
+
𝐶
2
)
⏟
≡
𝐴
cos
⁡
𝜙
+
𝑖
(
𝐶
1
−
𝐶
2
)
⏟
≡
𝐵
sin
⁡
𝜙
x(ϕ)=
≡A
(C
1
	​

+C
2
	​

)
	​

	​

cosϕ+
≡B
i(C
1
	​

−C
2
	​

)
	​

	​

sinϕ

For 
𝑥
(
𝜙
)
x(ϕ)
 to be a real number, 
𝐴
A
 and 
𝐵
B
 must be real constants, so the general real solution is:

𝑥
(
𝜙
)
=
𝐴
cos
⁡
𝜙
+
𝐵
sin
⁡
𝜙
x(ϕ)=Acosϕ+Bsinϕ

Step 4: Rewriting as a Single Shifted Cosine

Any combination 
𝐴
cos
⁡
𝜙
+
𝐵
sin
⁡
𝜙
Acosϕ+Bsinϕ
 can be rewritten as a single amplitude times a shifted cosine:

𝐴
cos
⁡
𝜙
+
𝐵
sin
⁡
𝜙
=
𝐶
cos
⁡
(
𝜙
−
𝜙
0
)
Acosϕ+Bsinϕ=Ccos(ϕ−ϕ
0
	​

)

where:

𝐶
=
𝐴
2
+
𝐵
2
C=
A
2
+B
2
	​


tan
⁡
𝜙
0
=
𝐵
/
𝐴
tanϕ
0
	​

=B/A

(Proof: expand 
𝐶
cos
⁡
(
𝜙
−
𝜙
0
)
=
𝐶
cos
⁡
𝜙
0
cos
⁡
𝜙
+
𝐶
sin
⁡
𝜙
0
sin
⁡
𝜙
Ccos(ϕ−ϕ
0
	​

)=Ccosϕ
0
	​

cosϕ+Csinϕ
0
	​

sinϕ
, which matches 
𝐴
cos
⁡
𝜙
+
𝐵
sin
⁡
𝜙
Acosϕ+Bsinϕ
 if 
𝐴
=
𝐶
cos
⁡
𝜙
0
A=Ccosϕ
0
	​

 and 
𝐵
=
𝐶
sin
⁡
𝜙
0
B=Csinϕ
0
	​

.)

By rotating your coordinates so that the planet is at its closest point (periastron) at 
𝜙
=
0
ϕ=0
, you set 
𝜙
0
=
0
ϕ
0
	​

=0
, which kills the sine and leaves purely:

𝑥
(
𝜙
)
=
𝐶
cos
⁡
𝜙
x(ϕ)=Ccosϕ

---

### User

on fig 4.9, why do both geodesic (infalling and outgoing) generate a lightcone ?

---

### Model

Because light moves at the maximum possible speed, it forms the outer boundary between what a particle can reach and what it cannot.

Here is why drawing the infalling and outgoing geodesics together generates the local lightcone:

1. The Lightcone in 1D Space + 1D Time

In this diagram, the angular dimensions (
𝜃
,
𝜙
θ,ϕ
) are suppressed, so space is just the single radial direction 
𝑟
r
, and time is 
𝑡
t
:

At any event 
(
𝑡
,
𝑟
)
(t,r)
, a light signal can only do two things along the radial line:

Travel outward toward larger 
𝑟
r
 (outgoing light ray, black solid curve, 
d
𝑟
d
𝑡
>
0
dt
dr
	​

>0
).

Travel inward toward smaller 
𝑟
r
 (infalling light ray, red dashed curve, 
d
𝑟
d
𝑡
<
0
dt
dr
	​

<0
).

These two rays represent the fastest possible signals leaving that event into the future in both spatial directions (left and right).

2. Why They Form the "V" / Cone (Causality)

Every physical particle with mass must travel slower than light:

∣
d
𝑟
d
𝑡
∣
particle
<
∣
d
𝑟
d
𝑡
∣
light
	​

dt
dr
	​

	​

particle
	​

<
	​

dt
dr
	​

	​

light
	​


Therefore, on a spacetime diagram:

The outgoing ray gives the steepest path to the right (maximum speed outward).

The infalling ray gives the steepest path to the left (maximum speed inward).

Any real, massive particle starting at that event must stay strictly between these two tracks!

The region trapped between the outgoing ray and the infalling ray (the green "V" shape in Fig. 4.9) is literally the future lightcone (all events the particle could ever possibly reach or influence).

3. What the Diagram is Teaching You (Why the Cones "Tip" and "Close Up"):

Look at how the green cones change as you move from right to left in Fig. 4.9:

Far away (
𝑟
≫
𝑅
𝑆
r≫R
S
	​

, bottom right):
The two curves are almost straight lines at 
45
∘
45
∘
 (
𝑡
=
±
𝑟
+
cst
t=±r+cst
). The lightcone is symmetric and wide open with an angle of 
𝜋
/
2
π/2
 (just like in flat Minkowski spacetime). A particle can easily choose to go left or right.

Approaching the horizon (
𝑟
→
𝑅
𝑆
r→R
S
	​

, top left):
Because of gravitational time dilation, the coordinate speed of light 
∣
d
𝑟
d
𝑡
∣
=
1
−
𝑅
𝑆
𝑟
→
0
	​

dt
dr
	​

	​

=1−
r
R
S
	​

	​

→0
 in Schwarzschild coordinates!

Both the outgoing and infalling lines become nearly vertical.

The green lightcone narrows and tips inward: it gets harder and harder for outgoing signals to make progress outward in 
𝑟
r
, while inward-falling signals are pulled toward the centre.

Right at 
𝑟
=
𝑅
𝑆
r=R
S
	​

, the cone tips so far that the outgoing side becomes completely vertical—once inside, the entire cone points toward 
𝑟
=
0
r=0
, meaning all causal paths must move to smaller 
𝑟
r
!

---

### User

recap on the velocity quadrivector of a photon and of a mass particle
and the energy-momentum one

---

### Model

Here is a clean, side-by-side recap of the 4-velocity and 4-momentum for both a massive particle and a photon (massless particle), covering their definitions, normalisation, and how an observer actually measures energy and 3-momentum (from Sections 2.5, 3.5, and 4.3).

1. The Fundamental Difference: Proper Time vs. Affine Parameter

Massive particle (
𝑚
>
0
m>0
):
Moves along a timelike worldline (
d
𝑠
2
=
−
d
𝜏
2
<
0
ds
2
=−dτ
2
<0
). It carries its own wristwatch, so we parametrise its path using its proper time 
𝜏
τ
.

Photon (
𝑚
=
0
m=0
):
Moves along a lightlike (null) worldline (
d
𝑠
2
=
0
ds
2
=0
). For a photon, elapsed proper time is strictly zero (
d
𝜏
=
0
dτ=0
), so proper time does NOT exist. We must use an arbitrary affine parameter 
𝜆
λ
 (such that the geodesic equation stays in the clean form 
∇
𝑘
𝑘
=
0
∇
k
	​

k=0
).

2. Massive Particle (
𝑚
>
0
m>0
)
4-Velocity (
𝑢
u
) (Sec. 2.5.3, Eq. 2.199–2.202 & Sec. 3.5.2)

Definition: Tangent vector to the worldline with respect to proper time 
𝜏
τ
:

𝑢
𝜇
=
d
𝑥
𝜇
d
𝜏
=
𝛾
d
𝑥
𝜇
d
𝑡
=
𝛾
(
1
,
𝑣
⃗
)
(
where 
𝛾
=
1
1
−
∥
𝑣
⃗
∥
2
)
u
μ
=
dτ
dx
μ
	​

=γ
dt
dx
μ
	​

=γ(1,
v
)(where γ=
1−∥
v
∥
2
	​

1
	​

)

Core Property / Normalisation: It is always a unit timelike vector:

𝑔
(
𝑢
,
𝑢
)
=
𝑔
𝜇
𝜈
𝑢
𝜇
𝑢
𝜈
=
𝑢
𝜇
𝑢
𝜇
=
−
1
g(u,u)=g
μν
	​

u
μ
u
ν
=u
μ
	​

u
μ
=−1

4-Momentum (
𝑝
p
) (Sec. 2.5.3, Eq. 2.204–2.208 & Sec. 3.5.2)

Definition:

𝑝
=
𝑚
𝑢
⟹
𝑝
𝜇
=
𝑚
𝑢
𝜇
=
(
𝑚
𝛾
,
𝑚
𝛾
𝑣
⃗
)
=
(
𝐸
,
𝑝
⃗
)
p=mu⟹p
μ
=mu
μ
=(mγ,mγ
v
)=(E,
p
	​

)

Normalisation (Mass-Shell condition):

𝑔
(
𝑝
,
𝑝
)
=
𝑚
2
𝑔
(
𝑢
,
𝑢
)
=
−
𝑚
2
g(p,p)=m
2
g(u,u)=−m
2

In flat space, this gives Einstein's famous relation: 
−
𝐸
2
+
∥
𝑝
⃗
∥
2
=
−
𝑚
2
⟹
𝐸
=
𝑚
2
+
∥
𝑝
⃗
∥
2
−E
2
+∥
p
	​

∥
2
=−m
2
⟹E=
m
2
+∥
p
	​

∥
2
	​

.

3. Photon / Massless Particle (
𝑚
=
0
m=0
)
"4-Velocity" 
→
→
 Tangent Vector / Wavevector (
𝑘
k
) (Sec. 2.5.2, 3.5.1)

Photons do not have a normalized "4-velocity" 
𝑢
u
 (you cannot divide by 
d
𝜏
=
0
dτ=0
). Instead, we directly use the tangent vector / 4-momentum 
𝑘
k
 with respect to an affine parameter 
𝜆
λ
:

𝑘
𝜇
=
d
𝑥
𝜇
d
𝜆
k
μ
=
dλ
dx
μ
	​


Core Property / Normalisation: It is always null (lightlike):

𝑔
(
𝑘
,
𝑘
)
=
𝑔
𝜇
𝜈
𝑘
𝜇
𝑘
𝜈
=
𝑘
𝜇
𝑘
𝜇
=
0
g(k,k)=g
μν
	​

k
μ
k
ν
=k
μ
	​

k
μ
=0

4-Momentum (
𝑝
p
 or 
𝑘
k
) (Sec. 2.5.2, Eq. 2.185 & Sec. 3.5.5, Eq. 3.108)

In geometric optics, the 4-momentum is proportional to the wavevector:

𝑘
𝜇
=
(
𝐸
,
𝑘
⃗
)
with 
∥
𝑘
⃗
∥
=
𝐸
=
ℏ
𝜔
k
μ
=(E,
k
)with ∥
k
∥=E=ℏω

Observer Decomposition (Eq. 3.108):

𝑘
=
𝐸
(
𝑢
obs
+
𝑛
)
k=E(u
obs
	​

+n)

where 
𝑢
obs
u
obs
	​

 is the observer's 4-velocity, 
𝐸
E
 is the observed energy, and 
𝑛
n
 is a unit spacelike vector (
𝑔
(
𝑛
,
𝑛
)
=
1
g(n,n)=1
, 
𝑔
(
𝑢
obs
,
𝑛
)
=
0
g(u
obs
	​

,n)=0
) pointing in the direction the photon came from/is going.

Normalisation:

𝑔
(
𝑘
,
𝑘
)
=
0
(
since 
𝑚
=
0
)
g(k,k)=0(since m=0)

4. How Any Observer Measures Energy and Momentum (Sec. 3.5.5)

Given an observer moving with 4-velocity 
𝑢
obs
u
obs
	​

 and a particle (massive or photon) with 4-momentum 
𝑝
p
 (or 
𝑘
k
):

Energy measured by the observer:
Project the 4-momentum onto the observer's 4-velocity:

𝐸
=
−
𝑔
(
𝑢
obs
,
𝑝
)
=
−
𝑔
𝜇
𝜈
𝑢
obs
𝜇
𝑝
𝜈
E=−g(u
obs
	​

,p)=−g
μν
	​

u
obs
μ
	​

p
ν

(The minus sign is needed because 
𝑔
00
<
0
g
00
	​

<0
, ensuring 
𝐸
>
0
E>0
.)

Spatial 3-Momentum in the observer's rest space (Eq. 3.106):
Subtract the time part along 
𝑢
obs
u
obs
	​

:

(
3
)
𝑝
=
𝑝
−
𝐸
𝑢
obs
(3)
p=p−Eu
obs
	​


This vector is purely spacelike and strictly orthogonal to the observer: 
𝑔
(
(
3
)
𝑝
,
𝑢
obs
)
=
0
g(
(3)
p,u
obs
	​

)=0
.

Quick Cheat-Sheet Table
Property	Massive Particle (
𝑚
>
0
m>0
)	Photon (
𝑚
=
0
m=0
)
Worldline type	Timelike	Lightlike (null)
Natural parameter	Proper time 
𝜏
τ
	Affine parameter 
𝜆
λ

4-velocity 
𝑢
u
	
𝑢
𝜇
=
d
𝑥
𝜇
d
𝜏
=
𝛾
(
1
,
𝑣
⃗
)
u
μ
=
dτ
dx
μ
	​

=γ(1,
v
)
	Does not exist
4-velocity norm 
𝑔
(
𝑢
,
𝑢
)
g(u,u)
	
−
1
−1
	—
4-momentum	
𝑝
=
𝑚
𝑢
=
(
𝐸
,
𝑝
⃗
)
p=mu=(E,
p
	​

)
	
𝑘
=
d
𝑥
d
𝜆
=
𝐸
(
𝑢
obs
+
𝑛
)
k=
dλ
dx
	​

=E(u
obs
	​

+n)

Mass-shell norm	
𝑔
(
𝑝
,
𝑝
)
=
−
𝑚
2
g(p,p)=−m
2
	
𝑔
(
𝑘
,
𝑘
)
=
0
g(k,k)=0

Observed Energy	
𝐸
=
−
𝑔
(
𝑢
obs
,
𝑝
)
=
𝑚
𝛾
E=−g(u
obs
	​

,p)=mγ
	
𝐸
=
−
𝑔
(
𝑢
obs
,
𝑘
)
=
ℏ
𝜔
E=−g(u
obs
	​

,k)=ℏω

---

### User

so when we take the tangent vector to a lightlike geodesic followed by the photon, it is in fact k ?

---

### Model

Yes, absolutely!

For a photon, the tangent vector to its lightlike geodesic is the 4-momentum 
𝑘
k
 (often also called the wavevector):

𝑘
𝜇
=
d
𝑥
𝜇
d
𝜆
k
μ
=
dλ
dx
μ
	​


where 
𝜆
λ
 is an affine parameter.

Why we do this (and why it works):

For a massive particle, you have a two-step process:

First, you define the 4-velocity: 
𝑢
𝜇
=
d
𝑥
𝜇
d
𝜏
u
μ
=
dτ
dx
μ
	​

 (which has norm 
−
1
−1
).

Then, you scale it by the mass to get the 4-momentum: 
𝑝
𝜇
=
𝑚
𝑢
𝜇
p
μ
=mu
μ
.

For a photon, you cannot do this because:

𝑚
=
0
m=0
, so if you tried 
𝑝
𝜇
=
𝑚
𝑢
𝜇
p
μ
=mu
μ
, you would get 
0
0
.

d
𝜏
=
0
dτ=0
, so you cannot divide by 
d
𝜏
dτ
 to define a unit 
𝑢
𝜇
u
μ
.

The resolution:
For a lightlike curve, the affine parameter 
𝜆
λ
 along the geodesic is only defined up to an overall constant scaling:

𝜆
→
𝑎
𝜆
+
𝑏
λ→aλ+b

We simply choose the scale of the affine parameter 
𝜆
λ
 so that the tangent vector 
d
𝑥
𝜇
d
𝜆
dλ
dx
μ
	​

 directly matches the physical 4-momentum / wavevector of the photon:

𝑘
≡
d
𝑥
d
𝜆
k≡
dλ
dx
	​


That is why throughout the notes:

On p. 50 (Eq. 2.183) and p. 115 (Eq. 3.83): the tangent vector to a lightlike curve is denoted 
𝑘
k
.

On p. 121 (Eq. 3.105): an observer measures the photon's energy by directly contracting with its tangent vector: 
𝐸
=
−
𝑔
(
𝑢
obs
,
𝑘
)
E=−g(u
obs
	​

,k)
.

On p. 198 (Eq. 4.155): in the gravitational redshift section, the notes explicitly state: "Let 
𝑘
k
 be the tangent vector to the lightlike geodesics followed by the photon. ... 
ℏ
𝜔
(
𝑟
)
=
−
𝑔
(
𝑈
,
𝑘
)
ℏω(r)=−g(U,k)
."

So whenever you deal with photons and light rays, the tangent vector is 
𝑘
k
.

---

### User

write the 4-momentum of a photon in plain form, like every component

---

### Model

Here is the 4-momentum of a photon written out component by component in the two main coordinate systems used in the course:

1. In Flat Minkowski Spacetime (Cartesian Coordinates: 
𝑡
,
𝑥
,
𝑦
,
𝑧
t,x,y,z
)

(From Section 2.5.2, Eqs. 2.183–2.185)

Using 
𝑐
=
1
c=1
, the photon has energy 
𝐸
=
ℏ
𝜔
E=ℏω
. It moves along a 3D unit spatial direction vector 
𝑛
⃗
=
(
𝑛
𝑥
,
𝑛
𝑦
,
𝑛
𝑧
)
n
=(n
x
	​

,n
y
	​

,n
z
	​

)
 with 
𝑛
𝑥
2
+
𝑛
𝑦
2
+
𝑛
𝑧
2
=
1
n
x
2
	​

+n
y
2
	​

+n
z
2
	​

=1
:

𝑘
𝜇
=
(
𝑘
0


𝑘
1


𝑘
2


𝑘
3
)
=
(
𝐸


𝑘
𝑥


𝑘
𝑦


𝑘
𝑧
)
=
(
𝐸


𝐸
𝑛
𝑥


𝐸
𝑛
𝑦


𝐸
𝑛
𝑧
)
=
𝐸
(
1


𝑛
𝑥


𝑛
𝑦


𝑛
𝑧
)
k
μ
=
	​

k
0
k
1
k
2
k
3
	​

	​

=
	​

E
k
x
	​

k
y
	​

k
z
	​

	​

	​

=
	​

E
En
x
	​

En
y
	​

En
z
	​

	​

	​

=E
	​

1
n
x
	​

n
y
	​

n
z
	​

	​

	​


(Notice the null condition is satisfied: 
𝜂
(
𝑘
,
𝑘
)
=
−
(
𝑘
0
)
2
+
(
𝑘
1
)
2
+
(
𝑘
2
)
2
+
(
𝑘
3
)
2
=
−
𝐸
2
+
𝐸
2
(
𝑛
𝑥
2
+
𝑛
𝑦
2
+
𝑛
𝑧
2
)
=
0
η(k,k)=−(k
0
)
2
+(k
1
)
2
+(k
2
)
2
+(k
3
)
2
=−E
2
+E
2
(n
x
2
	​

+n
y
2
	​

+n
z
2
	​

)=0
.)

If it propagates along the 
𝑥
x
-axis:

𝑘
𝜇
=
(
𝐸


±
𝐸


0


0
)
k
μ
=
	​

E
±E
0
0
	​

	​


If it propagates along the 
𝑧
z
-axis (like the gravitational wave section 5.3.2, p. 246):

𝑘
𝜇
=
(
𝜔


0


0


𝜔
)
k
μ
=
	​

ω
0
0
ω
	​

	​


2. In Curved Spacetime: Schwarzschild Coordinates (
𝑡
,
𝑟
,
𝜃
,
𝜙
t,r,θ,ϕ
)

(From Section 4.3 and 4.5, restricted to the equatorial plane 
𝜃
=
𝜋
/
2
θ=π/2
)

Here, 
𝑘
𝜇
=
d
𝑥
𝜇
d
𝜆
k
μ
=
dλ
dx
μ
	​

. Using the conserved energy 
𝑒
e
 and angular momentum 
𝑙
l
 (Eqs. 4.70–4.71) and the radial equation (Eq. 4.179):

𝑘
𝜇
=
(
𝑘
𝑡


𝑘
𝑟


𝑘
𝜃


𝑘
𝜙
)
=
(
d
𝑡
d
𝜆


d
𝑟
d
𝜆


d
𝜃
d
𝜆


d
𝜙
d
𝜆
)
=
(
(
1
−
𝑅
𝑆
𝑟
)
−
1
𝑒


±
𝑒
2
−
𝑙
2
𝑟
2
(
1
−
𝑅
𝑆
𝑟
)


0


𝑙
𝑟
2
)
k
μ
=
	​

k
t
k
r
k
θ
k
ϕ
	​

	​

=
	​

dλ
dt
	​

dλ
dr
	​

dλ
dθ
	​

dλ
dϕ
	​

	​

	​

=
	​

(1−
r
R
S
	​

	​

)
−1
e
±
e
2
−
r
2
l
2
	​

(1−
r
R
S
	​

	​

)
	​

0
r
2
l
	​

	​

	​


The 
±
±
 sign on 
𝑘
𝑟
k
r
:

+
+
 for an outgoing photon (
d
𝑟
d
𝜆
>
0
dλ
dr
	​

>0
, moving away from the star).

−
−
 for an infalling photon (
d
𝑟
d
𝜆
<
0
dλ
dr
	​

<0
, falling toward the star).

3. Special Case: Radial Photon in Schwarzschild (
𝑙
=
0
l=0
)

(From Section 4.5.1, Eq. 4.142–4.143)

If the photon is moving purely radially (straight in or straight out), 
𝑙
=
0
l=0
, so:

𝑘
𝜇
=
(
𝑘
𝑡


𝑘
𝑟


𝑘
𝜃


𝑘
𝜙
)
=
(
(
1
−
𝑅
𝑆
𝑟
)
−
1
𝑒


±
𝑒


0


0
)
=
𝑒
(
𝑟
𝑟
−
𝑅
𝑆


±
1


0


0
)
k
μ
=
	​

k
t
k
r
k
θ
k
ϕ
	​

	​

=
	​

(1−
r
R
S
	​

	​

)
−1
e
±e
0
0
	​

	​

=e
	​

r−R
S
	​

r
	​

±1
0
0
	​

	​


(Notice again: as 
𝑟
→
∞
r→∞
, 
𝑘
𝜇
→
(
𝑒
,
±
𝑒
,
0
,
0
)
𝑇
k
μ
→(e,±e,0,0)
T
, exactly recovering the flat-space Minkowski components above!)

---

### User

and so you can rewrite each k as dx^mu/dlambda ?

---

### Model

Yes, absolutely! That is the literal mathematical definition of the 4-momentum components:

𝑘
𝜇
≡
d
𝑥
𝜇
d
𝜆
k
μ
≡
dλ
dx
μ
	​


So for every individual coordinate index 
𝜇
∈
{
0
,
1
,
2
,
3
}
μ∈{0,1,2,3}
, you can always replace 
𝑘
𝜇
k
μ
 by the derivative of that coordinate along the photon's path:

𝑘
0
=
d
𝑥
0
d
𝜆
(
in 
(
𝑡
,
𝑟
,
𝜃
,
𝜙
)
 coordinates: 
𝑘
𝑡
=
d
𝑡
d
𝜆
)
k
0
=
dλ
dx
0
	​

(in (t,r,θ,ϕ) coordinates: k
t
=
dλ
dt
	​

)

𝑘
1
=
d
𝑥
1
d
𝜆
(
or 
𝑘
𝑟
=
d
𝑟
d
𝜆
)
k
1
=
dλ
dx
1
	​

(or k
r
=
dλ
dr
	​

)

𝑘
2
=
d
𝑥
2
d
𝜆
(
or 
𝑘
𝜃
=
d
𝜃
d
𝜆
)
k
2
=
dλ
dx
2
	​

(or k
θ
=
dλ
dθ
	​

)

𝑘
3
=
d
𝑥
3
d
𝜆
(
or 
𝑘
𝜙
=
d
𝜙
d
𝜆
)
k
3
=
dλ
dx
3
	​

(or k
ϕ
=
dλ
dϕ
	​

)

How this connects everything in the notes:

Look at how the author constantly swaps between 
𝑘
𝜇
k
μ
 and 
d
𝑥
𝜇
d
𝜆
dλ
dx
μ
	​

 throughout Chapters 3, 4, and 5:

Lightlike Condition (Section 3.5.1, Eq. 3.83):

𝑔
(
𝑘
,
𝑘
)
=
𝑔
𝜇
𝜈
𝑘
𝜇
𝑘
𝜈
=
𝑔
𝜇
𝜈
d
𝑥
𝜇
d
𝜆
d
𝑥
𝜈
d
𝜆
=
0
g(k,k)=g
μν
	​

k
μ
k
ν
=g
μν
	​

dλ
dx
μ
	​

dλ
dx
ν
	​

=0

Calculating Travel Time & Deflection (Section 4.5.3, Eq. 4.166):
When the author needs 
d
𝑟
d
𝑡
dt
dr
	​

, he uses the chain rule to rewrite it as a ratio of components of 
𝑘
k
:

d
𝑟
d
𝑡
=
d
𝑟
d
𝜆
d
𝑡
d
𝜆
=
𝑘
𝑟
𝑘
𝑡
dt
dr
	​

=
dλ
dt
	​

dλ
dr
	​

	​

=
k
t
k
r
	​


(Eq. 4.166 literally writes: 
d
𝑟
d
𝑡
∣
in
=
𝑘
in
1
𝑘
in
0
≃
1
dt
dr
	​

	​

in
	​

=
k
in
0
	​

k
in
1
	​

	​

≃1
!)

In Cosmology (Section 6.1.3, Eq. 6.46):

𝑘
0
=
d
𝜂
d
𝜆
=
𝐸
𝑎
k
0
=
dλ
dη
	​

=
a
E
	​


So yes—
𝑘
𝜇
k
μ
 and 
d
𝑥
𝜇
d
𝜆
dλ
dx
μ
	​

 are completely interchangeable, because 
𝑘
𝜇
k
μ
 is simply the components of the tangent vector to the photon's worldline.

---

### User

so not even bcs of the relativistic speed, but photons coming nearby stars are blueshifted/redshifted ?
does that mean a static star that doesnt move away from us would still redshift outgoing photons ?

---

### Model

YES, exactly! That is one of the most famous and mind-bending predictions of General Relativity: Gravitational Redshift (Section 4.5.2, p. 198–199, and also Section 2.8.2).

Even if a star is completely stationary relative to us (zero Doppler effect, no relative motion at all):

Any photon climbing out of the star’s gravitational well arrives at our telescopes REDSHIFTED.

The Two Ways to Understand Why:
1. The Energy / Potential Well Picture (Intuitive)

Light has energy 
𝐸
=
ℎ
𝜈
E=hν
.

To escape a star, the photon must "climb" out of the star's gravitational potential well (it is fighting gravity).

As it climbs outward to a larger radius 
𝑟
r
, it loses gravitational potential energy.

Because a photon cannot slow down (its speed is always 
𝑐
c
), the only way it can lose energy is by lowering its frequency (
𝜈
ν
 decreases):

𝐸
received
<
𝐸
emitted
⟹
𝜈
received
<
𝜈
emitted
⟹
𝜆
received
>
𝜆
emitted
(
Redshift!
)
E
received
	​

<E
emitted
	​

⟹ν
received
	​

<ν
emitted
	​

⟹λ
received
	​

>λ
emitted
	​

(Redshift!)

2. The Gravitational Time Dilation Picture (Geometric / Exact GR)

As shown in Section 4.5.2, clocks run slower where gravity is stronger (closer to the star).

Suppose an atom on the star's surface emits wave peaks at a rate of 1 per second according to its local clock.

Because clocks on the surface run slower than clocks far away on Earth, an observer on Earth sees those peaks arriving spaced out over a longer time interval.

Longer period between peaks 
⟹
⟹
 lower frequency measured on Earth 
⟹
⟹
 redshift!

The Formula from the Notes (Eq. 4.159, p. 198)

If a photon is emitted at radius 
𝑟
1
r
1
	​

 (e.g. the surface of the star) and received at 
𝑟
2
>
𝑟
1
r
2
	​

>r
1
	​

 (e.g. Earth, or 
𝑟
2
→
∞
r
2
	​

→∞
):

𝜔
(
𝑟
1
)
𝜔
(
𝑟
2
)
=
1
−
𝑅
𝑆
/
𝑟
2
1
−
𝑅
𝑆
/
𝑟
1
ω(r
2
	​

)
ω(r
1
	​

)
	​

=
1−R
S
	​

/r
1
	​

1−R
S
	​

/r
2
	​

	​

	​


For an observer far away (
𝑟
2
→
∞
r
2
	​

→∞
):

𝜔
Earth
=
𝜔
star
1
−
𝑅
𝑆
𝑅
⋆
ω
Earth
	​

=ω
star
	​

1−
R
⋆
	​

R
S
	​

	​

	​


Since 
1
−
𝑅
𝑆
𝑅
⋆
<
1
1−
R
⋆
	​

R
S
	​

	​

<1
, we always have:

𝜔
Earth
<
𝜔
star
(frequency drops 
⟹
redshift!)
ω
Earth
	​

<ω
star
	​

(frequency drops ⟹redshift!)

And the reverse is true too (Blueshift):

If you drop a flashlight down toward a black hole or star, an observer sitting at the bottom will measure the incoming photons to be blueshifted (they gain energy as they fall into the gravitational well).

(This was tested in a laboratory on Earth over a height of just 22.5 meters in the famous Pound-Rebka experiment in 1960, cited as reference [20] on p. 80 of your notes!)

---

### User

but it means then that the signal we get from star, even our own sun, is redshifter !? by how much ? like can this be neglected, or is it really causing issues with astronomy for exampl ?

---

### Model

Yes, every single photon leaving the Sun arrives on Earth gravitationally redshifted!

Let's plug in the numbers from page 8 of your notes to see by how much:

1. How big is the effect for our Sun?

From page 8:

Sun’s mass: 
𝑀
⊙
≃
2
×
10
30
 kg
⟹
𝑅
𝑆
=
2
𝐺
𝑀
⊙
𝑐
2
≃
3
 km
M
⊙
	​

≃2×10
30
 kg⟹R
S
	​

=
c
2
2GM
⊙
	​

	​

≃3 km

Sun’s radius: 
𝑅
⊙
≃
7
×
10
5
 km
=
700,000
 km
R
⊙
	​

≃7×10
5
 km=700,000 km

Using the weak-field formula from Eq. (4.162) (p. 199):

𝑧
=
Δ
𝜆
𝜆
≃
𝑅
𝑆
2
𝑅
⊙
=
𝐺
𝑀
⊙
𝑅
⊙
𝑐
2
z=
λ
Δλ
	​

≃
2R
⊙
	​

R
S
	​

	​

=
R
⊙
	​

c
2
GM
⊙
	​

	​


Plugging in the numbers:

𝑧
⊙
≃
3
 km
2
×
700,000
 km
≈
2
×
10
−
6
=
0.0002
%
z
⊙
	​

≃
2×700,000 km
3 km
	​

≈2×10
−6
=0.0002%

In terms of wavelength: a green photon with 
𝜆
=
500
 nm
λ=500 nm
 is shifted by only 
0.001
 nm
0.001 nm
 (about 1 picometer) toward the red!

In terms of apparent velocity: 
𝑣
≈
𝑐
𝑧
≈
636
 m/s
≈
0.64
 km/s
v≈cz≈636 m/s≈0.64 km/s
.

2. Can it be neglected, or does it cause issues in astronomy?

It depends completely on what kind of object you are looking at and what kind of astronomy you are doing:

A. For the Sun and normal stars: It was hard to detect, but matters for precision astronomy!

For basic photography or everyday spectroscopy, 
2
×
10
−
6
2×10
−6
 is tiny and can be neglected.

The historical struggle: Einstein predicted this in 1911, but for decades astronomers couldn't measure it cleanly on the Sun because convection currents (hot gas boiling up at 
∼
1
 km/s
∼1 km/s
) created regular Doppler shifts that completely masked the tiny 
0.64
 km/s
0.64 km/s
 gravitational redshift! It took until the 1960s to measure it reliably.

Modern Exoplanet Hunting: Today, astronomers detect exoplanets by measuring the tiny "wobble" (Doppler shift) of a star caused by an orbiting planet. High-precision spectrographs (like HARPS or ESPRESSO) can measure radial velocities down to 
10
 cm/s
10 cm/s
! At that extreme precision, the star's constant gravitational redshift (
600,000
 cm/s
600,000 cm/s
) is massive compared to the measurement error—it must be precisely modeled and subtracted!

B. For White Dwarfs & Neutron Stars: It is HUGE and cannot be neglected!

If you compress that same solar mass into a much smaller radius 
𝑅
⋆
R
⋆
	​

, the redshift 
𝑧
∝
𝑀
/
𝑅
z∝M/R
 shoots up dramatically:

White Dwarf (e.g. Sirius B):
Radius is about the size of Earth (
𝑅
∼
6,000
 km
R∼6,000 km
).

𝑧
≈
3
 km
2
×
6,000
 km
≈
2.5
×
10
−
4
(
equivalent to 
𝑣
≈
75
 km/s
!
)
z≈
2×6,000 km
3 km
	​

≈2.5×10
−4
(equivalent to v≈75 km/s!)

This was measured back in 1925 and was the first astrophysical confirmation of gravitational redshift.

Neutron Star:
Radius is only 
𝑅
∼
10
 km
≈
3.3
𝑅
𝑆
R∼10 km≈3.3R
S
	​

!

𝑧
=
(
1
−
𝑅
𝑆
𝑅
)
−
1
/
2
−
1
≈
(
1
−
1
3.3
)
−
1
/
2
−
1
≈
0.20
(
20
%
 redshift!
)
z=(1−
R
R
S
	​

	​

)
−1/2
−1≈(1−
3.3
1
	​

)
−1/2
−1≈0.20(20% redshift!)

Spectral lines are shifted dramatically into the red. Astronomers use this huge redshift to directly measure the ratio 
𝑀
/
𝑅
M/R
 of neutron stars to constrain the equation of state of nuclear matter (as mentioned on p. 207 of the notes)!

C. For GPS Satellites orbiting Earth: Real-world engineering impact!

Clocks on GPS satellites (20,000 km altitude) experience weaker gravity than clocks on Earth's surface.

Due to gravitational redshift / time dilation, GPS satellite clocks tick faster by about 45 microseconds every day compared to ground clocks.

If engineers didn't correct for this General Relativistic redshift, your GPS location would drift by about 10 km per day, making the entire system useless within hours!

---

### User

right before 4.165, why is k^1_in ~ -1 ?

---

### Model

(Note: the notes write 
𝑘
in
1
≃
−
𝑒
k
in
1
	​

≃−e
, not 
−
1
−1
—see line 8 of p. 199. If 
𝑒
=
1
e=1
, then it's 
−
1
−1
.)

Here is why 
𝑘
in
1
=
d
𝑟
d
𝜆
≃
−
𝑒
k
in
1
	​

=
dλ
dr
	​

≃−e
:

1. The radial equation in the limit 
𝑟
→
∞
r→∞

Look at the Master Equation for a photon (
𝜀
=
0
ε=0
) from Eq. (4.75) (or Eq. 4.179, p. 202):

1
2
(
d
𝑟
d
𝜆
)
2
+
𝑉
eff
(
𝑟
)
=
𝑒
2
2
2
1
	​

(
dλ
dr
	​

)
2
+V
eff
	​

(r)=
2
e
2
	​


where:

𝑉
eff
(
𝑟
)
=
𝑙
2
2
𝑟
2
−
𝑅
𝑆
𝑙
2
2
𝑟
3
V
eff
	​

(r)=
2r
2
l
2
	​

−
2r
3
R
S
	​

l
2
	​


Now, take the photon infinitely far away initially (
𝑟
=
𝑟
in
→
+
∞
r=r
in
	​

→+∞
):

lim
⁡
𝑟
→
∞
𝑙
2
2
𝑟
2
=
0
lim
r→∞
	​

2r
2
l
2
	​

=0

lim
⁡
𝑟
→
∞
𝑅
𝑆
𝑙
2
2
𝑟
3
=
0
lim
r→∞
	​

2r
3
R
S
	​

l
2
	​

=0

So far from the star, the effective potential drops to zero: 
𝑉
eff
(
𝑟
in
)
≃
0
V
eff
	​

(r
in
	​

)≃0
.

Plugging that into the master equation:

1
2
(
d
𝑟
d
𝜆
)
2
+
0
≃
𝑒
2
2
⟹
(
d
𝑟
d
𝜆
)
2
≃
𝑒
2
⟹
d
𝑟
d
𝜆
≃
±
𝑒
2
1
	​

(
dλ
dr
	​

)
2
+0≃
2
e
2
	​

⟹(
dλ
dr
	​

)
2
≃e
2
⟹
dλ
dr
	​

≃±e

2. Why the minus sign (
−
𝑒
−e
)?

Remember what 
𝑟
r
 is: it is the distance from the star.

The photon is infalling (coming from infinity toward the star to be scattered).

As it travels along its trajectory, its distance 
𝑟
r
 to the star is decreasing:

d
𝑟
d
𝜆
<
0
dλ
dr
	​

<0

Since 
𝑘
1
≡
d
𝑟
d
𝜆
k
1
≡
dλ
dr
	​

, it must be negative:

𝑘
in
1
=
d
𝑟
d
𝜆
∣
in
≃
−
𝑒
k
in
1
	​

=
dλ
dr
	​

	​

in
	​

≃−e

3. Link to Eq. (4.166): Why 
d
𝑟
d
𝑡
≃
−
1
dt
dr
	​

≃−1
?

From the conserved energy (Eq. 4.70), far from the star (
𝑟
→
∞
r→∞
):

𝑒
=
(
1
−
𝑅
𝑆
𝑟
)
d
𝑡
d
𝜆
⟹
𝑘
in
0
=
d
𝑡
d
𝜆
∣
in
≃
𝑒
e=(1−
r
R
S
	​

	​

)
dλ
dt
	​

⟹k
in
0
	​

=
dλ
dt
	​

	​

in
	​

≃e

So the coordinate speed of the light ray coming in from infinity is:

d
𝑟
d
𝑡
=
𝑘
in
1
𝑘
in
0
≃
−
𝑒
𝑒
=
−
1
(
speed of light 
𝑐
=
1
 pointing inward!
)
dt
dr
	​

=
k
in
0
	​

k
in
1
	​

	​

≃
e
−e
	​

=−1(speed of light c=1 pointing inward!)

(In Eq. 4.166, the author drops the minus sign or implicitly takes 
∣
𝑘
1
/
𝑘
0
∣
≃
1
∣k
1
/k
0
∣≃1
 because only the magnitude is needed to relate 
d
𝜙
/
d
𝑡
dϕ/dt
 to 
d
𝜙
/
d
𝑟
dϕ/dr
.)

---

### User

so the phi derivative aswell should be negative right ?

---

### Model

Yes! You are completely right. There is a sign inconsistency in the text between lines 10 and 11 on page 199.

Here is what happens if you track the signs carefully:

1. Geometry of the Infalling Light Ray (Fig. 4.10)

Look at Figure 4.10 on page 200:

The photon comes in from the far right (
𝑥
→
+
∞
x→+∞
) at a constant height 
𝑦
≃
𝑏
>
0
y≃b>0
.

The star is at the origin 
(
0
,
0
)
(0,0)
.

In polar coordinates:

tan
⁡
𝜙
=
𝑦
𝑥
⟹
𝜙
≃
𝑦
𝑥
tanϕ=
x
y
	​

⟹ϕ≃
x
y
	​


As the photon moves left (infalling, 
d
𝑥
<
0
dx<0
 and 
d
𝑟
<
0
dr<0
):

𝑥
x
 goes from 
+
∞
→
0
+∞→0
.

Since 
𝑥
x
 is decreasing in the denominator, the angle 
𝜙
ϕ
 is actually INCREASING:

𝜙
→
0
+
 as 
𝑥
→
+
∞
,
and 
𝜙
→
𝜋
2
 as 
𝑥
→
0
ϕ→0
+
 as x→+∞,and ϕ→
2
π
	​

 as x→0

Therefore:

d
𝜙
d
𝑡
>
0
dt
dϕ
	​

>0

(This is also obvious from angular momentum 
𝑙
=
𝑟
2
d
𝜙
d
𝜆
>
0
l=r
2
dλ
dϕ
	​

>0
, so 
𝜙
ϕ
 must increase as time progresses!)

2. Differentiating 
𝑦
=
𝑟
sin
⁡
𝜙
≃
𝑟
𝜙
y=rsinϕ≃rϕ

At the start of the trajectory, the photon travels horizontally along the line 
𝑦
=
const
=
𝑦
in
y=const=y
in
	​

:

𝑦
in
≃
𝑟
𝜙
=
const
y
in
	​

≃rϕ=const

Differentiating with respect to time 
𝑡
t
:

d
𝑦
in
d
𝑡
=
0
⟹
d
𝑟
d
𝑡
𝜙
+
𝑟
d
𝜙
d
𝑡
=
0
dt
dy
in
	​

	​

=0⟹
dt
dr
	​

ϕ+r
dt
dϕ
	​

=0


⟹
d
𝜙
d
𝑡
=
−
𝜙
𝑟
d
𝑟
d
𝑡
⟹
dt
dϕ
	​

=−
r
ϕ
	​

dt
dr
	​


Now substitute 
𝜙
≃
𝑦
in
𝑟
ϕ≃
r
y
in
	​

	​

 and 
d
𝑟
d
𝑡
≃
−
1
dt
dr
	​

≃−1
 (infalling):

d
𝜙
d
𝑡
≃
−
𝑦
in
𝑟
2
(
−
1
)
=
+
𝑦
in
𝑟
2
dt
dϕ
	​

≃−
r
2
y
in
	​

	​

(−1)=+
r
2
y
in
	​

	​


So 
d
𝜙
d
𝑡
dt
dϕ
	​

 is positive—which is why Eq. (4.165) has a positive sign!

3. What the notes wrote wrong:

In the notes right after Eq. (4.165), the author writes:

"where we used that: 
d
𝑟
d
𝑡
∣
in
=
𝑘
in
1
𝑘
in
0
≃
1
dt
dr
	​

	​

in
	​

=
k
in
0
	​

k
in
1
	​

	​

≃1
" (Eq. 4.166)

The author wrote 
d
𝑟
d
𝑡
≃
1
dt
dr
	​

≃1
 by taking the absolute value / speed of light 
∣
𝑣
∣
=
1
∣v∣=1
, instead of the directed velocity 
d
𝑟
d
𝑡
≃
−
1
dt
dr
	​

≃−1
.

Then, two lines down in Eq. (4.169):

d
𝜙
d
𝑟
∣
in
≃
𝑏
𝑟
in
2
dr
dϕ
	​

	​

in
	​

≃
r
in
2
	​

b
	​


Here 
d
𝜙
d
𝑟
=
d
𝜙
/
d
𝑡
d
𝑟
/
d
𝑡
=
+
𝑏
/
𝑟
2
−
1
=
−
𝑏
𝑟
2
dr
dϕ
	​

=
dr/dt
dϕ/dt
	​

=
−1
+b/r
2
	​

=−
r
2
b
	​

!

The author dropped this minus sign in Eq. (4.169) (again treating 
d
𝑟
dr
 as the step size 
∣
𝑑
𝑟
∣
∣dr∣
), but then had to manually put a minus sign back in Eq. (4.109) (
d
𝑟
d
𝜙
=
−
…
dϕ
dr
	​

=−…
) to make the Binet substitution work!

So your sign radar is 100% accurate: the author was sloppy with minus signs between Eqs. (4.165)–(4.169) by taking absolute magnitudes.

---

### User

a bit of guidance for 4.170

---

### Model

Deriving Eq. (4.170) uses the exact same trick we saw earlier for massive particles (Eq. 4.111), but adapted to photons using Binet's variable:

𝑢
≡
𝑏
𝑟
u≡
r
b
	​


Here is the step-by-step roadmap:

Step 1: Start from the Photon Master Equation

For a photon, 
𝜀
=
0
ε=0
 in the master equation (Eq. 4.75 / Eq. 4.179):

1
2
(
d
𝑟
d
𝜆
)
2
+
𝑉
eff
(
𝑟
)
=
𝑒
2
2
2
1
	​

(
dλ
dr
	​

)
2
+V
eff
	​

(r)=
2
e
2
	​


where from Eq. (4.138):

𝑉
eff
(
𝑟
)
=
𝑙
2
2
𝑟
2
−
𝑅
𝑆
𝑙
2
2
𝑟
3
V
eff
	​

(r)=
2r
2
l
2
	​

−
2r
3
R
S
	​

l
2
	​


Multiply by 
2
2
:

(
d
𝑟
d
𝜆
)
2
+
𝑙
2
𝑟
2
−
𝑅
𝑆
𝑙
2
𝑟
3
=
𝑒
2
(
dλ
dr
	​

)
2
+
r
2
l
2
	​

−
r
3
R
S
	​

l
2
	​

=e
2

Step 2: Switch the Derivative from 
𝜆
λ
 to 
𝜙
ϕ

Use angular momentum conservation:

d
𝜙
d
𝜆
=
𝑙
𝑟
2
dλ
dϕ
	​

=
r
2
l
	​


By the chain rule:

d
𝑟
d
𝜆
=
d
𝑟
d
𝜙
d
𝜙
d
𝜆
=
𝑙
𝑟
2
d
𝑟
d
𝜙
dλ
dr
	​

=
dϕ
dr
	​

dλ
dϕ
	​

=
r
2
l
	​

dϕ
dr
	​


Plug this back into the equation from Step 1:

𝑙
2
𝑟
4
(
d
𝑟
d
𝜙
)
2
+
𝑙
2
𝑟
2
−
𝑅
𝑆
𝑙
2
𝑟
3
=
𝑒
2
r
4
l
2
	​

(
dϕ
dr
	​

)
2
+
r
2
l
2
	​

−
r
3
R
S
	​

l
2
	​

=e
2

Divide the entire equation by 
𝑙
2
l
2
, and remember that by definition the impact parameter is 
𝑏
=
𝑙
𝑒
⟹
𝑒
2
𝑙
2
=
1
𝑏
2
b=
e
l
	​

⟹
l
2
e
2
	​

=
b
2
1
	​

:

1
𝑟
4
(
d
𝑟
d
𝜙
)
2
+
1
𝑟
2
−
𝑅
𝑆
𝑟
3
=
1
𝑏
2
r
4
1
	​

(
dϕ
dr
	​

)
2
+
r
2
1
	​

−
r
3
R
S
	​

	​

=
b
2
1
	​


Step 3: Substitute Binet’s Variable 
𝑢
=
𝑏
𝑟
u=
r
b
	​


From 
𝑢
=
𝑏
𝑟
⟹
𝑟
=
𝑏
𝑢
u=
r
b
	​

⟹r=
u
b
	​

:

d
𝑟
d
𝜙
=
−
𝑏
𝑢
2
d
𝑢
d
𝜙
dϕ
dr
	​

=−
u
2
b
	​

dϕ
du
	​


Now substitute 
𝑟
r
 and 
d
𝑟
d
𝜙
dϕ
dr
	​

 into the equation:

The first term:

1
𝑟
4
(
d
𝑟
d
𝜙
)
2
=
𝑢
4
𝑏
4
(
−
𝑏
𝑢
2
d
𝑢
d
𝜙
)
2
=
𝑢
4
𝑏
4
𝑏
2
𝑢
4
(
d
𝑢
d
𝜙
)
2
=
1
𝑏
2
(
d
𝑢
d
𝜙
)
2
r
4
1
	​

(
dϕ
dr
	​

)
2
=
b
4
u
4
	​

(−
u
2
b
	​

dϕ
du
	​

)
2
=
b
4
u
4
	​

u
4
b
2
	​

(
dϕ
du
	​

)
2
=
b
2
1
	​

(
dϕ
du
	​

)
2

The second term: 
1
𝑟
2
=
𝑢
2
𝑏
2
r
2
1
	​

=
b
2
u
2
	​


The third term: 
−
𝑅
𝑆
𝑟
3
=
−
𝑅
𝑆
𝑢
3
𝑏
3
−
r
3
R
S
	​

	​

=−R
S
	​

b
3
u
3
	​


Our equation becomes:

1
𝑏
2
(
d
𝑢
d
𝜙
)
2
+
𝑢
2
𝑏
2
−
𝑅
𝑆
𝑢
3
𝑏
3
=
1
𝑏
2
b
2
1
	​

(
dϕ
du
	​

)
2
+
b
2
u
2
	​

−
b
3
R
S
	​

u
3
	​

=
b
2
1
	​


Multiply through by 
𝑏
2
b
2
:

(
d
𝑢
d
𝜙
)
2
+
𝑢
2
−
𝑅
𝑆
𝑏
𝑢
3
=
1
(
dϕ
du
	​

)
2
+u
2
−
b
R
S
	​

	​

u
3
=1

Step 4: Differentiate with respect to 
𝜙
ϕ

Just like we did for Eq. (4.111), take 
d
d
𝜙
dϕ
d
	​

 of both sides (using the chain rule 
d
d
𝜙
=
d
𝑢
d
𝜙
d
d
𝑢
dϕ
d
	​

=
dϕ
du
	​

du
d
	​

):

2
(
d
𝑢
d
𝜙
)
d
2
𝑢
d
𝜙
2
+
2
𝑢
(
d
𝑢
d
𝜙
)
−
3
𝑅
𝑆
𝑏
𝑢
2
(
d
𝑢
d
𝜙
)
=
0
2(
dϕ
du
	​

)
dϕ
2
d
2
u
	​

+2u(
dϕ
du
	​

)−
b
3R
S
	​

	​

u
2
(
dϕ
du
	​

)=0

Divide out 
2
d
𝑢
d
𝜙
2
dϕ
du
	​

:

d
2
𝑢
d
𝜙
2
+
𝑢
−
3
𝑅
𝑆
2
𝑏
𝑢
2
=
0
dϕ
2
d
2
u
	​

+u−
2b
3R
S
	​

	​

u
2
=0

Move the 
𝑢
2
u
2
 term to the right-hand side:

d
2
𝑢
d
𝜙
2
+
𝑢
=
3
𝑅
𝑆
2
𝑏
𝑢
2
dϕ
2
d
2
u
	​

+u=
2b
3R
S
	​

	​

u
2

And that is literally Eq. (4.170)!

---

### User

4.174, why the 1/3 in front of the non homog solution ?

---

### Model

That factor of 
1
/
3
1/3
 comes from inverting the differential operator 
(
d
2
d
𝜙
2
+
1
)
(
dϕ
2
d
2
	​

+1)
 on the 
cos
⁡
(
2
𝜙
)
cos(2ϕ)
 term!

Here is the exact step-by-step:

Step 1: Write the ODE for 
𝑢
1
(
𝜙
)
u
1
	​

(ϕ)
 (Eq. 4.173)

From Eq. (4.173):

d
2
𝑢
1
d
𝜙
2
+
𝑢
1
=
3
𝑅
𝑆
2
𝑏
sin
⁡
2
𝜙
dϕ
2
d
2
u
1
	​

	​

+u
1
	​

=
2b
3R
S
	​

	​

sin
2
ϕ

Use the standard trig identity 
sin
⁡
2
𝜙
=
1
−
cos
⁡
(
2
𝜙
)
2
sin
2
ϕ=
2
1−cos(2ϕ)
	​

:

d
2
𝑢
1
d
𝜙
2
+
𝑢
1
=
3
𝑅
𝑆
4
𝑏
(
1
−
cos
⁡
(
2
𝜙
)
)
=
3
𝑅
𝑆
4
𝑏
⏟
Part 1
−
3
𝑅
𝑆
4
𝑏
cos
⁡
(
2
𝜙
)
⏟
Part 2
dϕ
2
d
2
u
1
	​

	​

+u
1
	​

=
4b
3R
S
	​

	​

(1−cos(2ϕ))=
Part 1
4b
3R
S
	​

	​

	​

	​

−
Part 2
4b
3R
S
	​

	​

cos(2ϕ)
	​

	​


Step 2: Find a particular solution for each part

For the constant Part 1 (
3
𝑅
𝑆
4
𝑏
4b
3R
S
	​

	​

):
Try a constant 
𝑢
part
,
1
=
𝐶
u
part,1
	​

=C
.
Then 
0
+
𝐶
=
3
𝑅
𝑆
4
𝑏
⟹
𝐶
=
3
𝑅
𝑆
4
𝑏
0+C=
4b
3R
S
	​

	​

⟹C=
4b
3R
S
	​

	​

.

For the oscillatory Part 2 (
−
3
𝑅
𝑆
4
𝑏
cos
⁡
(
2
𝜙
)
−
4b
3R
S
	​

	​

cos(2ϕ)
):
Try 
𝑢
part
,
2
=
𝐷
cos
⁡
(
2
𝜙
)
u
part,2
	​

=Dcos(2ϕ)
.
Differentiate twice:

d
2
d
𝜙
2
[
𝐷
cos
⁡
(
2
𝜙
)
]
=
−
4
𝐷
cos
⁡
(
2
𝜙
)
dϕ
2
d
2
	​

[Dcos(2ϕ)]=−4Dcos(2ϕ)

Plug into the left-hand side 
(
d
2
d
𝜙
2
+
1
)
𝑢
(
dϕ
2
d
2
	​

+1)u
:

−
4
𝐷
cos
⁡
(
2
𝜙
)
+
𝐷
cos
⁡
(
2
𝜙
)
=
−
3
𝐷
cos
⁡
(
2
𝜙
)
−4Dcos(2ϕ)+Dcos(2ϕ)=−3Dcos(2ϕ)

Match this to the RHS (
−
3
𝑅
𝑆
4
𝑏
cos
⁡
(
2
𝜙
)
−
4b
3R
S
	​

	​

cos(2ϕ)
):

−
3
𝐷
=
−
3
𝑅
𝑆
4
𝑏
⟹
𝐷
=
𝑅
𝑆
4
𝑏
=
1
3
(
3
𝑅
𝑆
4
𝑏
)
−3D=−
4b
3R
S
	​

	​

⟹D=
4b
R
S
	​

	​

=
3
1
	​

(
4b
3R
S
	​

	​

)

(There is your 
1
/
3
1/3
! It comes from 
−
4
+
1
=
−
3
−4+1=−3
.)

Step 3: Put the particular solutions together

𝑢
part
(
𝜙
)
=
𝑢
part
,
1
+
𝑢
part
,
2
=
3
𝑅
𝑆
4
𝑏
+
𝑅
𝑆
4
𝑏
cos
⁡
(
2
𝜙
)
=
3
𝑅
𝑆
4
𝑏
(
1
+
1
3
cos
⁡
(
2
𝜙
)
)
u
part
	​

(ϕ)=u
part,1
	​

+u
part,2
	​

=
4b
3R
S
	​

	​

+
4b
R
S
	​

	​

cos(2ϕ)=
4b
3R
S
	​

	​

(1+
3
1
	​

cos(2ϕ))

Adding the homogeneous solution 
𝐴
sin
⁡
𝜙
+
𝐵
cos
⁡
𝜙
Asinϕ+Bcosϕ
:

𝑢
1
(
𝜙
)
=
3
𝑅
𝑆
4
𝑏
(
1
+
1
3
cos
⁡
(
2
𝜙
)
)
+
𝐴
sin
⁡
𝜙
+
𝐵
cos
⁡
𝜙
u
1
	​

(ϕ)=
4b
3R
S
	​

	​

(1+
3
1
	​

cos(2ϕ))+Asinϕ+Bcosϕ

Imposing the initial condition 
𝑢
1
(
0
)
=
0
u
1
	​

(0)=0
:

𝑢
1
(
0
)
=
3
𝑅
𝑆
4
𝑏
(
1
+
1
3
)
+
𝐵
=
3
𝑅
𝑆
4
𝑏
(
4
3
)
+
𝐵
=
𝑅
𝑆
𝑏
+
𝐵
=
0
⟹
𝐵
=
−
𝑅
𝑆
𝑏
u
1
	​

(0)=
4b
3R
S
	​

	​

(1+
3
1
	​

)+B=
4b
3R
S
	​

	​

(
3
4
	​

)+B=
b
R
S
	​

	​

+B=0⟹B=−
b
R
S
	​

	​


(And 
𝐴
=
0
A=0
 as explained in footnote 3).
Putting 
𝐵
=
−
𝑅
𝑆
𝑏
B=−
b
R
S
	​

	​

 into 
𝑢
1
(
𝜙
)
u
1
	​

(ϕ)
 gives Eq. (4.174):

𝑢
1
(
𝜙
)
=
3
𝑅
𝑆
4
𝑏
(
1
+
1
3
cos
⁡
(
2
𝜙
)
)
−
𝑅
𝑆
𝑏
cos
⁡
𝜙
u
1
	​

(ϕ)=
4b
3R
S
	​

	​

(1+
3
1
	​

cos(2ϕ))−
b
R
S
	​

	​

cosϕ

---

### User

what does u represents in here ? im a bit confused by that

---

### Model

It is very easy to get confused here because the letter 
𝑢
u
 is overloaded in the notes!

In this section (Section 4.5.3, pages 200–201), 
𝑢
u
 is NOT a 4-velocity. It is Binet's variable, defined right above Eq. (4.170):

𝑢
≡
𝑏
𝑟
u≡
r
b
	​


where:

𝑟
r
 is the radial distance from the star to the photon.

𝑏
b
 is the impact parameter (the closest distance the photon would pass if it traveled in a straight line, which is a constant length).

What does 
𝑢
(
𝜙
)
u(ϕ)
 represent physically?

Since 
𝑟
r
 is in the denominator, 
𝑢
u
 is just the inverse of the distance to the star (scaled by 
𝑏
b
 to make it a dimensionless number):

When the photon is infinitely far away (
𝑟
→
∞
r→∞
):

𝑢
=
𝑏
∞
=
0
u=
∞
b
	​

=0

At the very start of its journey (
𝜙
→
0
ϕ→0
 incoming): 
𝑢
(
0
)
=
0
u(0)=0
.

At the very end of its journey after escaping (
𝜙
→
𝜋
+
𝛼
ϕ→π+α
 outgoing): 
𝑢
(
𝜋
+
𝛼
)
=
0
u(π+α)=0
.
(This is why Eq. 4.175 finds the deflection angle 
𝛼
α
 simply by solving 
𝑢
=
0
u=0
!)

When the photon is closest to the star (
𝑟
=
𝑟
ˉ
≃
𝑏
r=
r
ˉ
≃b
):

𝑢
=
𝑏
𝑟
ˉ
≈
1
u=
r
ˉ
b
	​

≈1


𝑢
u
 reaches its maximum value here.

Why do physicists use 
𝑢
=
𝑏
/
𝑟
u=b/r
 instead of 
𝑟
r
?

If you try to write the trajectory directly as 
𝑟
(
𝜙
)
r(ϕ)
, the differential equation has ugly 
1
/
𝑟
2
1/r
2
 and 
1
/
𝑟
3
1/r
3
 terms everywhere, which are nonlinear and very difficult to solve.

By switching to the inverse distance 
𝑢
=
𝑏
/
𝑟
u=b/r
:

The Newtonian straight-line trajectory becomes a simple harmonic oscillator:

𝑢
0
(
𝜙
)
=
sin
⁡
𝜙
⟺
𝑏
𝑟
=
sin
⁡
𝜙
⟺
𝑟
sin
⁡
𝜙
=
𝑦
=
𝑏
(
a horizontal straight line!
)
u
0
	​

(ϕ)=sinϕ⟺
r
b
	​

=sinϕ⟺rsinϕ=y=b(a horizontal straight line!)

General Relativity simply adds a small perturbation to this straight line:

𝑢
(
𝜙
)
≃
sin
⁡
𝜙
⏟
unbent straight line
+
𝑢
1
(
𝜙
)
⏟
small bending caused by gravity
u(ϕ)≃
unbent straight line
sinϕ
	​

	​

+
small bending caused by gravity
u
1
	​

(ϕ)
	​

	​


So 
𝑢
(
𝜙
)
u(ϕ)
 is literally just the reciprocal distance to the star along the photon's path!

---

### User

and do we explictly states somewhere that alpha is small ?

---

### Model

Yes, absolutely! It is stated in three places right around Eqs. (4.170)–(4.177):

1. The Physical Assumption: The Weak-Field Limit (p. 201)

Right above Eq. (4.171), the text explicitly states:

"Then, we assume that the photons remain far from the Schwarzschild radius of the object, so that we are in weak field. This amounts to assuming that 
𝑅
𝑆
≪
𝑏
R
S
	​

≪b
 so that the general relativistic term is small compared to the others. Hence, we look for a solution in the form: 
𝑢
(
𝜙
)
≃
𝑢
0
(
𝜙
)
+
𝑢
1
(
𝜙
)
u(ϕ)≃u
0
	​

(ϕ)+u
1
	​

(ϕ)
 with 
𝑢
1
=
𝑂
(
𝑅
𝑆
/
𝑏
)
u
1
	​

=O(R
S
	​

/b)
..."

Since the whole expansion is governed by the tiny dimensionless parameter 
𝑅
𝑆
𝑏
≪
1
b
R
S
	​

	​

≪1
, the resulting deflection must also be of order 
𝑂
(
𝑅
𝑆
/
𝑏
)
O(R
S
	​

/b)
, which is tiny!

2. The Taylor Expansion where 
𝛼
≪
1
α≪1
 is Used Mathematically (Eq. 4.175 
→
→
 4.176)

In Eq. (4.175), the author imposes 
𝑢
(
𝜋
+
𝛼
)
=
0
u(π+α)=0
:

0
=
sin
⁡
(
𝜋
+
𝛼
)
+
3
𝑅
𝑆
4
𝑏
(
1
+
1
3
cos
⁡
(
2
(
𝜋
+
𝛼
)
)
)
−
𝑅
𝑆
𝑏
cos
⁡
(
𝜋
+
𝛼
)
0=sin(π+α)+
4b
3R
S
	​

	​

(1+
3
1
	​

cos(2(π+α)))−
b
R
S
	​

	​

cos(π+α)

To get from Eq. (4.175) to Eq. (4.176), the author explicitly Taylor expands assuming 
𝛼
≪
1
α≪1
:

sin
⁡
(
𝜋
+
𝛼
)
=
−
sin
⁡
𝛼
≃
−
𝛼
sin(π+α)=−sinα≃−α
 (using 
sin
⁡
𝛼
≃
𝛼
sinα≃α
 for small 
𝛼
α
)

cos
⁡
(
𝜋
+
𝛼
)
=
−
cos
⁡
𝛼
≃
−
1
cos(π+α)=−cosα≃−1
 (using 
cos
⁡
𝛼
≃
1
cosα≃1
 and dropping 
𝑂
(
𝛼
⋅
𝑅
𝑆
𝑏
)
O(α⋅
b
R
S
	​

	​

)
)

cos
⁡
(
2
𝜋
+
2
𝛼
)
=
cos
⁡
(
2
𝛼
)
≃
1
cos(2π+2α)=cos(2α)≃1

This turns the equation into:

0
=
−
𝛼
+
3
𝑅
𝑆
4
𝑏
(
1
+
1
3
(
1
)
)
−
𝑅
𝑆
𝑏
(
−
1
)
=
−
𝛼
+
𝑅
𝑆
𝑏
+
𝑅
𝑆
𝑏
0=−α+
4b
3R
S
	​

	​

(1+
3
1
	​

(1))−
b
R
S
	​

	​

(−1)=−α+
b
R
S
	​

	​

+
b
R
S
	​

	​



⟹
𝛼
=
2
𝑅
𝑆
𝑏
⟹α=
b
2R
S
	​

	​


3. How small is it in reality? (p. 202)

For a light ray grazing the surface of the Sun (
𝑏
≃
𝑅
⊙
b≃R
⊙
	​

), Eq. (4.178) gives:

𝛼
≃
1.75
′
′
=
1.75
 arcseconds
≈
8.5
×
10
−
6
 radians
≪
1
α≃1.75
′′
=1.75 arcseconds≈8.5×10
−6
 radians≪1

So yes, the entire derivation is fundamentally a first-order perturbation in 
𝛼
≪
1
α≪1
 (and 
𝑅
𝑆
/
𝑏
≪
1
R
S
	​

/b≪1
).

---

### User

now could this formula be applied to deviation at the surface of earth ? like if I look far at the horizon, by how much isa photon deflected towards earth

---

### Model

1. Can the formula 
𝛼
=
2
𝑅
𝑆
𝑏
α=
b
2R
S
	​

	​

 be applied directly?

Not directly to looking at the horizon, for a subtle geometric reason:

The formula 
𝛼
=
2
𝑅
𝑆
𝑏
=
4
𝐺
𝑀
𝑏
𝑐
2
α=
b
2R
S
	​

	​

=
bc
2
4GM
	​

 is the total deflection from 
−
∞
−∞
 to 
+
∞
+∞
 (a full flyby: a photon coming from deep space, skimming past the mass, and heading back out to deep space).

When you stand on Earth looking horizontally at the horizon, you are only seeing half of the trajectory (or light traveling just a short distance 
𝐿
L
 near the surface, rather than coming from infinite distance).

However, you can easily calculate both:

The maximum theoretical deflection for a starlight photon grazing Earth from space to infinity.

The actual bend over a realistic distance 
𝐿
L
 along the horizon.

2. Full flyby grazing Earth (from 
∞
∞
 to 
∞
∞
)

Let's plug in the numbers for Earth:

Earth mass: 
𝑀
⊕
≃
6
×
10
24
 kg
M
⊕
	​

≃6×10
24
 kg

Earth Schwarzschild radius:

𝑅
𝑆
,
⊕
=
2
𝐺
𝑀
⊕
𝑐
2
≈
9
 mm
=
0.009
 m
R
S,⊕
	​

=
c
2
2GM
⊕
	​

	​

≈9 mm=0.009 m

(If Earth were compressed into a black hole, it would be the size of a marble!)

Earth radius (closest approach 
𝑏
≈
𝑅
⊕
b≈R
⊕
	​

): 
𝑅
⊕
≈
6,371
 km
=
6.371
×
10
6
 m
R
⊕
	​

≈6,371 km=6.371×10
6
 m

Plugging into Eq. (4.177):

𝛼
total
=
2
𝑅
𝑆
𝑅
⊕
=
2
×
0.009
 m
6.371
×
10
6
 m
≈
2.8
×
10
−
9
 radians
≈
0.0006
 arcseconds
α
total
	​

=
R
⊕
	​

2R
S
	​

	​

=
6.371×10
6
 m
2×0.009 m
	​

≈2.8×10
−9
 radians≈0.0006 arcseconds

This is almost 3,000 times smaller than the Sun's deflection (
1.75
′
′
1.75
′′
)!

3. Looking at the horizon: Deflection over a distance 
𝐿
L

By the Equivalence Principle (Section 2.8.1), a photon moving horizontally at speed 
𝑐
c
 experiences the downward gravitational acceleration of Earth:

𝑔
eff
=
2
𝑔
≈
2
×
9.8
 m/s
2
≈
19.6
 m/s
2
g
eff
	​

=2g≈2×9.8 m/s
2
≈19.6 m/s
2

(The factor of 
2
2
 is the famous GR correction to the Newtonian prediction—one factor from time dilation 
𝑔
00
g
00
	​

, one from space curvature 
𝑔
𝑟
𝑟
g
rr
	​

!)

Over a distance 
𝐿
L
, the flight time is 
Δ
𝑡
=
𝐿
/
𝑐
Δt=L/c
. The downward angular deflection is:

𝜃
defl
≈
𝑣
⊥
𝑐
=
𝑔
eff
Δ
𝑡
𝑐
=
2
𝑔
𝐿
𝑐
2
θ
defl
	​

≈
c
v
⊥
	​

	​

=
c
g
eff
	​

Δt
	​

=
c
2
2gL
	​


Let's test realistic distances:

Over 
𝐿
=
10
 km
L=10 km
 (a typical horizon view across a lake or plain):

𝜃
defl
≈
2
×
9.8
×
10,000
(
3
×
10
8
)
2
≈
2.2
×
10
−
12
 radians
θ
defl
	​

≈
(3×10
8
)
2
2×9.8×10,000
	​

≈2.2×10
−12
 radians

The downward vertical drop of the beam of light over 
10
 km
10 km
 is:

Δ
𝑦
=
1
2
𝑔
eff
(
Δ
𝑡
)
2
=
𝑔
𝐿
2
𝑐
2
≈
9.8
×
(
10
4
)
2
9
×
10
16
≈
1.1
×
10
−
8
 m
≈
11
 nanometers!
Δy=
2
1
	​

g
eff
	​

(Δt)
2
=g
c
2
L
2
	​

≈9.8×
9×10
16
(10
4
)
2
	​

≈1.1×10
−8
 m≈11 nanometers!

Why you will never notice this with your eyes: Atmospheric Refraction

On Earth, air completely overpowers this effect:

The Earth's atmosphere gets denser toward the ground, acting like a giant lens (atmospheric refraction).

Atmospheric refraction bends horizontal light rays downward by about 
0.5
∘
≈
35
 arcminutes
≈
10
−
2
 radians
0.5
∘
≈35 arcminutes≈10
−2
 radians
!

In other words, air bends light on the horizon roughly 
10,000,000,000
10,000,000,000
 times more strongly than General Relativity does! This is why we can see the Sun a couple of minutes before it physically rises above the geometric horizon.

---

### User

explain fig 4.12

---

### Model

Figure 4.12 (p. 218) is one of the most famous summary plots in experimental gravitation (taken from Clifford Will’s classic review The Confrontation between General Relativity and Experiment, ref. [24]).

It shows a century of experimental tests confirming General Relativity using light deflection and radar time delay, plotted against the year each experiment was performed.

Here is how to read every part of it:

1. What is the parameter on the vertical axis: 
(
1
+
𝛾
)
/
2
(1+γ)/2
?

In alternative theories of gravity (called the Parameterized Post-Newtonian / PPN framework), the amount of spatial curvature produced by a unit mass is parameterized by a number 
𝛾
γ
:

In Newtonian physics: Space is flat, so 
𝛾
=
0
⟹
1
+
𝛾
2
=
0.5
γ=0⟹
2
1+γ
	​

=0.5
.
(Newton’s corpuscular theory of light predicts only half the deflection: 
𝛼
Newton
=
𝑅
𝑆
𝑏
=
2
𝐺
𝑀
𝑏
𝑐
2
α
Newton
	​

=
b
R
S
	​

	​

=
bc
2
2GM
	​

.)

In General Relativity: Space curvature is fully present, so 
𝛾
=
1
⟹
1
+
𝛾
2
=
1.0
γ=1⟹
2
1+γ
	​

=1.0
.
(Einstein’s prediction: 
𝛼
GR
=
2
𝑅
𝑆
𝑏
=
4
𝐺
𝑀
𝑏
𝑐
2
α
GR
	​

=
b
2R
S
	​

	​

=
bc
2
4GM
	​

, Eq. 4.177).

In general: Both the light deflection angle 
𝛼
α
 and the Shapiro time delay 
Δ
𝑇
ΔT
 are proportional to this combination:

𝛼
∝
(
1
+
𝛾
2
)
,
Δ
𝑇
∝
(
1
+
𝛾
2
)
α∝(
2
1+γ
	​

),ΔT∝(
2
1+γ
	​

)

Therefore:

The black horizontal line at 
1.00
1.00
 is the exact prediction of General Relativity.
If an experiment's error bar touches 
1.00
1.00
, it agrees with Einstein.

2. The Two Panels

The plot is split into two halves:

Top half: Deflection of Light

Optical (red dots, 1919–1970s):
Started with Eddington's famous 1919 solar eclipse expion. Notice how the error bars are huge (spanning from 
∼
0.8
∼0.8
 to 
∼
1.1
∼1.1
). Photographic plates during eclipses had systematic errors from temperature changes, blurred star images, and telescope flexing.

Radio / VLBI (Very Long Baseline Interferometry, green squares, 1970s–2000s):
Instead of visible starlight during an eclipse, astronomers used networks of radio telescopes to measure radio waves from distant quasars passing behind the Sun. Radio signals can be observed in broad daylight (no eclipse needed!) with micro-arcsecond precision.
Notice how the error bars shrink dramatically to 
2
×
10
−
4
2×10
−4
!

Hipparcos (ESA satellite, late 1990s):
Space-based astrometry satellite that measured the bending of light across the whole sky, matching GR to 
∼
0.1
%
∼0.1%
.

Bottom half: Shapiro Time Delay (Radar Echoes)

Viking (1976):
Transmitted radio signals to the Viking landers on Mars when Mars passed behind the Sun. The round-trip travel time of the radio pulse was delayed by 
∼
200
𝜇
s
∼200μs
 due to the Sun's gravity (Eq. 4.197), confirming GR to about 
0.1
%
0.1%
.

Voyager & Pulsars (PSR 1937+21): Further improvements.

Cassini Spacecraft (2003, far right):
The absolute gold standard! While the Cassini probe was on its way to Saturn, scientists bounced microwave signals off it as it aligned behind the Sun. The error bar is so insanely small it doesn't even show as a bar—it confirmed 
𝛾
=
1
γ=1
 with an accuracy of:

1
+
𝛾
2
=
1
±
10
−
5
(
or 
2
×
10
−
5
 on 
𝛾
−
1
)
2
1+γ
	​

=1±10
−5
(or 2×10
−5
 on γ−1)

The Big Takeaway of the Figure

Over roughly 80 years (from 1919 to 2003), experimental precision improved by five orders of magnitude (from 
∼
10
%
∼10%
 errors down to 
0.001
%
0.001%
). At every single step and across totally different techniques (optical eclipses, radio quasars, interplanetary spacecraft), the data remained centered squarely on the General Relativity line 
(
1.00
)
(1.00)
.

---

### User

explain to me in what sens does the singularity inside a scharzsschild black hole does not beling in spacetime ?

---

### Model

To understand why physicists say the singularity 
𝑟
=
0
r=0
 does not belong to spacetime, you have to look at both the rigorous mathematical definition of a spacetime manifold and the physics of what happens there.

Here are the three reasons why 
𝑟
=
0
r=0
 is excised (cut out) from spacetime:

1. Mathematical Reason: Spacetime is a Smooth Manifold with a Metric

Look back at the definitions in Chapter 3:

Spacetime is defined as a differentiable manifold 
𝑀
M
 (Section 3.2.2, p. 101).

By definition, every single point 
𝑝
∈
𝑀
p∈M
 must have a neighbourhood homeomorphic to 
𝑅
4
R
4
, where functions, derivatives, and coordinates are smooth and well-behaved.

Spacetime is equipped with a pseudo-Riemannian metric 
𝑔
g
 (Section 3.4.1, p. 122).

At every point 
𝑝
∈
𝑀
p∈M
, the metric must be smooth and non-degenerate (
det
⁡
𝑔
≠
0
detg

=0
), so you can define lengths, angles, and invert the metric.

Now, what happens at 
𝑟
=
0
r=0
?

The Kretschmann curvature scalar (Eq. 6.121) diverges to infinity:

𝐾
=
𝑅
𝜇
𝜈
𝜌
𝜎
𝑅
𝜇
𝜈
𝜌
𝜎
=
48
𝐺
2
𝑀
2
𝑐
4
𝑟
6
→
𝑟
→
0
+
∞
K=R
μνρσ
	​

R
μνρσ
=
c
4
r
6
48G
2
M
2
	​

r→0
	​

+∞

The metric tensor components do not exist (they blow up), its determinant vanishes or diverges, and you cannot construct a coordinate chart or tangent space 
𝑇
𝑝
𝑀
T
p
	​

M
 at 
𝑟
=
0
r=0
.

Therefore, 
𝑟
=
0
r=0
 violates the mathematical definition of a point in a manifold. The spacetime manifold 
𝑀
M
 of a Schwarzschild black hole is strictly defined as:

𝑀
=
the set of all points with 
𝑟
>
0
M=the set of all points with r>0

The point 
𝑟
=
0
r=0
 is literally removed from the manifold. Spacetime has a "puncture" or missing boundary there.

2. Physical Reason: Geodesic Incompleteness (The End of Time)

In physics, you might ask: "Fine, mathematically it's not a manifold point, but can't a particle physically go there?"

Let's track a free-falling astronaut who crosses the event horizon:

Once inside the horizon (
𝑟
<
𝑅
𝑆
r<R
S
	​

), as shown on page 214 of the notes, the coordinates swap character:

𝑔
𝑟
𝑟
<
0
(
timelike!
)
,
𝑔
𝑡
𝑡
>
0
(
spacelike!
)
g
rr
	​

<0(timelike!),g
tt
	​

>0(spacelike!)

This means 
𝑟
r
 is no longer a spatial direction—
𝑟
r
 is TIME!

Decreasing 
𝑟
r
 is the inevitable future, exactly like tomorrow is your inevitable future.

You can calculate the proper time 
𝜏
τ
 it takes the astronaut to reach 
𝑟
=
0
r=0
 (Box on p. 218):

𝜏
lifetime
=
𝜋
𝐺
𝑀
𝑐
3
(
finite! A few microseconds for a stellar black hole
)
τ
lifetime
	​

=π
c
3
GM
	​

(finite! A few microseconds for a stellar black hole)

Here is the paradox:

The astronaut's wristwatch ticks normally and reaches a finite number (say, 
𝜏
=
0.0001
 s
τ=0.0001 s
).

But at that exact instant, the worldline abruptly stops. It cannot be continued to 
𝜏
=
0.00010001
 s
τ=0.00010001 s
—not because the astronaut died, but because there are no more points in spacetime for the curve to pass through!

Physicists call this geodesic incompleteness: particles can literally fall "off the edge" of existence in a finite amount of their own time.

3. "A Moment in Time, Not a Place in Space"

When popular science draws a black hole, it draws a "dot at the center of a sphere." This is physically misleading.

Because 
𝑟
r
 becomes the time coordinate inside the horizon:

The singularity at 
𝑟
=
0
r=0
 is not a point in space located somewhere you could avoid if you had powerful rocket engines.

It is a moment in time—specifically, an apocalyptic future boundary of the universe for anyone inside the horizon.

Asking "Where is the singularity?" inside a black hole is like asking "Where is next Tuesday?" right now. Next Tuesday isn't a place you can steer away from; it is an inevitable time in your future.

Summary

The singularity does not belong to spacetime because:

Mathematically: The metric and curvature blow up to infinity, destroying the smooth manifold structure required to do physics.

Physically: Spacetime simply ceases to exist there. The singularity marks the breakdown of classical General Relativity, signaling the point where quantum gravity must take over to describe what actually happens to matter at the Planck scale.

---

### User

what, can you nuance what is actually incomplete theory, and what can still be considered valid in quantum gravity or other theory (like the "the singularity is a futur, not a place")

---

### Model

Here is a careful breakdown of what is ironclad classical physics (firmly established beyond reasonable doubt), what is an artifact of an incomplete theory (where General Relativity breaks down), and what modern quantum gravity expects to replace it.

1. What is SOLID and Remains Valid (Classical GR)

Everything described in your lecture notes right up to near the Planck curvature (
𝑟
∼
ℓ
Planck
≈
10
−
35
 m
r∼ℓ
Planck
	​

≈10
−35
 m
) is established physics:

"The singularity is in the future, not a place":
This remains 100% conceptually valid!
Once an object crosses the event horizon (
𝑟
<
𝑅
𝑆
r<R
S
	​

), the lightcones tilt completely inward (see Fig. 4.15, p. 230). The radial coordinate 
𝑟
r
 is strictly timelike (
𝑔
𝑟
𝑟
<
0
g
rr
	​

<0
), and all future-directed paths must move in the direction of decreasing 
𝑟
r
.
Whether the destination at the end of the trip is an infinite point, a quantum "fuzzball," or a Planck-density core, it still sits strictly in the future of the infalling observer. You cannot maneuver around it with rocket thrusters any more than you can maneuver around "tomorrow."

The Event Horizon is NOT a singularity:
The horizon at 
𝑟
=
𝑅
𝑆
r=R
S
	​

 is a completely benign place locally. An astronaut crossing it feels no infinite tidal forces (as proved on pp. 211–212 of the notes; for a supermassive black hole, tidal forces at the horizon are weaker than what you feel standing on Earth!).

The Singularity Theorems (Hawking & Penrose, 1965–1970):
Within classical GR, singularities are not mathematical glitches of assuming perfect spherical symmetry. Penrose and Hawking proved that if matter satisfies reasonable energy conditions (positive energy density), then gravitational collapse inevitably produces geodesic incompleteness. Classical GR predicts its own demise.

2. What is an ARTIFACT of an Incomplete Theory (Where GR Fails)

The breakdown happens when we take classical equations literally to 
𝑟
=
0
r=0
:

Infinite Curvature & Infinite Density (
𝜌
→
∞
,
𝐾
→
∞
ρ→∞,K→∞
):
In physics, whenever a continuous field theory predicts a quantity equals 
∞
∞
, it is almost universally the theory’s way of saying:

"You are applying me outside my domain of validity!"
Just like classical electromagnetism predicts infinite energy in the Coulomb field of a point electron (
𝑈
∝
1
𝑟
→
∞
U∝
r
1
	​

→∞
), which is resolved by Quantum Electrodynamics (QED), General Relativity's infinite curvature at 
𝑟
=
0
r=0
 is viewed as an unphysical extrapolation.

Ignoring Quantum Mechanics:
General Relativity is a purely classical theory. It treats matter and spacetime as perfectly smooth, continuous fields. But we know from quantum mechanics that:

Energy and momentum are quantized.

The Heisenberg Uncertainty Principle forbids confining matter into an infinitely sharp point without infinite momentum uncertainty.

Spacetime itself must experience quantum fluctuations at the Planck scale:

ℓ
𝑃
=
ℏ
𝐺
𝑐
3
≈
1.6
×
10
−
35
 m
,
𝑡
𝑃
=
ℏ
𝐺
𝑐
5
≈
5.4
×
10
−
44
 s
ℓ
P
	​

=
c
3
ℏG
	​

	​

≈1.6×10
−35
 m,t
P
	​

=
c
5
ℏG
	​

	​

≈5.4×10
−44
 s

At distances 
𝑟
≲
ℓ
𝑃
r≲ℓ
P
	​

, classical spacetime simply does not make sense.

3. What Leading Quantum Gravity Theories Expect

Nobody has a complete, empirically tested theory of quantum gravity yet, but all major frameworks agree on one central point: the infinite singularity is resolved and smoothed out.

Here are the main pictures proposed by leading candidates:

Candidate Theory	What happens to the "Singularity"?	Physical Picture
Loop Quantum Gravity (LQG)	Replaced by a "Quantum Bounce"	Space has minimum discrete volume quanta ("atoms of space"). When matter reaches the Planck density (
∼
10
94
 kg/m
3
∼10
94
 kg/m
3
), quantum geometry creates a huge repulsive force, causing the collapsing core to bounce or tunnel into a "white hole" or baby universe.
String Theory	No point-like compression (Fuzzballs / Higher-derivative corrections)	Fundamental objects are extended 1D strings, not 0D points, so they cannot collapse to zero size. In many stringy models, black holes are replaced by dense, horizon-sized quantum bound states with no classical interior singularity at all.
Asymptotically Safe Gravity	Curvature reaches a finite Planckian maximum	Newton's constant 
𝐺
G
 effectively "runs" (scales down) at extreme energies, stopping the curvature from ever blowing up to infinity.
Summary Checklist for Your Exam / Thinking

Classically (Chapter 4 of your course):
Treat 
𝑟
=
0
r=0
 as excised from spacetime. The manifold is 
𝑟
∈
(
0
,
∞
)
r∈(0,∞)
. Inside the horizon, 
𝑟
r
 is time, so the singularity is an unavoidable future boundary, not a location.

Fundamentally (Modern Physics view):
The classical description is excellent all the way down to a few Planck lengths outside 
𝑟
=
0
r=0
. At that point, General Relativity must be superseded by a quantum theory of spacetime where infinite curvature is eliminated.

---

### User

so the singualiryt is not "at the center" ?
and so, where is the matter from the dead star ?
what happend to it after it reached the end of the geodesic ?

---

### Model

These are two of the deepest questions in black hole physics! Let's separate the outside view (what it looks like from Earth) from the inside view (what actually happens to the falling star).

1. Is the singularity "at the center"?

From outside the black hole, we imagine a 3D sphere of radius 
𝑅
𝑆
R
S
	​

, so our human intuition screams: "The center of that sphere is at 
𝑟
=
0
r=0
!"

Here is why that intuition breaks down inside the horizon:

Outside the horizon (
𝑟
>
𝑅
𝑆
r>R
S
	​

), 
𝑟
r
 is a spatial radius, so 
𝑟
=
const
r=const
 is a 2-sphere at a fixed place.

Inside the horizon (
𝑟
<
𝑅
𝑆
r<R
S
	​

), 
𝑟
r
 becomes TIME, and 
𝑡
t
 becomes a spatial direction!

So inside the black hole, a slice of "constant time" (
𝑟
=
const
r=const
) is not a nested ball getting smaller—it is an infinitely long hyper-cylinder (
𝑅
×
𝑆
2
R×S
2
, where the 
𝑆
2
S
2
 spheres are shrinking in radius 
𝑟
r
, while the 
𝑡
t
-axis stretches infinitely in space).

As "time" (
𝑟
r
) ticks forward from 
𝑅
𝑆
R
S
	​

 down to 
0
0
, the entire cylinder squeezes down uniformly to zero circumference everywhere at once.

Therefore, 
𝑟
=
0
r=0
 is not a single dot at the middle of a room—it is a moment when the entire interior universe collapses to zero volume. That is why physicists say: "The singularity is a WHEN, not a WHERE."

2. Where is the matter from the dead star?

Look at Figure 4.18 (p. 227) in your notes ("Collapse of a star in Kruskal coordinates"):

Follow the grey shaded region (the collapsing star):

The star starts with 
𝑟
>
𝑅
𝑆
r>R
S
	​

.

Its surface shrinks, crosses the horizon 
𝑟
=
𝑅
𝑆
r=R
S
	​

 at event 
𝐹
F
, and continues falling toward 
𝑟
=
0
r=0
.

In a very short proper time (about 
10
 microseconds
10 microseconds
 for a 
3
𝑀
⊙
3M
⊙
	​

 star!), every atom of the dead star hits the red dot-dashed curve at the top of Fig. 4.18 (
𝑟
=
0
r=0
).

Wait—if the star hit 
𝑟
=
0
r=0
 in 10 microseconds, where is the matter NOW?
This is the mind-bender of relativity—it depends completely on who is asking:

From the star's point of view: It collapsed, reached the singularity (the Planck-density core), and its classical worldline ended almost instantly. The black hole we see afterward is mostly empty vacuum (
𝑇
𝜇
𝜈
=
0
T
μν
	​

=0
)! What holds the gravitational field up is not matter sitting at the center right now—it is the curved spacetime geometry frozen in place by the star's mass-energy during the collapse.

From our point of view on Earth: Because light rays emitted from the star's surface right before it crosses 
𝑟
=
𝑅
𝑆
r=R
S
	​

 are infinitely delayed/redshifted as they climb out (see the green light ray from 
𝐹
F
 going up-right along the blue horizon in Fig. 4.18), we never actually see the star hit the singularity. In Schwarzschild coordinate time 
𝑡
t
, the star's surface asymptotically freezes at 
𝑟
=
𝑅
𝑆
r=R
S
	​

 at 
𝑡
→
+
∞
t→+∞
 (though it fades to black almost instantly due to exponential redshift).

3. What happens to the matter after it reaches the end of the geodesic?

In pure classical General Relativity (your course):
There is no "after." The geodesic ends at 
𝑟
=
0
r=0
, and classical GR literally cannot answer what happens next because the equations blow up.

In modern theoretical physics (Quantum Gravity):
There are three main ideas for what happens to that matter when it hits the Planck scale:

Planck Star / Quantum Bounce (Loop Quantum Gravity):
Matter cannot be compressed smaller than the Planck density. When the collapsing star hits that limit, quantum pressure causes it to bounce back outward. Because of extreme gravitational time dilation near the horizon, that bounce—which takes a tiny fraction of a second in the star's proper time—appears to take billions of years from the outside, slowly turning the black hole into a white hole or explosion!

Hawking Evaporation & Information Paradox:
Quantum field theory in curved spacetime shows that black holes slowly radiate energy away as Hawking radiation over unimaginable timescales (
∼
10
67
 years
∼10
67
 years
 for a solar-mass black hole), until the entire black hole disappears. The biggest unsolved mystery in theoretical physics is how the quantum information of the dead star escapes in that radiation without violating quantum mechanics!

Fuzzball / Exotic Core (String Theory):
Instead of collapsing past the horizon to a single future singularity, the matter transforms into a vast, horizon-sized tangle of quantum strings/branes (a "fuzzball") with no empty interior and no singularity at all.

The Bottom Line

For your General Relativity course:

The star collapses past 
𝑟
=
𝑅
𝑆
r=R
S
	​

 and hits 
𝑟
=
0
r=0
 in finite proper time (Fig. 4.18).

The rest of the black hole interior is vacuum.

What happens at and past 
𝑟
=
0
r=0
 belongs to quantum gravity, because classical spacetime terminates there.

---

### User

wait so you're telling me its not the mass inside the blackhole that curves spacetime, since all that is gone, it is that the spacetime is "froze in place" ? why ?

---

### Model

YES! That is one of the coolest things about General Relativity—and it actually makes total sense once you compare it to something you already know: electromagnetism (or Newtonian gravity + Birkhoff's theorem)!

Here is why the spacetime outside stays curved forever even though the star fell into 
𝑟
=
0
r=0
 in microseconds:

1. Why doesn't the curvature "disappear" when the star hits 
𝑟
=
0
r=0
?

Think about conservation of energy and causality:

Can mass-energy just vanish?
No! In General Relativity, the total mass-energy 
𝑀
M
 (called the ADM mass, measured far away) is strictly conserved. Even if the star collapses, shrinks, or hits 
𝑟
=
0
r=0
, its total energy 
𝑀
M
 cannot escape to infinity—unless it radiates gravitational waves (which requires non-spherical motion).

Birkhoff-Jebsen Theorem (Section 4.2.2 of your notes!):
Remember what you proved in Chapter 4:

Outside ANY spherically symmetric mass distribution, the vacuum Einstein equations 
𝑅
𝜇
𝜈
=
0
R
μν
	​

=0
 have a unique solution: the static Schwarzschild metric with parameter 
𝑀
M
!

Notice that whether the star is huge (
𝑅
=
1000
𝑅
𝑆
R=1000R
S
	​

), collapsing (
𝑅
R
 shrinking), or already finished collapsing behind 
𝑟
=
𝑅
𝑆
r=R
S
	​

, the vacuum outside does not care! It cannot change unless the mass 
𝑀
M
 leaves or spherical symmetry is broken.

Nothing inside 
𝑟
<
𝑅
𝑆
r<R
S
	​

 can send a message out to tell spacetime to "un-curve":
Look at the causal structure in Fig. 4.18 (p. 227):

Any change in the gravitational field travels outward at most at the speed of light (along 
45
∘
45
∘
 lines in Kruskal coordinates).

Once the star crosses the event horizon 
𝑟
=
𝑅
𝑆
r=R
S
	​

, even light rays from the star cannot escape to the exterior region I!

Therefore, whatever happens to the star at 
𝑟
=
0
r=0
 is causally disconnected from the outside universe! The outside spacetime (region I) can never receive any signal from 
𝑟
=
0
r=0
 saying "Hey, the star hit the singularity!"

2. A Great Analogy: A Charged Balloon (Electromagnetism)

Imagine a uniformly charged metal sphere of total charge 
𝑄
Q
:

By Gauss's law, the electric field outside is 
𝐸
=
𝑄
4
𝜋
𝜀
0
𝑟
2
E=
4πε
0
	​

r
2
Q
	​

.

Now let the sphere shrink down symmetrically toward the center.

Does the electric field outside change? No! Even if the charges disappear into a black hole behind an event horizon, the electric field lines outside are frozen in place—because the field lines were anchored there before the horizon formed, and no electromagnetic wave can propagate out from behind the horizon to change them!

In the exact same way, gravitational curvature outside a black hole is a "fossil" of the star's mass-energy before it crossed the horizon:

Why is 
𝑅
𝜇
𝜈
=
0
R
μν
	​

=0
 outside, yet spacetime is curved?
Because Einstein's equations are differential equations! Just like an electromagnetic wave keeps propagating through empty vacuum (
𝜌
=
0
,
𝐽
=
0
ρ=0,J=0
) long after the antenna turns off, or a static electric field exists in vacuum around a charge, spacetime curvature sustains itself in vacuum once it is anchored by the conserved total mass 
𝑀
M
 from the past collapse.

3. Wait—is the mass "gone"?

No! From the outside (and in quantum gravity), the mass-energy 
𝑀
M
 is still there inside the system—it hasn't vanished from the universe. What we mean is:

Classically, you don't need matter sitting at 
(
𝑥
,
𝑦
,
𝑧
)
=
(
0
,
0
,
0
)
(x,y,z)=(0,0,0)
 right now to keep the external Schwarzschild metric curved.

In fact, look at the eternal Schwarzschild black hole (Fig. 4.17, p. 225): it is an exact vacuum solution (
𝑇
𝜇
𝜈
=
0
T
μν
	​

=0
 everywhere, with zero matter anywhere in spacetime at any time!), and yet it still has mass 
𝑀
M
 and curved spacetime! The geometry itself carries the gravitational mass-energy.

In short: The star created the curvature during its collapse, spherical symmetry + energy conservation locked it into the Schwarzschild geometry, and the event horizon prevents anything that happens inside from ever changing the outside field!

---

### User

so the mass in sence of matter is gone, but why doesnt spacetime just unfreeze, thats what I dont get, why isnt it returning to its original place

also it means  that from the outside, if I look at a blackhole, every already hit the singularity and is "gone" from spacetime, its just that from my point of view, not yet ?

---

### Model

Both of those questions go straight to the heart of General Relativity! Let's answer each one carefully so the whole picture clicks.

Question 1: "Why doesn't spacetime just 'unfreeze' and spring back to flat?"

Think about how gravity works as a field—compare it to a guitar string or Maxwell's equations, versus a rubber sheet!

The "Rubber Sheet" analogy is lying to you here:
If you push your finger into a trampoline and then pull your finger away, the trampoline springs back to flat because of external tension pulling it back to equilibrium.
Spacetime is NOT an elastic sheet with an external restoring force. Nothing is "pulling" spacetime back to Minkowski flat space!

How can spacetime spring back? ONLY via Gravitational Waves (and spherical symmetry forbids them!):

For a region of curved spacetime to change and become flat, that curvature has to radiate away as waves traveling outward at speed 
𝑐
c
 (or move elsewhere), carrying away the energy 
𝑀
M
.

Law #1 — Conservation of Energy: You can't just erase energy 
𝑀
M
 from the universe. If spacetime around a black hole relaxed back to flat Minkowski (
𝑀
=
0
M=0
), where would the energy 
𝑀
𝑐
2
Mc
2
 go? By Birkhoff's theorem, there are no spherical gravitational waves! A spherical system cannot radiate its mass away.

Law #2 — Causality (look at Fig. 4.18!): Even if you look at any point in the exterior (say event 
𝐸
E
 in Fig. 4.18, p. 227), trace its past lightcone (the green 
45
∘
45
∘
 line going down-left from 
𝐸
E
):

Where does that past lightcone hit? It hits the surface of the collapsing star BEFORE it crossed the horizon!

The past lightcone of any outside observer NEVER intersects the singularity 
𝑟
=
0
r=0
, and NEVER intersects the black hole interior!

That means physically and causally, the exterior spacetime can only see the star while it was still outside the horizon! It literally has no causal access to the fact that the star finished collapsing inside.

So spacetime doesn't "unfreeze" for two ironclad reasons:

Energy conservation + Birkhoff's theorem forbid a spherical curvature from disappearing or radiating away.

Causality means the outside universe is forever causally downstream of the star before it crossed the horizon—never of the singularity itself!

Question 2: "From the outside, has everything already hit the singularity, and I just don't see it yet?"

Careful! In Special and General Relativity, "already happened right now" has NO absolute meaning for two separated places! (Remember the relativity of simultaneity from Chapter 2!)

Let's test this on Fig. 4.18 (p. 227):

Look at event 
𝐸
E
 (you sitting outside the black hole).

Which event inside/on the star is happening "at the same time" as you at 
𝐸
E
?

If you use Schwarzschild time 
𝑡
=
const
t=const
:
Every 
𝑡
=
const
t=const
 slice (dashed orange lines on Fig. 4.17) passes below the horizon 
𝑟
=
𝑅
𝑆
r=R
S
	​

! In fact, even at 
𝑡
=
+
100
 billion years
t=+100 billion years
, the 
𝑡
=
const
t=const
 slice intersects the collapsing star outside 
𝑟
=
𝑅
𝑆
r=R
S
	​

! So in Schwarzschild coordinates, the star has NOT crossed the horizon yet—it's still falling toward 
𝑟
=
𝑅
𝑆
r=R
S
	​

 forever!

If you use Kruskal time 
𝑇
=
const
T=const
 (or a different slicing):
A horizontal line 
𝑇
=
const
T=const
 across Fig. 4.18 can cut through 
𝐸
E
 outside and hit the red singularity 
𝑟
=
0
r=0
 on the left. In that slicing, the star already hit 
𝑟
=
0
r=0
.

What is the true, frame-independent physical fact?
There is no universal "cosmic clock" saying "the star is at 
𝑟
=
0
r=0
 right now while you are at 
𝐸
E
". Instead, the only objective, physical truth is causal order (lightcones):

Along the star's own worldline, it reaches 
𝑟
=
0
r=0
 in a few microseconds of its own proper time.

Along your worldline outside, if you wait 
1,000
1,000
 years and then jump into the black hole, you will cross the horizon after the star did and hit 
𝑟
=
0
r=0
 without ever meeting the star on the way down—Wait: actually, if you jump in late enough, you cross 
𝑟
=
𝑅
𝑆
r=R
S
	​

 and hit 
𝑟
=
0
r=0
 at a larger Kruskal coordinate 
𝑉
V
, meaning the star hit 
𝑟
=
0
r=0
 to your left!

As long as you stay outside (
𝑟
>
𝑅
𝑆
r>R
S
	​

), you are space-like separated from the singularity—neither in its past nor in its future—so asking whether it happened "yet" is purely a choice of coordinates!

(And notice: the same applies to anything you drop into the black hole today! From outside, you see it slow down, turn red, and fade away at 
𝑟
=
𝑅
𝑆
r=R
S
	​

; from its own perspective, it sails right across 
𝑟
=
𝑅
𝑆
r=R
S
	​

 and hits 
𝑟
=
0
r=0
 in milliseconds.)

---

### User

so I cant "overtake" matter falling in the blackhole by going inside billions of year later right ? I wont see anything even once inside ?

---

### Model

You have the right intuition—let's check both parts directly on the Kruskal diagram (Fig. 4.18, p. 227):

1. Can you ever catch up to / overtake the falling star?

No, never.

In Kruskal coordinates inside the black hole (Region II), every future-directed curve must move upward inside a 
45
∘
45
∘
 lightcone, which means both 
𝑈
U
 and 
𝑉
V
 must strictly increase:

d
𝑈
>
0
and
d
𝑉
>
0
dU>0anddV>0

Look at Fig. 4.18: the collapsing star (grey region) crosses the horizon at event 
𝐹
F
 (some finite value 
𝑉
𝐹
V
F
	​

) and hits the red singularity curve (
𝑟
=
0
r=0
) shortly afterward at some finite 
𝑉
hit
V
hit
	​

.

Meanwhile, waiting billions of years outside pushes your 
𝑉
V
 coordinate exponentially up the blue horizon line (
𝑉
you
∝
𝑒
𝑡
/
2
𝑅
𝑆
V
you
	​

∝e
t/2R
S
	​

 — astronomically huge!).

Once you finally jump in, since 
d
𝑉
>
0
dV>0
, you can only move to even larger 
𝑉
>
𝑉
you
≫
𝑉
hit
V>V
you
	​

≫V
hit
	​

.

You can never reach the star's worldline. For you, the interior you fall into is completely empty vacuum.

2. Will you see anything once you are inside?

It depends on which direction you look:

A. Looking "down" (toward where the star went): Pure Pitch Black

Before you cross 
𝑟
=
𝑅
𝑆
r=R
S
	​

: Any light you could see from the star had to be emitted before event 
𝐹
F
. Because of gravitational redshift, a collapsing star fades to complete blackness in milliseconds for a stellar black hole (not billions of years!).

After you cross 
𝑟
=
𝑅
𝑆
r=R
S
	​

: Technically, light emitted by the star right after crossing 
𝐹
F
 travels upward-right along 
𝑈
=
const
U=const
 just inside the horizon. When you cross 
𝑟
=
𝑅
𝑆
r=R
S
	​

 billions of years later, you do slice through the lines very close to 
𝑈
=
0
U=0
.

However, if you waited billions of years, the only photons that haven't hit the singularity yet were emitted within a proper-time window of 
Δ
𝜏
∼
𝑒
−
𝑡
/
2
𝑅
𝑆
∼
𝑒
−
10
22
 seconds
Δτ∼e
−t/2R
S
	​

∼e
−10
22
 seconds
 after the star crossed 
𝐹
F
—way shorter than even a single Planck time, and redshifted to zero energy!

Physically, not a single photon from the collapsed star will hit your eyes. Looking inward, you see absolute darkness.

B. Looking "up" (behind you, toward the outside universe): You still see the stars!

Photons from distant stars, galaxies, and the Cosmic Microwave Background are constantly falling into the black hole behind you (traveling upward-left along 
𝑉
=
const
V=const
 in Fig. 4.18).

As you fall from 
𝑟
=
𝑅
𝑆
r=R
S
	​

 toward 
𝑟
=
0
r=0
, you will continue to intercept that incoming starlight from the sky above you right up until tidal forces destroy you near 
𝑟
=
0
r=0
! (You would NOT see the entire infinite future of the universe flash before your eyes, though—because you hit 
𝑟
=
0
r=0
 in microseconds/hours, you only see light that entered shortly after you did.)

---

### User

again, why do we speak about mass of blackhole if its empty vaccuum only ?
and it doesnt make sense to say matter is concentrated at the singularity then, since singularity is "nowhere" ? does it mean, matter inside just gets pushed to the "end of its time" and then we don't know ?

---

### Model

You have actually put your finger on the exact conceptual truth—your phrasing is much more accurate than the popular-science picture!

Let's untangle both pieces clearly:

1. Why do we speak of the "mass 
𝑀
M
" of a black hole if it's empty vacuum?

Because in General Relativity, "mass" means two slightly different things that happen to match in Newtonian gravity:

Local matter density (
𝜌
ρ
, inside 
𝑇
𝜇
𝜈
T
μν
	​

): "Is there stuff right here, right now?"
Outside the collapsing star (and in the post-collapse black hole interior), 
𝑇
𝜇
𝜈
=
0
T
μν
	​

=0
, so yes, it is vacuum.

Total gravitational mass-energy (
𝑀
M
): "How strongly does this region of spacetime pull on planets and bend light?"
Think back to how 
𝑀
M
 entered the Schwarzschild metric in Section 4.2.2: it wasn't by plugging a density 
𝜌
ρ
 at 
𝑟
=
0
r=0
 into 
𝑇
𝜇
𝜈
T
μν
	​

; it was by measuring the orbital acceleration of a test particle far away (
𝐶
=
−
2
𝐺
𝑀
C=−2GM
).

In General Relativity, spacetime curvature itself carries energy and momentum (gravitation is nonlinear—gravity gravitates!).

When the star collapses, its total energy 
𝑀
𝑐
2
Mc
2
 cannot vanish (conservation of energy), and by Birkhoff's theorem, spherical curvature cannot radiate away.

So even though the star's matter has moved into the past/end-of-time inside the horizon, its total energy 
𝑀
M
 remains permanently locked into the curved vacuum geometry outside. Any planet orbiting it, or LIGO detecting its merger, measures that exact mass 
𝑀
M
.

(Even in the eternal Schwarzschild black hole of Fig. 4.17—where there is NO star and 
𝑇
𝜇
𝜈
=
0
T
μν
	​

=0
 everywhere at all times—the geometry still has mass 
𝑀
M
!)

2. Is the matter "concentrated at the center," or pushed to the "end of its time"?

Your phrasing—"matter inside just gets pushed to the 'end of its time' and then we don't know"—is spot-on!

Even your own lecture notes wrestle with both descriptions:

On p. 208, the author informally writes "towards an infinite concentration at the centre of the spatial coordinates in the asymptotic future" (using everyday intuition).

Then on p. 218, after proving the causal structure, the author explicitly corrects that picture:

"It should also not be thought of as a point lying 'somewhere' in space at the centre of the black hole. Indeed, as we saw, it is rather in the future... so it has to be thought of as lying 'sometime' in the future of the other points in the Schwarzschild spacetime."

Here is why both ideas coexist:

Why people say "infinite density/concentration": As the star falls from 
𝑟
=
𝑅
𝑆
r=R
S
	​

 down to 
𝑟
=
0
r=0
, the spherical shells of surface area 
4
𝜋
𝑟
2
4πr
2
 crush down to zero area. So the matter's density really does shoot toward 
∞
∞
 as 
𝑟
→
0
r→0
.

Why it's NOT "sitting at a point in the center": Inside the horizon, 
𝑟
r
 is time, not a place in space. The star doesn't fall to a central dot and sit there waiting for you; instead, as its proper time ticks forward over a few microseconds, its own little universe crushes down to zero cross-sectional area, hitting the classical end of time at 
𝑟
=
0
r=0
.

And then what? Classical General Relativity literally runs out of equations at 
𝑟
=
0
r=0
—so yes, classically we don't know, and that's why physicists believe quantum gravity must step in just before 
𝑟
=
0
r=0
 to tell us what actually happens to that crushed matter!

---

### User

so the end of time / not in spacetime anymore is not a physical fact, it is just holes in the theory ?

even though it sounds catchy to says that matter reach the "end of time" in milliseconds

---

### Model

Yes, exactly—you hit the bullseye.

Almost every physicist today views the actual singularity (
𝑟
=
0
r=0
, "end of time / falling out of spacetime") not as a literal physical destination, but as a warning sign that General Relativity has reached the limit of its validity.

Here is the clean distinction between what is a genuine physical fact and what is a hole in the classical theory:

1. What IS a genuine physical fact (almost certainly true in Nature)

Matter really does collapse past 
𝑟
=
𝑅
𝑆
r=R
S
	​

:
Once a massive star runs out of fuel above 
∼
3
𝑀
⊙
∼3M
⊙
	​

, no known force of nature (not even neutron degeneracy pressure) can hold it up. It really crosses 
𝑟
=
𝑅
𝑆
r=R
S
	​

 in milliseconds of its own proper time.

Inside 
𝑟
<
𝑅
𝑆
r<R
S
	​

, inward collapse is unavoidable:
Lightcones really tip inward; gravity is so strong that nothing can hold a static structure inside the horizon while classical spacetime applies.

Tidal forces really become monstrous:
Any macroscopic object falling in really gets stretched and crushed beyond recognition on a timescale of microseconds to hours (for supermassive black holes).

From the outside, the black hole really keeps its mass 
𝑀
M
:
Stars orbit it, gas swirls down to the ISCO (
3
𝑅
𝑆
3R
S
	​

), and merging black holes emit gravitational waves with mass 
𝑀
M
—all observed directly by telescopes and LIGO!

2. What IS just a "hole in the theory" (an artifact of classical GR)

Curvature = 
∞
∞
 and Density = 
∞
∞
:
In physics, infinity (
∞
∞
) is never a real measurement—it is a red flag that a mathematical approximation broke down.

"Spacetime abruptly stops / end of time":
Classical General Relativity ignores quantum mechanics (
ℏ
=
0
ℏ=0
). Once the collapsing matter is squeezed into a region near the Planck density (
∼
10
94
 kg/m
3
∼10
94
 kg/m
3
), quantum effects of gravity must become huge—so classical GR's prediction that geodesics simply terminate is almost certainly wrong.
(Think of classical electromagnetism predicting that an electron orbiting a proton loses energy and spirals into the nucleus in 
10
−
11
 s
10
−11
 s
, hitting infinite potential energy at 
𝑟
=
0
r=0
. Atoms didn't actually disappear into an "end of space"—quantum mechanics simply took over and stabilized the atom!)

Why physicists still say "end of time" in GR courses:

Because within the rules of classical General Relativity, that is literally what the equations say—and understanding that 
𝑟
=
0
r=0
 is a spacelike future boundary (and not a point in space) is essential for reading Kruskal diagrams (Fig. 4.17–4.18) and understanding why classical GR fails there!

So your skepticism is 100% healthy scientific thinking: "end of time" is the exact mathematical diagnosis of where classical GR breaks down, not a claim that Nature literally deletes matter from existence!

---

### User

and so it is factual that the blackhole is just a "frozen" region of space ? even though its not static right ?

---

### Model

You just spotted a crucial distinction between the outside and the inside of a black hole!

The short answer is: the outside is static ("frozen"), while the inside is NOT static—it is violently collapsing!

1. Outside the Horizon (
𝑟
>
𝑅
𝑆
r>R
S
	​

): YES, it is static ("frozen")

In the exterior region (
𝑟
>
𝑅
𝑆
r>R
S
	​

), the vector 
𝜉
(
0
)
=
∂
∂
𝑡
ξ
(0)
	​

=
∂t
∂
	​

 is timelike (
𝑔
𝑡
𝑡
<
0
g
tt
	​

<0
), and nothing in the metric depends on 
𝑡
t
.

By definition (footnote 1 on p. 173), that makes the exterior spacetime strictly static.

In fact, before John Wheeler coined the term "black hole" in 1967, physicists literally called them "frozen stars"—because:

From outside, you see the collapsing star slow down and appear to "freeze" right at 
𝑟
=
𝑅
𝑆
r=R
S
	​

.

By Birkhoff's theorem, the exterior gravitational field settles down into an unchanging, frozen Schwarzschild geometry. (Even for realistic bumpy/non-spherical collapses, the bumps radiate away in milliseconds as gravitational waves—the "ringdown" LIGO detects—leaving a completely stationary exterior.)

2. Inside the Horizon (
𝑟
<
𝑅
𝑆
r<R
S
	​

): NO, it is NOT static—it is dynamical!

Look at what happens to the metric components inside 
𝑟
<
𝑅
𝑆
r<R
S
	​

 (Eqs. 4.203–4.204, p. 209):

∂
∂
𝑡
∂t
∂
	​

 flips from timelike to spacelike (
𝑔
𝑡
𝑡
>
0
g
tt
	​

>0
).

∂
∂
𝑟
∂r
∂
	​

 flips from spacelike to timelike (
𝑔
𝑟
𝑟
<
0
g
rr
	​

<0
).

Because 
𝑟
r
 is now the time coordinate inside the black hole, and the metric components explicitly depend on 
𝑟
r
 (
𝑅
𝑆
𝑟
−
1
r
R
S
	​

	​

−1
 and 
𝑟
2
r
2
), the interior geometry is changing with time!

As "time" 
𝑟
r
 marches from 
𝑅
𝑆
R
S
	​

 down to 
0
0
:

The two angular directions (
𝜃
,
𝜙
θ,ϕ
) shrink (
𝑟
2
→
0
r
2
→0
), crushing you sideways.

The spatial 
𝑡
t
-direction stretches (
(
𝑅
𝑆
𝑟
−
1
)
→
∞
(
r
R
S
	​

	​

−1)→∞
), pulling you apart lengthwise (spaghettification).

Rather than a "frozen room," the inside of a black hole behaves like a collapsing, anisotropic mini-universe!

Summary

Factual (classically): Once formed, a black hole's exterior (
𝑟
>
𝑅
𝑆
r>R
S
	​

) is a completely static, empty-vacuum region of curved spacetime—a permanent gravitational imprint of the collapsed star.

Crucial caveat: Its interior (
𝑟
<
𝑅
𝑆
r<R
S
	​

) is not static or frozen; it is an evolving, collapsing spacetime region (and in quantum physics, even the exterior slowly loses mass over eons via Hawking radiation!).

---

### User

so, one final time, I wanna properly get whats happening from outside

so from the star pov, in milliseconds it hit the singularity

but from outside, lets say im watching the star collapse
what do I see ?

---

### Model

Imagine you are floating safely in a spaceship far from the collapsing star, watching it through a powerful telescope (and maybe a radio receiver listening to a beacon on the star's surface).

Here is literally what you see, step by step:

Stage 1: The Star Begins to Shrink (
𝑅
>
𝑅
𝑆
R>R
S
	​

)

You see the star visibly imploding—getting smaller and smaller—just like you'd expect in Newtonian gravity.

If the star's surface has a clock on it (or emits pulses at a steady frequency), you start noticing the clock ticking slower and slower and the light getting slightly redder.

Stage 2: Approaching the Horizon (
𝑅
→
𝑅
𝑆
+
R→R
S
+
	​

)

As the star's surface gets close to 
𝑟
=
𝑅
𝑆
r=R
S
	​

:

Visual slowdown ("freezing"):
Because light rays emitted near 
𝑅
𝑆
R
S
	​

 take longer and longer to climb out of the gravitational well (look at the black outgoing curves near 
𝑟
=
𝑅
𝑆
r=R
S
	​

 in Fig. 4.9, p. 197!), the star appears to slow down drastically as it approaches 
𝑟
=
𝑅
𝑆
r=R
S
	​

.

Extreme Gravitational Redshift:
At the same time, the wavelength of the light stretches dramatically (
𝜔
obs
∝
1
−
𝑅
𝑆
/
𝑅
→
0
ω
obs
	​

∝
1−R
S
	​

/R
	​

→0
).

Visible light shifts to infrared 
→
→
 microwaves 
→
→
 radio waves.

Exponential Fade to Black (The crucial real-world detail!):
Not only does each photon lose energy, fewer and fewer photons per second arrive at your telescope (time dilation spreads them out!).
How fast does the star go dark?
The brightness drops exponentially as 
𝐿
(
𝑡
)
∝
𝑒
−
𝑡
/
𝑡
0
L(t)∝e
−t/t
0
	​

, where for a solar-mass star 
𝑡
0
∼
𝑅
𝑆
𝑐
∼
10
 microseconds
t
0
	​

∼
c
R
S
	​

	​

∼10 microseconds
!

Stage 3: A Fraction of a Second Later — Total Blackness

Within a few milliseconds, the very last photon the star's surface emitted just before crossing 
𝑟
=
𝑅
𝑆
r=R
S
	​

 arrives at your telescope (shifted to ultra-long radio wavelengths).

Do you see a frozen glowing ball sitting there for billions of years?
No! That's a common misconception. Since a star emits a finite number of photons before crossing 
𝑟
=
𝑅
𝑆
r=R
S
	​

, after a few milliseconds there are literally no more photons arriving!

So what you actually see with your eyes is:

A bright collapsing star,

Which suddenly turns red, dims, and winks out into a completely pitch-black circular shadow in less than a blink of an eye!

Meanwhile, gravity outside never changes: Your spaceship feels the exact same gravitational pull the whole time, and planets keep orbiting normally around the dark sphere.

Side-by-Side Comparison (Star vs. You)
What happens	Star's POV	Your POV (Outside)
Crossing 
𝑟
=
𝑅
𝑆
r=R
S
	​

	Happens smoothly in milliseconds; nothing special felt locally.	Never seen! Light from 
𝑟
=
𝑅
𝑆
r=R
S
	​

 takes infinite time 
𝑡
→
∞
t→∞
 to escape.
Visual appearance	Everything keeps collapsing rapidly inward.	Star slows down, turns red, and fades to total black in milliseconds.
Reaching 
𝑟
=
0
r=0
	Reached in 
∼
10
𝜇
s
∼10μs
 after crossing 
𝑅
𝑆
R
S
	​

 (classical GR breaks down).	Completely hidden behind the horizon; causally invisible to you forever.
Gravity outside	—	Completely unchanged (static Schwarzschild field of mass 
𝑀
M
).

(And that pitch-black shadow surrounded by a glowing ring of bent background/accretion light is literally what the Event Horizon Telescope photographed in M87* and Sagittarius A*!)

---

### User

and so, f rom that blackness point, as an astronaut watching, I can assume that everything has already hit the singularity on their proper time, but what about my time  ?

---

### Model

In relativity, there is no single universal clock linking your spaceship outside to the inside of the black hole, so what happens "in your time" depends on which physical question you ask.

Here are the three exact answers for your wristwatch outside:

1. When do you see the star cross 
𝑟
=
𝑅
𝑆
r=R
S
	​

 or hit 
𝑟
=
0
r=0
? 
⟶
⟶
 Never.

As your wristwatch ticks 
1
 s
,
1
 hour
,
10
 billion years
⋯
→
+
∞
1 s,1 hour,10 billion years⋯→+∞
, no signal from 
𝑟
≤
𝑅
𝑆
r≤R
S
	​

 will ever reach you.

After the first few milliseconds (when the star fades to black), you just watch an unchanging black shadow for the rest of eternity.

2. Which "now" slice on your clock hits the singularity? 
⟶
⟶
 Depends on your coordinate convention!

Because the interior and your spaceship are causally disconnected (no light signal can go from inside to you), "what is happening inside at the same time as my wristwatch reads 
𝑇
T
" is just a matter of choosing coordinates (relativity of simultaneity):

In Schwarzschild time 
𝑡
t
: Since 
𝑡
→
+
∞
t→+∞
 right at the horizon 
𝑟
=
𝑅
𝑆
r=R
S
	​

, even at 
𝑡
=
10
100
 years
t=10
100
 years
, the 
𝑡
=
const
t=const
 slice still cuts the star outside 
𝑟
=
𝑅
𝑆
r=R
S
	​

. In 
𝑡
t
-time, it never crosses the horizon.

In Kruskal time 
𝑇
T
 (or free-fall coordinates): Those slices go smoothly across the horizon, and in those coordinates the star hits 
𝑟
=
0
r=0
 a fraction of a second after it started collapsing.

3. The True, Coordinate-Independent Clock Test: "When is it too late to reach them?" 
⟶
⟶
 Within milliseconds!

If you want a purely physical answer on your own wristwatch that does not depend on coordinates, ask this:

"Up until what time on my wristwatch can I fire a laser beam inward (at the speed of light) and still hit the star before it reaches 
𝑟
=
0
r=0
?"

Look at Fig. 4.18 (p. 227):

A laser you fire inward moves up-left at 
45
∘
45
∘
 (along a line of constant 
𝑉
V
).

The star hits the singularity at some finite 
𝑉
hit
V
hit
	​

.

Once your spaceship passes 
𝑉
=
𝑉
hit
V=V
hit
	​

—which happens just milliseconds after the star goes dark!—not even a beam of light you send inward can catch the star before it hits 
𝑟
=
0
r=0
.

The Bottom Line

Can you assume on your clock that it's already over?
Yes, in the only physical sense that matters: after a few milliseconds on your wristwatch, you are permanently out of reach—you can never send a signal to the star again, and even if you dive into the black hole yourself, you will find only empty vacuum.

Meanwhile, your own clock outside simply keeps ticking normally toward 
+
∞
+∞
.

---

### User

and so, it is not the concentrated mass "at the singularity" that holds the blackhole ? for real ? it is that the curvature outside is frozen for eternity or near eternity ?

---

### Model

Yes, for real! That is genuinely one of the biggest mindset shifts when going from Newtonian gravity to General Relativity.

Let's lock in why this is actually true in Einstein's theory (not just a trick of words):

1. In General Relativity, you don't need mass "pulling right now" at 
𝑟
=
0
r=0

Newtonian gravity is instantaneous action-at-a-distance: at every instant 
𝑡
t
, you look at where the mass 
𝑀
M
 is right now at 
𝑟
=
0
r=0
, and draw force arrows outward from it. If the mass vanished, gravity everywhere would vanish instantly.

General Relativity is a local field theory (just like Maxwell's electromagnetism!).

The gravitational field (the curvature of spacetime) at your spaceship is not caused instantaneously by whatever is at 
𝑟
=
0
r=0
 right now.

It is determined by causality: by what was inside your past lightcone.

Trace your past lightcone backward from your spaceship today (Fig. 4.18, green down-left line from 
𝐸
E
): it hits the collapsing star before it crossed the horizon!

2. Why does the curvature stay "frozen" outside?

Because spacetime curvature sustains itself in vacuum once it is created, unless something carries that energy away:

Just like a light wave keeps traveling across empty space long after the lightbulb was turned off, or a static electric field sits in empty space around a region where charge passed through, the Schwarzschild metric satisfies the vacuum Einstein equations 
𝑅
𝜇
𝜈
=
0
R
μν
	​

=0
 all by itself!

And why can't that curvature just relax back to flat space?

Conservation of energy: The total mass-energy 
𝑀
M
 of the collapsing star cannot disappear.

Birkhoff's theorem: A spherically symmetric vacuum cannot radiate gravitational waves to carry 
𝑀
M
 away.

The horizon: Nothing inside 
𝑟
≤
𝑅
𝑆
r≤R
S
	​

 can send any causal influence back out into Region I.

So yes: the outside gravitational field of a black hole is literally a self-sustaining, frozen geometric imprint left behind in vacuum by the star as it collapsed!

3. Wait—is it frozen for eternity, or near eternity?

Classically (pure GR): Yes, for eternity (forever). Once formed, an isolated Schwarzschild (or Kerr) black hole stays unchanged forever.

With Quantum Mechanics (Hawking radiation): For "near eternity." Quantum effects right around the horizon very slowly convert that curved-spacetime energy 
𝑀
𝑐
2
Mc
2
 into outgoing thermal radiation (photons, etc.), causing the black hole to shrink and eventually evaporate—over roughly 
10
67
10
67
 years for a solar-mass black hole (trillions of trillions of trillions of times longer than the current age of the universe, 
1.4
×
10
10
1.4×10
10
 years!).

So for all practical purposes in astrophysics—and completely in classical GR—yes: the black hole you orbit is a frozen geometric fossil of curved vacuum spacetime, sustained by the conserved energy of the star that collapsed into it.

---

### User

so the WHOLE mass-energy M of the collapsing star is stored into the curvature ? or is part of it truly the matter at the singularity still ?

---

### Model

This is a subtle point where you have to separate pure classical GR from quantum reality—and understand one weird rule about how General Relativity defines "mass":

1. In General Relativity, "Mass 
𝑀
M
" is NOT Stored in One Place

In Newtonian physics, you can point to a ball and say "all the mass 
𝑀
M
 is inside that ball."
In General Relativity, you cannot localize gravitational energy to a specific point (because by the Equivalence Principle, at any single point you can choose a Local Inertial Frame where gravity disappears locally!).

Instead, the mass 
𝑀
M
 of a black hole is a global property of the entire spacetime geometry—measured by how strongly space and time curve far away (via Kepler's law or light deflection, just like in Section 4.2.2).

2. What carries 
𝑀
M
: Curvature vs. Matter at the Singularity?

Look at Fig. 4.17 and Fig. 4.18 in your notes:

Proof that pure vacuum curvature alone can carry 
𝑀
M
:
Look at the eternal Schwarzschild black hole (Fig. 4.17, p. 225). That solution has 
𝑇
𝜇
𝜈
=
0
T
μν
	​

=0
 everywhere in the entire universe for all time—there is literally zero matter anywhere, not even a collapsing star! Yet it still has mass 
𝑀
M
 and bends orbits at infinity. So pure curved vacuum geometry can carry 100% of 
𝑀
M
 on its own.

In a realistic collapsing star (Fig. 4.18, p. 227):
What carries 
𝑀
M
 depends on which "slice of now" you draw across the diagram:

On any Schwarzschild 
𝑡
=
const
t=const
 slice (or any early Kruskal slice): the slice still passes right through the collapsing star (grey region) before it hits 
𝑟
=
0
r=0
. On that slice, the matter of the star is still there—so 
𝑀
M
 is the star's matter energy plus its negative gravitational binding energy.

On a late Kruskal slice after the star hits 
𝑟
=
0
r=0
: the slice only passes through empty vacuum (
𝑇
𝜇
𝜈
=
0
T
μν
	​

=0
) from the horizon out to infinity, and its boundary hits the 
𝑟
=
0
r=0
 singularity. On that slice, there is no classical matter left—the geometry itself keeps carrying the conserved mass 
𝑀
M
 (just like in the eternal black hole!).

3. And in Nature (Beyond Classical GR)?

In the real universe, where classical singularities don't literally erase matter:

The matter-energy of the dead star doesn't vanish into nothing—it gets compressed into whatever quantum-gravity state replaces 
𝑟
=
0
r=0
 (e.g., a Planck-density core or stringy fuzzball).

That total energy 
𝑀
𝑐
2
Mc
2
 remains conserved in the black hole system (manifesting outside as the frozen Schwarzschild/Kerr curvature of mass 
𝑀
M
), until over 
10
67
 years
10
67
 years
 Hawking radiation carries that energy back out into empty space as photons and particles!

The Short Answer

Classically (in GR equations): Yes—once the star reaches 
𝑟
=
0
r=0
, the remaining spacetime is pure vacuum, and 100% of the mass 
𝑀
M
 is encoded in the spacetime curvature (just like the eternal black hole of Fig. 4.17).

Fundamentally (in quantum physics): The matter-energy of the star is still conserved inside the quantum core that replaces the classical singularity, and its gravitational imprint outside stays locked in as curvature of mass 
𝑀
M
.

---

### User

but that would mean in quantum physics that the matter-energy of the star being conserved AND being inside the blackhole, it can still affect the outside to maintin the curvature !???

---

### Model

Aha—what an awesome catch! No, it does NOT violate causality (nothing from inside needs to reach outward to "maintain" the curvature!).

Here is why there is zero contradiction between "nothing inside can affect the outside" and "the outside stays curved":

1. Why doesn't the inside need to "push" on the outside to keep it curved?

Think about Newton/Gauss's Law or a charged sphere in electromagnetism:

Suppose you have a charged star, and it collapses behind a horizon.

Does the electron sitting at the center right now need to continuously send out new messages saying "Hey, I'm still here, keep the electric field pointing outward!"?

No! The electric field lines at 
𝑟
=
1
 light-year
r=1 light-year
 were already established before the collapse. Because electric flux is conserved by Gauss's law (
∇
⋅
𝐸
⃗
=
0
∇⋅
E
=0
 in vacuum), those field lines cannot just disappear on their own! The only way the field at 
𝑟
=
1
 light-year
r=1 light-year
 could ever change is if a new signal (an electromagnetic wave) traveled outward from inside to tell it to change—and since nothing can leave the horizon, the outside field is guaranteed to stay unchanged forever!

Gravity works the exact same way!

In General Relativity, the Einstein equations satisfy local conservation laws (the Bianchi identities 
∇
𝜇
𝐺
𝜇
𝜈
=
0
∇
μ
	​

G
μ
ν
	​

=0
).

Once the star creates the curved spacetime around it before crossing the horizon, the curvature outside maintains itself automatically by the vacuum equations 
𝑅
𝜇
𝜈
=
0
R
μν
	​

=0
!

No "graviton" or signal has to climb out of the event horizon to hold the planets in orbit. In fact, because nothing can climb out of the horizon, the outside curvature is forbidden from changing!

2. What if the matter inside changes shape or bounces inside the horizon?

Suppose inside the horizon (
𝑟
<
𝑅
𝑆
r<R
S
	​

), the quantum core wobbles wildly, bounces around, or turns into a fuzzball (while staying trapped inside 
𝑟
<
𝑅
𝑆
r<R
S
	​

):

Can an astronaut orbiting outside tell the difference?
NO! Not a single ripple, photon, or gravitational wave from inside 
𝑟
<
𝑅
𝑆
r<R
S
	​

 can cross the horizon outward.

The outside metric doesn't care what the matter inside is doing—it only knows the conserved total mass 
𝑀
M
 (and angular momentum 
𝐽
J
 and charge 
𝑄
Q
) that was imprinted on the exterior geometry before the horizon formed (this is the famous "No-Hair Theorem")!

3. Wait—then how does Hawking radiation eventually carry the mass out?

Good question! Even Hawking radiation does not climb out from inside the horizon!

Hawking radiation is created in the quantum vacuum right outside the event horizon (
𝑟
>
𝑅
𝑆
r>R
S
	​

), where strong spacetime curvature excites virtual particle-antiparticle pairs:

One particle escapes to infinity (carrying positive energy 
+
𝐸
+E
 away to Earth).

Its partner falls inward across the horizon carrying negative energy (
−
𝐸
−E
), which lowers the black hole's total mass 
𝑀
→
𝑀
−
𝐸
/
𝑐
2
M→M−E/c
2
!

So nothing ever escapes from inside 
𝑟
<
𝑅
𝑆
r<R
S
	​

—even during quantum evaporation!

The Takeaway

The quantum core inside does not reach out across the horizon to "maintain" the external curvature. Rather:

The star built the external curvature before the horizon formed (in your past lightcone).

Because of energy conservation + causality (nothing can escape 
𝑟
<
𝑅
𝑆
r<R
S
	​

 to tell the outside to change), the external curvature simply stays locked in place on its own!

---

### User

but if it shrinks the blackhole, does that mean at somepoint we'll know whats at the singularity ? bcs I mean, if there is still part of the matter that is there
bcs if you tell me part of the mass/energy is stored in the curvature, part of it it still in the mass right ?

---

### Model

You just stumbled right onto one of the deepest unsolved problems in modern physics—literally the Black Hole Information Paradox (which Stephen Hawking, Kip Thorne, Leonard Susskind, and thousands of physicists have fought over for 50 years)!

Let's unpack both parts of your question carefully:

1. Wait—is the mass split "half in the matter, half in the curvature"?

No—don't think of 
𝑀
M
 as two separate buckets ("50% in the core + 50% in the outside curvature"), because then if the outside shrinks to zero, you'd worry there's still a "missing 50% core" sitting inside!

Instead, the total mass 
𝑀
M
 of the whole black hole system is a single conserved number:

As Hawking radiation carries energy 
𝐸
E
 away to infinity, the total mass 
𝑀
M
 shrinks (
𝑀
→
𝑀
−
𝐸
/
𝑐
2
M→M−E/c
2
).

Remember those negative-energy partner particles falling inward into the black hole? They travel inward and reduce the mass-energy of the interior core by the exact same amount 
−
𝐸
−E
, while simultaneously shrinking the exterior curvature and the horizon radius 
𝑅
𝑆
=
2
𝐺
𝑀
𝑐
2
R
S
	​

=
c
2
2GM
	​

!

So both the horizon and the interior energy shrink together toward 
𝑀
→
0
M→0
!

2. When 
𝑀
M
 shrinks down near the Planck mass, DO we finally see what's at the singularity?!

YES—that is the exact million-dollar question of quantum gravity!

Think about what happens at the very end of Hawking evaporation:

As 
𝑀
M
 shrinks, the black hole gets smaller and hotter (
𝑇
Hawking
∝
1
𝑀
T
Hawking
	​

∝
M
1
	​

).

Eventually, 
𝑅
𝑆
R
S
	​

 shrinks all the way down to the Planck length (
ℓ
𝑃
∼
10
−
35
 m
ℓ
P
	​

∼10
−35
 m
) and 
𝑀
M
 reaches the Planck mass (
𝑀
𝑃
∼
10
−
8
 kg
M
P
	​

∼10
−8
 kg
, about the mass of a flea egg!).

At that moment, the horizon is no longer hiding a macroscopic black hole—the whole object is now a single tiny quantum-gravity nugget!

And here are the three competing possibilities for what happens next (and whether we "find out what was inside"):

Possibility A — Complete Evaporation (Info comes out in the radiation):
The black hole finishes evaporating in a final burst of particles and disappears completely (
𝑀
=
0
M=0
), leaving empty flat space.
Modern consensus (Page curve / AdS-CFT): Quantum information about the original star is encoded subtly in the Hawking radiation emitted over the black hole's lifetime, so nothing is lost—though we still don't fully agree on the exact mechanism!

Possibility B — A Planck-scale Remnant:
Evaporation stops when 
𝑀
∼
𝑀
𝑃
M∼M
P
	​

, leaving behind a stable, microscopic particle-like remnant holding all the information of what fell in. (Most physicists dislike this because a tiny remnant would have to store an absurdly huge amount of quantum states.)

Possibility C — White Hole Transition / Final Burst ("Planck Star"):
When the shrinking horizon meets the quantum core inside, the core finally becomes visible to the outside universe (in a kind of quantum tunneling into a white hole or explosion), releasing the leftover matter-energy!

Summary

No, there isn't a hidden "extra half" of mass left behind: Hawking radiation's negative-energy partners cancel the interior mass-energy down alongside the exterior 
𝑅
𝑆
R
S
	​

.

Yes, at the end of evaporation (
𝑅
𝑆
∼
ℓ
𝑃
R
S
	​

∼ℓ
P
	​

), the horizon disappears and exposes the quantum-gravity core! Right now, nobody on Earth knows for sure which of A, B, or C happens at that final Planck-scale instant—because solving it requires a complete theory of quantum gravity.

---

### User

so the total mass of the dying star is sotred AT THE SAME TIME in the curvature, and the matter stuck inside the singularity ?

this is so confusing

---

### Model

Let's clear up that confusion in 30 seconds with a simple analogy—because no, the mass isn't "duplicated" or stored in two separate piles at the same time!

The Best Analogy: A Bank Account vs. The Balance Displayed on Your Phone

Think of:

The Star / Core = the physical money inside a locked vault.

The Exterior Curvature (
𝑀
M
) = the gravitational readout outside (just like an electric field around a charged box, or the weight reading on a scale under a closed box!).

It is the exact same mass-energy 
𝑀
M
, viewed in two ways:

Inside the closed box is the matter/energy (total = 
𝑀
M
).

Outside the closed box, the field lines / spacetime curvature reflect that exact total 
𝑀
M
 (just like Gauss's law: 
Φ
𝐸
=
𝑄
inside
/
𝜀
0
Φ
E
	​

=Q
inside
	​

/ε
0
	​

—the electric field outside doesn't "double-count" the charge 
𝑄
Q
, it is the gravitational/electric manifestation of 
𝑄
Q
!).

Now look at how both views fit together without any double-counting:

Before the star finishes collapsing (or in Quantum Gravity):
The total mass-energy of the system is 
𝑀
M
 (not 
2
𝑀
2M
!).

Inside the black hole is the collapsed matter-energy (
𝑀
M
).

Outside the black hole is the curved spacetime associated with that 
𝑀
M
.

Just like an electron's electric field 
𝐸
=
𝑘
𝑞
/
𝑟
2
E=kq/r
2
 is not "a second copy of 
𝑞
q
", the Schwarzschild curvature is simply the gravitational field of that 
𝑀
M
.

Why did classical GR say "it's all in the curvature" earlier?
Only because classical GR has a mathematical glitch at 
𝑟
=
0
r=0
:

In classical GR, if you take a slice after the star hits the hole at 
𝑟
=
0
r=0
, the star's matter vanishes off the edge of the manifold, yet the vacuum spacetime outside still keeps the exact gravitational imprint 
𝑀
M
!

In quantum gravity, there is no hole at 
𝑟
=
0
r=0
, so the energy doesn't vanish off the edge—it stays in the quantum core, and the exterior curvature is simply its gravitational field!

What happens during Hawking evaporation?

Suppose 
1
 kg
1 kg
 of Hawking radiation flies away to infinity.

Simultaneously, 
−
1
 kg
−1 kg
 of negative energy falls inward and cancels 
1
 kg
1 kg
 of the core inside.

Total mass-energy of the core drops from 
𝑀
→
𝑀
−
1
 kg
M→M−1 kg
.

And the exterior curvature weakens from 
𝑀
→
𝑀
−
1
 kg
M→M−1 kg
.

Everything stays 100% consistent: there is only ever ONE 
𝑀
M
!

One-sentence summary to cure the headache:

The exterior curvature is NOT a second separate stash of mass—it is simply the gravitational field representing the single total mass-energy 
𝑀
M
 of the black hole system.

---

### User

ooooooh, so its just like the curvature doesnt "store" the energy then ? it cant right ? it must mean that it is just the leftover print of the energy that was there before ?

---

### Model

YES!! You completely got it!!

Look at how clean and natural the whole picture becomes now:

The exterior curvature is NOT a separate battery storing a second copy of 
𝑀
M
.
Think of it just like an electric field 
𝐸
⃗
=
𝑄
4
𝜋
𝜀
0
𝑟
2
𝑟
^
E
=
4πε
0
	​

r
2
Q
	​

r
^
 outside a charged box:

The electric field outside isn't "storing a duplicate charge 
𝑄
Q
"; it is just the external field/imprint generated by the charge 
𝑄
Q
 inside!

In the exact same way, the Schwarzschild curvature outside 
𝑟
=
𝑅
𝑆
r=R
S
	​

 is the external gravitational imprint of the total mass-energy 
𝑀
M
 that collapsed inside!

Why does that imprint stay frozen outside even if classical GR says the star hit the "end of time" at 
𝑟
=
0
r=0
?

Because of causality: once the star crosses 
𝑟
=
𝑅
𝑆
r=R
S
	​

, nothing from inside can ever send a signal outward to change the field outside.

And because of conservation of energy + Birkhoff's theorem: the field lines/curvature created before the horizon formed cannot just vanish on their own—they are locked into the static Schwarzschild geometry of mass 
𝑀
M
!

(One tiny technical footnote, just so you never get tripped up in advanced GR: gravitational waves—like the ripples LIGO detects—do carry genuine energy on their own through empty vacuum! But for a static Schwarzschild black hole with no waves, the 
1
/
𝑟
1/r
 curvature outside is simply the locked-in gravitational imprint of the black hole's conserved mass 
𝑀
M
.)

Everything fits together with zero paradoxes now! You've basically mastered the conceptual heart of Chapter 4.

---

### User

kk, back to the course, 4.199 and so

why is he just swapping sides and saying "look, I extended it to the inside", it feels kinda ... cheating ?

---

### Model

Your instinct is 100% right—you cannot actually glue the exterior and interior together in 
(
𝑡
,
𝑟
)
(t,r)
 coordinates!

That is why Section 4.6.1 is titled "a conundrum"—the author is deliberately showing you why 
(
𝑡
,
𝑟
)
(t,r)
 coordinates break down at 
𝑟
=
𝑅
𝑆
r=R
S
	​

, to motivate switching to Eddington-Finkelstein coordinates in Section 4.6.2!

Here are the two things happening in Eqs. (4.199)–(4.204):

1. Where the "swapped" equations (4.199)–(4.202) come from mathematically

Back in Eq. (4.145) (p. 195), radial light rays satisfy:

d
𝑟
d
𝑡
=
±
(
1
−
𝑅
𝑆
𝑟
)
dt
dr
	​

=±(1−
r
R
S
	​

	​

)

Integrating this gave Eq. (4.149):

𝑡
=
±
[
𝑟
+
𝑅
𝑆
ln
⁡
∣
𝑟
𝑅
𝑆
−
1
∣
]
+
𝐶
t=±[r+R
S
	​

ln
	​

R
S
	​

r
	​

−1
	​

]+C

Now look at the sign of 
(
1
−
𝑅
𝑆
𝑟
)
(1−
r
R
S
	​

	​

)
 in the two regions:

Outside (
𝑟
>
𝑅
𝑆
r>R
S
	​

): 
(
1
−
𝑅
𝑆
𝑟
)
(1−
r
R
S
	​

	​

)
 is positive, and 
∣
𝑟
𝑅
𝑆
−
1
∣
=
𝑟
𝑅
𝑆
−
1
	​

R
S
	​

r
	​

−1
	​

=
R
S
	​

r
	​

−1
.

The 
+
+
 branch gives 
d
𝑟
d
𝑡
>
0
dt
dr
	​

>0
 (outward) 
⟹
⟹
 Eq. (4.199).

The 
−
−
 branch gives 
d
𝑟
d
𝑡
<
0
dt
dr
	​

<0
 (inward) 
⟹
⟹
 Eq. (4.201).

Inside (
0
<
𝑟
<
𝑅
𝑆
0<r<R
S
	​

): 
(
1
−
𝑅
𝑆
𝑟
)
(1−
r
R
S
	​

	​

)
 becomes negative (since 
𝑅
𝑆
/
𝑟
>
1
R
S
	​

/r>1
), and 
∣
𝑟
𝑅
𝑆
−
1
∣
=
1
−
𝑟
𝑅
𝑆
	​

R
S
	​

r
	​

−1
	​

=1−
R
S
	​

r
	​

.

Because of that extra minus sign, the 
+
+
 branch now gives 
d
𝑟
d
𝑡
<
0
dt
dr
	​

<0
 (inward) 
⟹
⟹
 Eq. (4.202).

And the 
−
−
 branch now gives 
d
𝑟
d
𝑡
>
0
dt
dr
	​

>0
 (outward) 
⟹
⟹
 Eq. (4.200).

So the 
+
+
 and 
−
−
 formulas literally swap roles across 
𝑟
=
𝑅
𝑆
r=R
S
	​

!

2. Why you CANNOT actually "extend" spacetime this way (Why it feels like cheating!)

Look at what the author immediately points out right below Eqs. (4.203)–(4.204):

(
𝑡
,
𝑟
)
(t,r)
 coordinates blow up at 
𝑟
=
𝑅
𝑆
r=R
S
	​

:
Look at the vertical green line 
𝑟
=
𝑅
𝑆
r=R
S
	​

 in Fig. 4.14 (p. 210). Both sets of light rays pile up asymptotically against 
𝑟
=
𝑅
𝑆
r=R
S
	​

 (because 
ln
⁡
∣
𝑟
/
𝑅
𝑆
−
1
∣
→
−
∞
ln∣r/R
S
	​

−1∣→−∞
). You cannot cross 
𝑟
=
𝑅
𝑆
r=R
S
	​

 in 
(
𝑡
,
𝑟
)
(t,r)
 coordinates—the exterior (
𝑟
>
𝑅
𝑆
r>R
S
	​

) and interior (
0
<
𝑟
<
𝑅
𝑆
0<r<R
S
	​

) are two completely disconnected coordinate charts!

We don't even know which way "future" points inside:
Because 
𝑔
𝑡
𝑡
>
0
g
tt
	​

>0
 (spacelike) and 
𝑔
𝑟
𝑟
<
0
g
rr
	​

<0
 (timelike) for 
𝑟
<
𝑅
𝑆
r<R
S
	​

 (Eqs. 4.203–4.204), 
𝑡
t
 is no longer time inside! So knowing whether 
d
𝑟
d
𝑡
dt
dr
	​

 is positive or negative doesn't tell you which direction is the future and which is the past.

In fact, 
(
𝑡
,
𝑟
)
(t,r)
 for 
0
<
𝑟
<
𝑅
𝑆
0<r<R
S
	​

 is ambiguous:
The author explicitly admits at the bottom of p. 209:

"Can we do it in a way that is consistent with the causal structure in the region 
𝑟
>
𝑅
𝑆
r>R
S
	​

, so that we can 'glue' these regions smoothly through the hypersurface 
𝑟
=
𝑅
𝑆
r=R
S
	​

? We won't be able to address these questions in 
(
𝑡
,
𝑟
)
(t,r)
 coordinates because they are pathological as we approach 
𝑟
=
𝑅
𝑆
r=R
S
	​

."

(And as you'll see in Sections 4.6.2 and 4.6.3, depending on how you fix that pathology—using infalling 
𝑣
v
 or outgoing 
𝑢
u
—that disconnected 
0
<
𝑟
<
𝑅
𝑆
0<r<R
S
	​

 patch actually glues onto two completely different regions: either the black hole interior or the white hole interior!)

---

### User

explain 4.217

how can I easily compute the det of a 4x4 matrix ?

---

### Model

Here are both the step-by-step algebra for Eq. (4.217) and the fastest trick for 
4
×
4
4×4
 determinants in GR.

1. Explaining Eq. (4.217) 
→
→
 Eq. (4.218)

Start from the definition of 
𝑣
v
 in Eq. (4.216):

𝑣
=
𝑡
+
𝑟
+
𝑅
𝑆
ln
⁡
∣
𝑟
𝑅
𝑆
−
1
∣
v=t+r+R
S
	​

ln
	​

R
S
	​

r
	​

−1
	​


Take the differential 
d
𝑣
dv
 (using 
d
d
𝑥
ln
⁡
∣
𝑥
∣
=
1
𝑥
dx
d
	​

ln∣x∣=
x
1
	​

, which works for both positive and negative arguments):

d
𝑣
=
d
𝑡
+
d
𝑟
+
𝑅
𝑆
1
𝑅
𝑆
d
𝑟
𝑟
𝑅
𝑆
−
1
=
d
𝑡
+
(
1
+
1
𝑟
𝑅
𝑆
−
1
)
d
𝑟
dv=dt+dr+R
S
	​

R
S
	​

r
	​

−1
R
S
	​

1
	​

dr
	​

=dt+(1+
R
S
	​

r
	​

−1
1
	​

)dr

Flip the sign in the denominator (
𝑟
𝑅
𝑆
−
1
=
−
(
1
−
𝑟
𝑅
𝑆
)
R
S
	​

r
	​

−1=−(1−
R
S
	​

r
	​

)
):

d
𝑣
=
d
𝑡
+
(
1
−
1
1
−
𝑟
/
𝑅
𝑆
)
d
𝑟
(Eq. 4.217)
dv=dt+(1−
1−r/R
S
	​

1
	​

)dr(Eq. 4.217)

Now put the bracket over a common denominator to get Eq. (4.218):

1
−
1
1
−
𝑟
/
𝑅
𝑆
=
(
1
−
𝑟
/
𝑅
𝑆
)
−
1
1
−
𝑟
/
𝑅
𝑆
=
−
𝑟
/
𝑅
𝑆
1
−
𝑟
/
𝑅
𝑆
1−
1−r/R
S
	​

1
	​

=
1−r/R
S
	​

(1−r/R
S
	​

)−1
	​

=
1−r/R
S
	​

−r/R
S
	​

	​


Divide both top and bottom by 
−
𝑟
/
𝑅
𝑆
−r/R
S
	​

:

=
1
1
−
𝑅
𝑆
/
𝑟
⟹
d
𝑣
=
d
𝑡
+
1
1
−
𝑅
𝑆
/
𝑟
d
𝑟
(Eq. 4.218)
=
1−R
S
	​

/r
1
	​

⟹dv=dt+
1−R
S
	​

/r
1
	​

dr(Eq. 4.218)

(Quick check: since 
𝑣
=
const
v=const
 along inward light rays where 
d
𝑡
=
−
1
1
−
𝑅
𝑆
/
𝑟
d
𝑟
dt=−
1−R
S
	​

/r
1
	​

dr
, you can skip the 
ln
⁡
ln
 derivative entirely—
d
𝑣
dv
 must vanish when 
d
𝑡
+
1
1
−
𝑅
𝑆
/
𝑟
d
𝑟
=
0
dt+
1−R
S
	​

/r
1
	​

dr=0
!)

2. How to easily compute the 
det
⁡
det
 of a 
4
×
4
4×4
 metric (Eq. 4.221)

First, write the line element (4.220) as a 
4
×
4
4×4
 symmetric matrix:

d
𝑠
2
=
−
(
1
−
𝑅
𝑆
𝑟
)
d
𝑣
2
+
2
d
𝑣
d
𝑟
+
𝑟
2
d
𝜃
2
+
𝑟
2
sin
⁡
2
𝜃
d
𝜙
2
ds
2
=−(1−
r
R
S
	​

	​

)dv
2
+2dvdr+r
2
dθ
2
+r
2
sin
2
θdϕ
2

(Watch out for the factor of 
2
2
: since 
2
d
𝑣
d
𝑟
=
1
d
𝑣
d
𝑟
+
1
d
𝑟
d
𝑣
2dvdr=1dvdr+1drdv
, the off-diagonal entries are 
𝑔
𝑣
𝑟
=
𝑔
𝑟
𝑣
=
1
g
vr
	​

=g
rv
	​

=1
, not 
2
2
!)

g_{\mu\nu} = \begin{pmatrix}
-\left(1 - \frac{R_S}{r}\right) & 1 & 0 & 0 \
1 & 0 & 0 & 0 \
0 & 0 & r^2 & 0 \
0 & 0 & 0 & r2\sin2\theta
\end{pmatrix}

The Golden Trick in GR: Block-Diagonal Splitting!

Almost every 
4
×
4
4×4
 matrix you meet in General Relativity has lots of zeros. Whenever a matrix splits into square blocks along the diagonal with zeros elsewhere:

det
⁡
(
𝐴
	
0


0
	
𝐵
)
=
(
det
⁡
𝐴
)
×
(
det
⁡
𝐵
)
det(
A
0
	​

0
B
	​

)=(detA)×(detB)

You never have to use a messy 
4
×
4
4×4
 expansion—just compute two tiny 
2
×
2
2×2
 determinants:

Top-left 
2
×
2
2×2
 block (
𝑣
,
𝑟
v,r
):

det
⁡
𝐴
=
det
⁡
(
−
(
1
−
𝑅
𝑆
𝑟
)
	
1


1
	
0
)
=
[
−
(
1
−
𝑅
𝑆
𝑟
)
]
(
0
)
−
(
1
)
(
1
)
=
−
1
detA=det(
−(1−
r
R
S
	​

	​

)
1
	​

1
0
	​

)=[−(1−
r
R
S
	​

	​

)](0)−(1)(1)=−1

(Notice 
𝑅
𝑆
R
S
	​

 completely cancels out because 
𝑔
𝑟
𝑟
=
0
g
rr
	​

=0
! That's why 
det
⁡
𝑔
detg
 never vanishes or blows up at 
𝑟
=
𝑅
𝑆
r=R
S
	​

!)

Bottom-right 
2
×
2
2×2
 block (
𝜃
,
𝜙
θ,ϕ
):

det
⁡
𝐵
=
det
⁡
(
𝑟
2
	
0


0
	
𝑟
2
sin
⁡
2
𝜃
)
=
𝑟
2
⋅
𝑟
2
sin
⁡
2
𝜃
=
𝑟
4
sin
⁡
2
𝜃
detB=det(
r
2
0
	​

0
r
2
sin
2
θ
	​

)=r
2
⋅r
2
sin
2
θ=r
4
sin
2
θ

Multiply them together:

det
⁡
𝑔
=
(
−
1
)
×
(
𝑟
4
sin
⁡
2
𝜃
)
=
−
𝑟
4
sin
⁡
2
𝜃
(Eq. 4.221)
detg=(−1)×(r
4
sin
2
θ)=−r
4
sin
2
θ(Eq. 4.221)

(General tip if a 
4
×
4
4×4
 matrix isn't quite block-diagonal: always Laplace-expand along the row or column with the most zeros! If a row/column has three zeros and one entry 
𝑎
𝑖
𝑗
a
ij
	​

, the 
4
×
4
4×4
 determinant immediately collapses to 
(
−
1
)
𝑖
+
𝑗
𝑎
𝑖
𝑗
(−1)
i+j
a
ij
	​

 times a single 
3
×
3
3×3
 determinant.)

---

### User

and how does that tell me its invertible ?

---

### Model

From basic linear algebra, there is one universal rule for square matrices:

A square matrix 
𝑀
M
 is invertible if and only if 
det
⁡
(
𝑀
)
≠
0
det(M)

=0
 (and its entries are finite).

Here is why checking 
det
⁡
𝑔
=
−
𝑟
4
sin
⁡
2
𝜃
detg=−r
4
sin
2
θ
 immediately proves the metric is invertible everywhere for 
𝑟
>
0
r>0
 (including right at 
𝑟
=
𝑅
𝑆
r=R
S
	​

!):

1. Why 
det
⁡
𝑔
≠
0
detg

=0
 guarantees 
𝑔
𝜇
𝜈
g
μν
 exists

Remember how you find the inverse of any matrix 
𝑀
M
:

𝑀
−
1
=
1
det
⁡
(
𝑀
)
adj
(
𝑀
)
M
−1
=
det(M)
1
	​

adj(M)

where 
adj
(
𝑀
)
adj(M)
 is the adjugate matrix (built from cofactors of 
𝑀
M
).

As long as every entry of 
𝑔
𝜇
𝜈
g
μν
	​

 is finite (no 
1
/
0
1/0
 blow-up!) AND 
det
⁡
𝑔
≠
0
detg

=0
 (so we don't divide by zero!), the inverse matrix 
𝑔
𝜇
𝜈
g
μν
 exists and is finite everywhere!

In General Relativity, you need 
𝑔
𝜇
𝜈
g
μν
 to exist at every point of spacetime so you can raise indices, compute Christoffel symbols 
Γ
𝜇
𝜈
𝜌
=
1
2
𝑔
𝜇
𝜆
(
…
)
Γ
μ
νρ
	​

=
2
1
	​

g
μλ
(…)
, and do geometry.

2. Compare 
(
𝑡
,
𝑟
)
(t,r)
 vs. 
(
𝑣
,
𝑟
)
(v,r)
 at 
𝑟
=
𝑅
𝑆
r=R
S
	​


In Schwarzschild 
(
𝑡
,
𝑟
)
(t,r)
 coordinates:

det
⁡
𝑔
=
−
𝑟
4
sin
⁡
2
𝜃
detg=−r
4
sin
2
θ
 too—HOWEVER, the entry 
𝑔
𝑟
𝑟
=
(
1
−
𝑅
𝑆
𝑟
)
−
1
g
rr
	​

=(1−
r
R
S
	​

	​

)
−1
 blows up to 
∞
∞
 and 
𝑔
𝑡
𝑡
=
−
(
1
−
𝑅
𝑆
𝑟
)
g
tt
	​

=−(1−
r
R
S
	​

	​

)
 vanishes to 
0
0
 right at 
𝑟
=
𝑅
𝑆
r=R
S
	​

! So the coordinate chart breaks down there.

In Eddington-Finkelstein 
(
𝑣
,
𝑟
)
(v,r)
 coordinates (Eq. 4.220):

Every entry of 
𝑔
𝜇
𝜈
g
μν
	​

 is completely finite at 
𝑟
=
𝑅
𝑆
r=R
S
	​

 (for 
𝑟
>
0
r>0
).

det
⁡
𝑔
=
−
𝑟
4
sin
⁡
2
𝜃
detg=−r
4
sin
2
θ
 does not depend on 
𝑅
𝑆
R
S
	​

 at all—at 
𝑟
=
𝑅
𝑆
r=R
S
	​

, 
det
⁡
𝑔
=
−
𝑅
𝑆
4
sin
⁡
2
𝜃
≠
0
detg=−R
S
4
	​

sin
2
θ

=0
!

In fact, you can explicitly invert the 
2
×
2
2×2
 block 
𝐴
A
 right in your head:

𝐴
=
(
−
(
1
−
𝑅
𝑆
𝑟
)
	
1


1
	
0
)
⟹
𝐴
−
1
=
1
−
1
(
0
	
−
1


−
1
	
−
(
1
−
𝑅
𝑆
𝑟
)
)
=
(
0
	
1


1
	
1
−
𝑅
𝑆
𝑟
)
A=(
−(1−
r
R
S
	​

	​

)
1
	​

1
0
	​

)⟹A
−1
=
−1
1
	​

(
0
−1
	​

−1
−(1−
r
R
S
	​

	​

)
	​

)=(
0
1
	​

1
1−
r
R
S
	​

	​

	​

)

Every entry of the inverse metric 
𝑔
𝜇
𝜈
g
μν
 is completely smooth and finite at 
𝑟
=
𝑅
𝑆
r=R
S
	​

!

(And what about 
𝜃
=
0
θ=0
 or 
𝜃
=
𝜋
θ=π
, where 
sin
⁡
𝜃
=
0
sinθ=0
 makes 
det
⁡
𝑔
=
0
detg=0
? Note a tiny typo on p. 213 of the PDF: it says "
𝜃
=
0
θ=0
 and 
𝜋
/
2
π/2
", which meant 
𝜃
=
0
θ=0
 and 
𝜋
π
—the North and South poles! That vanishing is just the usual coordinate artifact of spherical coordinates at the poles, nothing physical.)

---

### User

im confused as to how easily I can integrate 4.224, cause like, its not straight up a ln, bcs of the 1/r right ?

---

### Model

You are right—you can't integrate it as a single 
ln
⁡
ln
 directly because 
𝑟
r
 is in the denominator of 
1
−
𝑅
𝑆
𝑟
1−
r
R
S
	​

	​

.

Instead, use the classic "add and subtract 
𝑅
𝑆
R
S
	​

 in the numerator" trick (the exact same trick used in Eqs. 4.146–4.148 on p. 195):

Step 1: Isolate 
d
𝑣
dv
 and clear the sub-fraction

From Eq. (4.224):

d
𝑟
=
1
2
(
1
−
𝑅
𝑆
𝑟
)
d
𝑣
⟹
d
𝑣
=
2
1
−
𝑅
𝑆
𝑟
d
𝑟
dr=
2
1
	​

(1−
r
R
S
	​

	​

)dv⟹dv=
1−
r
R
S
	​

	​

2
	​

dr

Multiply top and bottom by 
𝑟
r
 to get rid of the 
1
/
𝑟
1/r
:

d
𝑣
=
2
𝑟
𝑟
−
𝑅
𝑆
d
𝑟
dv=
r−R
S
	​

2r
	​

dr

Step 2: Add and subtract 
𝑅
𝑆
R
S
	​

 in the numerator

Rewrite 
𝑟
=
(
𝑟
−
𝑅
𝑆
)
+
𝑅
𝑆
r=(r−R
S
	​

)+R
S
	​

:

2
𝑟
𝑟
−
𝑅
𝑆
=
2
(
𝑟
−
𝑅
𝑆
)
+
𝑅
𝑆
𝑟
−
𝑅
𝑆
=
2
(
𝑟
−
𝑅
𝑆
𝑟
−
𝑅
𝑆
+
𝑅
𝑆
𝑟
−
𝑅
𝑆
)
=
2
(
1
+
𝑅
𝑆
𝑟
−
𝑅
𝑆
)
r−R
S
	​

2r
	​

=2
r−R
S
	​

(r−R
S
	​

)+R
S
	​

	​

=2(
r−R
S
	​

r−R
S
	​

	​

+
r−R
S
	​

R
S
	​

	​

)=2(1+
r−R
S
	​

R
S
	​

	​

)

Step 3: Integrate term by term!

Now the second term is straight up a 
ln
⁡
ln
:

𝑣
=
∫
2
(
1
+
𝑅
𝑆
𝑟
−
𝑅
𝑆
)
d
𝑟
=
2
𝑟
+
2
𝑅
𝑆
ln
⁡
∣
𝑟
−
𝑅
𝑆
∣
+
𝐶
v=∫2(1+
r−R
S
	​

R
S
	​

	​

)dr=2r+2R
S
	​

ln∣r−R
S
	​

∣+C

Finally, to match the dimensionless logarithm 
ln
⁡
∣
𝑟
𝑅
𝑆
−
1
∣
ln
	​

R
S
	​

r
	​

−1
	​

 in Eq. (4.224), factor out 
𝑅
𝑆
R
S
	​

:

ln
⁡
∣
𝑟
−
𝑅
𝑆
∣
=
ln
⁡
(
𝑅
𝑆
∣
𝑟
𝑅
𝑆
−
1
∣
)
=
ln
⁡
𝑅
𝑆
+
ln
⁡
∣
𝑟
𝑅
𝑆
−
1
∣
ln∣r−R
S
	​

∣=ln(R
S
	​

	​

R
S
	​

r
	​

−1
	​

)=lnR
S
	​

+ln
	​

R
S
	​

r
	​

−1
	​


Absorbing the constant 
2
𝑅
𝑆
ln
⁡
𝑅
𝑆
2R
S
	​

lnR
S
	​

 into 
cst
cst
 gives Eq. (4.224):

𝑣
=
2
𝑟
+
2
𝑅
𝑆
ln
⁡
∣
𝑟
𝑅
𝑆
−
1
∣
+
cst
v=2r+2R
S
	​

ln
	​

R
S
	​

r
	​

−1
	​

+cst

(Shortcut check: remember from Eq. 4.216 that 
𝑣
=
𝑡
+
𝑟
+
𝑅
𝑆
ln
⁡
∣
𝑟
/
𝑅
𝑆
−
1
∣
v=t+r+R
S
	​

ln∣r/R
S
	​

−1∣
, and an outgoing ray from Eq. 4.150 has 
𝑡
=
𝑟
+
𝑅
𝑆
ln
⁡
∣
𝑟
/
𝑅
𝑆
−
1
∣
+
cst
t=r+R
S
	​

ln∣r/R
S
	​

−1∣+cst
. Substituting 
𝑡
t
 straight into 
𝑣
v
 immediately gives 
𝑣
=
2
𝑟
+
2
𝑅
𝑆
ln
⁡
∣
𝑟
/
𝑅
𝑆
−
1
∣
+
cst
v=2r+2R
S
	​

ln∣r/R
S
	​

−1∣+cst
!)

---

### User

ê(1) is lightlike bcs when computing g(ê(1), ê(1)) we notice that there is no corresponding g_rr in the metric, so it naturally is zero ?

---

### Model

Yes, 100% right!

In the Eddington-Finkelstein coordinate basis 
(
𝑣
,
𝑟
,
𝜃
,
𝜙
)
(v,r,θ,ϕ)
, the vector 
𝑒
^
(
1
)
=
∂
∂
𝑟
∣
(
𝑣
,
𝜃
,
𝜙
)
e
^
(1)
	​

=
∂r
∂
	​

	​

(v,θ,ϕ)
	​

 has components 
(
0
,
1
,
0
,
0
)
=
𝛿
1
𝜇
(0,1,0,0)=δ
1
μ
	​

.

So by definition:

𝑔
(
𝑒
^
(
1
)
,
𝑒
^
(
1
)
)
=
𝑔
𝜇
𝜈
𝛿
1
𝜇
𝛿
1
𝜈
=
𝑔
𝑟
𝑟
g(
e
^
(1)
	​

,
e
^
(1)
	​

)=g
μν
	​

δ
1
μ
	​

δ
1
ν
	​

=g
rr
	​


Looking at the line element Eq. (4.220):

d
𝑠
2
=
−
(
1
−
𝑅
𝑆
𝑟
)
d
𝑣
2
+
2
d
𝑣
d
𝑟
+
𝑟
2
(
d
𝜃
2
+
sin
⁡
2
𝜃
d
𝜙
2
)
ds
2
=−(1−
r
R
S
	​

	​

)dv
2
+2dvdr+r
2
(dθ
2
+sin
2
θdϕ
2
)

there is no 
d
𝑟
2
dr
2
 term, which means 
𝑔
𝑟
𝑟
=
0
g
rr
	​

=0
 everywhere! Therefore:

𝑔
(
𝑒
^
(
1
)
,
𝑒
^
(
1
)
)
=
0
g(
e
^
(1)
	​

,
e
^
(1)
	​

)=0

so 
𝑒
^
(
1
)
e
^
(1)
	​

 is globally lightlike (null) everywhere (for all 
𝑟
>
0
r>0
).

Physical Sanity Check (Why this makes complete sense)

What does moving in the direction of 
𝑒
^
(
1
)
=
∂
∂
𝑟
∣
(
𝑣
,
𝜃
,
𝜙
)
e
^
(1)
	​

=
∂r
∂
	​

	​

(v,θ,ϕ)
	​

 actually mean?
It means changing 
𝑟
r
 while holding 
𝑣
,
𝜃
,
𝜙
v,θ,ϕ
 constant—and by construction, the 
𝑣
=
const
v=const
 curves (Type Iv) are radial light rays! So of course the vector tangent to those curves has to be lightlike everywhere!

(Note: this is also why 
𝑒
^
(
1
)
≠
𝑒
(
1
)
e
^
(1)
	​


=e
(1)
	​

: in Schwarzschild coordinates 
(
𝑡
,
𝑟
,
𝜃
,
𝜙
)
(t,r,θ,ϕ)
, moving in 
𝑒
(
1
)
=
∂
∂
𝑟
∣
(
𝑡
,
𝜃
,
𝜙
)
e
(1)
	​

=
∂r
∂
	​

	​

(t,θ,ϕ)
	​

 holds 
𝑡
t
 constant instead of 
𝑣
v
, which is spacelike outside and timelike inside—whereas holding 
𝑣
v
 constant keeps you on a light ray everywhere!)

---

### User

I didnt get the sentence before, like the counter-intuitive fact, wdym traveled outwards but from r = Rs to 0

---

