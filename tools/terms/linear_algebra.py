"""Standard results of linear and multilinear algebra, as regular
expressions matched against lower-case text, in English and French.

DOMAINS decides which texts treat each part of the topic: a text counts
for a domain if it matches the domain's marker at least the given number
of times. "linear" is the core course (vector spaces, linear maps,
determinants, eigenvalues, reduction, inner products and the spectral
theorems); "svd" the singular value decomposition and its uses; "forms"
bilinear and quadratic forms; "multilinear" tensor products, the tensor,
symmetric and exterior algebras. Each entry of TERMS is (domain, name,
label of the result in the Linear Algebra book or '' if the book does not
state it, regular expression).
"""

DOMAINS = {
    "linear": (r"eigenvalue|valeurs? propres?", 40),
    "svd": (r"singular values?|valeurs? singuli[èe]res?", 8),
    "forms": (r"quadratic forms?|formes? quadratiques?", 10),
    "multilinear": (r"tensor products?|produits? tensoriels?", 10),
}

TERMS = [
    # Vector spaces and dimension
    ("linear", "Subspace test", "vector-spaces:prop:subspace-test",
     r"subspace test|caract[ée]risation des sous-espaces"),
    ("linear", "Direct sum", "vector-spaces:prop:direct-criterion",
     r"direct sums?|sommes? directes?"),
    ("linear", "Linear independence", "dimension:def:independent",
     r"linearly independent|lin[ée]airement ind[ée]pendant|familles? libres?"),
    ("linear", "Exchange (Steinitz) lemma", "dimension:thm:replacement",
     r"exchange lemma|replacement (lemma|theorem)|steinitz|"
     r"lemme d.[ée]change|th[ée]or[èe]me de l.[ée]change"),
    ("linear", "Extending to a basis", "dimension:prop:shrink-extend",
     r"extend(ed|ing)? to a basis|base incompl[èe]te"),
    ("linear", "Invariance of dimension", "dimension:thm:invariance",
     r"same (length|number of (elements|vectors))|m[êe]me cardinal|"
     r"invariance of dimension"),
    ("linear", "Dimension of a sum (Grassmann)", "dimension:thm:sum",
     r"grassmann|dimension of (a|the) sum|"
     r"dim\s?\(\s?[uf]\s?\+\s?[wvg]\s?\)\s?="),
    ("linear", "Complements exist", "dimension:prop:subspace-dim",
     r"complementary subspaces?|suppl[ée]mentaires?"),
    ("linear", "Every vector space has a basis", "dimension:thm:hamel",
     r"every vector space has a basis|zorn"),
    # Linear maps and matrices
    ("linear", "Rank-nullity theorem", "linear-maps:thm:rank-nullity",
     r"rank.{0,3}nullity|th[ée]or[èe]me du rang|"
     r"fundamental theorem of linear maps"),
    ("linear", "Matrix of a linear map", "linear-maps:def:matrix",
     r"matrix of (a|the) linear (map|transformation)|"
     r"matrice d.une application lin[ée]aire"),
    ("linear", "Change of basis", "linear-maps:thm:change",
     r"change of basis|changements? de bases?|matrices? de passage"),
    ("linear", "Similar matrices", "linear-maps:def:similar",
     r"similar matri|matrices? semblables"),
    ("linear", "Row rank equals column rank", "linear-maps:thm:row-column",
     r"row rank|rang (des lignes|de la transpos[ée]e)|rg\s?\(\s?a\s?\^?t"),
    ("linear", "Gaussian elimination", "linear-maps:thm:gauss-jordan",
     r"gaussian elimination|gauss.jordan|pivot de gauss|row echelon|"
     r"[ée]chelonn[ée]e"),
    ("linear", "Elementary matrices", "linear-maps:def:rref",
     r"elementary matri|matrices? [ée]l[ée]mentaires|transvections?"),
    ("linear", "Rank-one matrices", "linear-maps:thm:row-column",
     r"rank.one matri|matrices? de rang (1|un)\b"),
    # Quotients and duality
    ("linear", "Quotient space", "duality:def:quotient",
     r"quotient (vector )?spaces?|espaces? (vectoriels? )?quotients?"),
    ("linear", "First isomorphism theorem", "duality:thm:first-iso",
     r"first isomorphism theorem|premier th[ée]or[èe]me d.isomorphisme|"
     r"factorisation canonique"),
    ("linear", "Dual space", "duality:def:dual",
     r"dual spaces?|espaces? duals?|espace dual"),
    ("linear", "Dual basis", "duality:thm:dual-basis",
     r"dual bas[ie]s|bases? duales?"),
    ("linear", "Annihilator", "duality:thm:annihilator-dim",
     r"annihilator|orthogonal au sens de la dualit"),
    ("linear", "Hyperplanes and linear forms", "duality:thm:annihilator-dim",
     r"hyperplanes?"),
    ("linear", "Transpose of a linear map", "duality:def:transpose",
     r"dual map|transpose of a linear map|"
     r"transpos[ée]e d.une application lin[ée]aire"),
    ("linear", "Double dual", "duality:thm:double-dual",
     r"double dual|bidual"),
    # Determinants
    ("linear", "Sign of a permutation", "determinants:def:permutation",
     r"sign of (a|the) permutation|signature (d.une|de la) permutation"),
    ("linear", "Alternating multilinear forms", "determinants:thm:line",
     r"alternating (multilinear|n-linear|forms?)|"
     r"formes? (n-)?lin[ée]aires? altern[ée]es?"),
    ("linear", "Determinant", "determinants:def:det",
     r"determinant|d[ée]terminant"),
    ("linear", "det(AB) = det A det B", "determinants:thm:properties",
     r"det\s?\(\s?ab\s?\)|det\s?\(\s?a\s?b\s?\)|"
     r"d[ée]terminant d.un produit|multiplicativit[ée] du d[ée]terminant"),
    ("linear", "Leibniz formula", "determinants:thm:leibniz",
     r"leibniz formula|formule de leibniz|sum over (all )?permutations"),
    ("linear", "Cofactor (Laplace) expansion", "determinants:thm:cofactor",
     r"cofactors?|cofacteurs?|laplace expansion|"
     r"d[ée]veloppement (selon|par rapport [àa]) une (ligne|colonne)"),
    ("linear", "Adjugate and inverse", "determinants:thm:adjugate",
     r"adjugate|classical adjoint|comatrice"),
    ("linear", "Cramer's rule", "determinants:thm:adjugate",
     r"cramer"),
    ("linear", "Vandermonde determinant", "determinants:exr:vandermonde",
     r"vandermonde"),
    ("linear", "Block triangular determinant", "determinants:cor:consequences",
     r"block (upper )?triangular|triangulaires? par blocs"),
    ("linear", "Determinant as volume", "determinants:thm:volume",
     r"volume of (a|the) parallelepiped|parall[ée]l[ée]pip[èe]de"),
    # Eigenvalues and reduction
    ("linear", "Division with remainder", "eigen:thm:division",
     r"division algorithm|division euclidienne|division with remainder"),
    ("linear", "Fundamental theorem of algebra", "eigen:thm:fta",
     r"fundamental theorem of algebra|d.alembert"),
    ("linear", "Invariant subspace", "eigen:def:invariant",
     r"invariant subspaces?|sous-espaces? stables?"),
    ("linear", "Eigenvalue", "eigen:def:eigenvalue",
     r"eigenvalues?|valeurs? propres?"),
    ("linear", "Eigenvectors of distinct eigenvalues independent",
     "eigen:thm:independent",
     r"distinct eigenvalues.{0,80}independent|"
     r"valeurs propres (deux [àa] deux )?distinctes.{0,80}(libre|"
     r"ind[ée]pendant)|somme directe.{0,40}sous-espaces propres"),
    ("linear", "Minimal polynomial", "eigen:def:minimal",
     r"minimal polynomial|polyn[ôo]me minimal"),
    ("linear", "Characteristic polynomial", "eigen:def:characteristic",
     r"characteristic polynomial|polyn[ôo]me caract[ée]ristique"),
    ("linear", "Complex operators have an eigenvalue", "eigen:cor:exists",
     r"(has|have) (at least one |an )eigenvalue|"
     r"admet (au moins )?une valeur propre"),
    ("linear", "Triangularisation", "triangular:thm:triangularisation",
     r"triangulari[sz]|trigonalis"),
    ("linear", "Cayley-Hamilton", "triangular:thm:cayley-hamilton",
     r"cayley.{0,3}hamilton"),
    ("linear", "Diagonalisability criteria", "triangular:thm:diagonalisable",
     r"diagonali[sz]able"),
    ("linear", "Distinct eigenvalues imply diagonalisable",
     "triangular:thm:diagonalisable",
     r"distinct eigenvalues.{0,60}diagonali|"
     r"valeurs propres (deux [àa] deux )?distinctes.{0,80}diagonalisable|"
     r"scind[ée] [àa] racines simples"),
    ("linear", "Algebraic and geometric multiplicity", "triangular:prop:geo-alg",
     r"geometric multiplicit|algebraic multiplicit|"
     r"multiplicit[ée] (g[ée]om[ée]trique|alg[ée]brique)"),
    ("linear", "Simultaneous diagonalisation", "triangular:thm:simultaneous",
     r"simultaneous(ly)? diagonali|codiagonalis|"
     r"diagonalisables? simultan[ée]ment|simultan[ée]ment diagonalisables?"),
    ("linear", "Companion matrix", "triangular:lem:companion",
     r"companion matri|matrices? compagnons?"),
    ("linear", "Gershgorin discs", "",
     r"ger[sš]gorin|hadamard.{0,20}diagonale strictement dominante|"
     r"diagonally dominant|diagonale strictement dominante"),
    ("linear", "Kernels of powers stabilise", "jordan:lem:powers",
     r"kernels of powers|noyaux it[ée]r[ée]s|suite des noyaux"),
    ("linear", "Kernel lemma (Bezout)", "jordan:thm:decomposition",
     r"lemme des noyaux|kernel lemma|primary decomposition|"
     r"d[ée]composition primaire"),
    ("linear", "Generalised eigenspaces", "jordan:thm:decomposition",
     r"generali[sz]ed eigen(space|vector)s?|"
     r"sous-espaces? caract[ée]ristiques?"),
    ("linear", "Nilpotent operators", "jordan:thm:nilpotent",
     r"nilpotent"),
    ("linear", "Jordan form", "jordan:thm:jordan",
     r"jordan (canonical |normal )?form|r[ée]duction de jordan|"
     r"forme (normale )?de jordan|jordan blocks?|blocs? de jordan"),
    ("linear", "Dunford (Jordan-Chevalley) decomposition", "jordan:cor:dunford",
     r"dunford|jordan.chevalley"),
    ("linear", "Trace", "jordan:prop:trace",
     r"\btraces?\b"),
    ("linear", "Trace and determinant from eigenvalues",
     "jordan:prop:trace-eigen",
     r"trace.{0,60}sum of (the |its )?eigenvalues|"
     r"trace.{0,60}somme des valeurs propres"),
    ("linear", "Matrix exponential", "jordan:prop:exp-jordan",
     r"matrix exponential|exponential of a matrix|exponentielle "
     r"(de matrices?|d.une matrice|d.un endomorphisme)"),
    # Inner products
    ("linear", "Inner product", "inner:def:inner",
     r"inner products?|produits? scalaires?"),
    ("linear", "Pythagoras", "inner:prop:pythagoras",
     r"pythagor"),
    ("linear", "Cauchy-Schwarz", "inner:thm:cauchy-schwarz",
     r"cauchy.{0,3}schwarz"),
    ("linear", "Polarisation identities", "inner:prop:polarisation",
     r"polari[sz]ation (identit|formula)|"
     r"(identit[ée]s?|formules?) de polarisation"),
    ("linear", "Parallelogram law", "inner:prop:polarisation",
     r"parallelogram (law|identity|rule)|"
     r"(identit[ée]|r[èe]gle) du parall[ée]logramme"),
    ("linear", "Orthonormal basis", "inner:thm:gram-schmidt",
     r"orthonormal bas[ie]s|bases? orthonorm[ée]es?"),
    ("linear", "Gram-Schmidt", "inner:thm:gram-schmidt",
     r"gram.{0,3}schmidt"),
    ("linear", "QR decomposition", "inner:thm:qr",
     r"\bqr\b"),
    ("linear", "Schur triangularisation", "inner:thm:schur",
     r"schur'?s? (theorem|triangular|decomposition|form|lemma)|"
     r"d[ée]composition de schur|th[ée]or[èe]me de schur"),
    ("linear", "Riesz representation", "inner:thm:riesz",
     r"riesz"),
    ("linear", "Orthogonal complement", "inner:thm:complement",
     r"orthogonal complements?|suppl[ée]mentaires? orthogona"),
    ("linear", "Orthogonal projection", "inner:prop:projection",
     r"orthogonal projections?|projections? orthogonales?|"
     r"projecteurs? orthogona"),
    ("linear", "Best approximation", "inner:thm:best",
     r"best approximation|meilleure approximation|"
     r"distance (d.un (vecteur|point) )?[àa] un sous-espace"),
    ("linear", "Least squares", "inner:thm:least-squares",
     r"least.squares|moindres carr[ée]s"),
    ("linear", "Bessel's inequality", "inner:cor:bessel",
     r"bessel"),
    # Adjoints and spectral theorems
    ("linear", "Adjoint", "normal:def:adjoint",
     r"\badjoints?\b"),
    ("linear", "Self-adjoint operators", "normal:prop:self-adjoint",
     r"self.adjoint|auto-?adjoints?|hermitian|hermitien|"
     r"endomorphismes? sym[ée]triques?"),
    ("linear", "Normal operators", "normal:prop:normal",
     r"normal (operators?|matri)|endomorphismes? normaux|"
     r"matrices? normales"),
    ("linear", "Spectral theorem", "normal:thm:real-spectral",
     r"spectral theorem|th[ée]or[èe]me spectral"),
    ("linear", "Positive (semi)definite operators", "normal:thm:positive",
     r"positive (semi-?)?definite|positive operators?|"
     r"(semi-)?d[ée]finies? positives?|endomorphismes? (sym[ée]triques? )?"
     r"positifs?"),
    ("linear", "Cholesky factorisation", "normal:thm:cholesky",
     r"cholesky"),
    ("linear", "Orthogonal and unitary matrices", "normal:prop:isometry",
     r"orthogonal matri|unitary|unitaires?|matrices? orthogonales|"
     r"isom[ée]tries? vectorielles?"),
    ("linear", "Polar decomposition", "normal:thm:polar",
     r"polar decomposition|d[ée]composition polaire"),
    ("linear", "Rayleigh quotient / min-max", "",
     r"rayleigh|courant.fischer|min.?max (principle|theorem)"),
    # Singular values
    ("svd", "Singular value decomposition", "svd:thm:svd",
     r"singular value decomposition|"
     r"d[ée]composition en valeurs singuli[èe]res|\bsvd\b"),
    ("svd", "Operator and Frobenius norms", "svd:thm:norms",
     r"operator norm|norme subordonn[ée]e|norme d.op[ée]rateur|"
     r"frobenius norm|norme de frobenius"),
    ("svd", "Moore-Penrose pseudo-inverse", "svd:thm:pinv",
     r"pseudo.?inverse|moore.penrose"),
    ("svd", "Eckart-Young (low-rank approximation)", "svd:thm:eckart-young",
     r"eckart|low.rank approximation|approximation de rang"),
    ("svd", "Principal components", "svd:thm:pca",
     r"principal components?|composantes principales"),
    # Bilinear and quadratic forms
    ("forms", "Bilinear forms and matrices", "forms:prop:matrix",
     r"bilinear forms?|formes? bilin[ée]aires?"),
    ("forms", "Congruent matrices", "forms:prop:matrix",
     r"congruent|congruence|matrices? congruentes"),
    ("forms", "Non-degenerate forms", "forms:def:nondegenerate",
     r"non.?degenerate|non d[ée]g[ée]n[ée]r[ée]es?"),
    ("forms", "Quadratic form and polar form", "forms:prop:polarisation",
     r"polar form|formes? polaires?"),
    ("forms", "Orthogonal basis for a symmetric form",
     "forms:thm:diagonalise",
     r"gauss'?s? (reduction|method)|r[ée]duction de gauss|"
     r"orthogonal bas[ie]s for (a|the) (symmetric )?bilinear|"
     r"bases? orthogonales? pour"),
    ("forms", "Sylvester's law of inertia", "forms:thm:sylvester",
     r"law of inertia|loi d.inertie|sylvester"),
    ("forms", "Signature from eigenvalues", "forms:cor:eigen-signature",
     r"signature of (a|the) (quadratic|symmetric)|"
     r"signature d.une forme quadratique"),
    ("forms", "Symplectic forms", "forms:thm:symplectic",
     r"symplecti"),
    # Multilinear algebra
    ("multilinear", "Tensor product (universal property)",
     "tensor:def:tensor-product",
     r"universal (mapping )?property|propri[ée]t[ée] universelle"),
    ("multilinear", "Basis of a tensor product", "tensor:thm:basis",
     r"tensor products?|produits? tensoriels?"),
    ("multilinear", "Hom(V,W) and V* tensor W", "tensor:thm:hom",
     r"hom\s?\(\s?v\s?,\s?w\s?\)\s?(≅|\\cong|is isomorphic)|"
     r"v\s?\*\s?⊗\s?w"),
    ("multilinear", "Kronecker product", "tensor:prop:kronecker",
     r"kronecker products?|produits? de kronecker"),
    ("multilinear", "Rank of a tensor", "tensor:cor:matrix-model",
     r"tensor rank|rank of (a|the) tensor|rang tensoriel"),
    ("multilinear", "Tensor algebra", "tensor-algebra:thm:universal",
     r"tensor algebra|alg[èe]bre tensorielle"),
    ("multilinear", "Contraction", "tensor-algebra:def:contraction",
     r"contraction"),
    ("multilinear", "Tensors of type (p,q)", "tensor-algebra:def:type",
     r"type \(\s?[pr]\s?,\s?[qs]\s?\)|tenseurs? de type"),
    ("multilinear", "Transformation law of tensors",
     "tensor-algebra:thm:transformation",
     r"transformation (law|rule)|covariant|contravariant|covariants?"),
    ("multilinear", "Symmetric tensors and powers",
     "tensor-algebra:thm:sym-basis",
     r"symmetric (powers?|tensors?|algebra)|puissances? sym[ée]triques?|"
     r"tenseurs? sym[ée]triques?|alg[èe]bre sym[ée]trique"),
    ("multilinear", "Exterior power and algebra", "exterior:thm:basis",
     r"exterior (powers?|algebra)|puissances? ext[ée]rieures?|"
     r"alg[èe]bre ext[ée]rieure"),
    ("multilinear", "Wedge product", "exterior:prop:wedge",
     r"wedge product|produit ext[ée]rieur"),
    ("multilinear", "Determinant via the top exterior power",
     "exterior:thm:det",
     r"top exterior power|\\lambda\^n|λ\s?\^?\s?n\s?v"),
    ("multilinear", "Cauchy-Binet formula", "exterior:thm:det",
     r"cauchy.{0,3}binet|binet.{0,3}cauchy"),
    ("multilinear", "Pluecker relations", "exterior:prop:subspaces",
     r"pl[üu]cker"),
    ("multilinear", "Hodge star", "exterior:thm:hodge",
     r"hodge"),
    ("multilinear", "Cross product", "exterior:def:cross",
     r"cross products?|produits? vectoriels?"),
    ("multilinear", "Einstein summation", "computation:prop:einsum",
     r"einsum|einstein (summation )?convention|convention d.einstein"),
    ("multilinear", "CP and Tucker decompositions", "computation:def:tucker",
     r"tucker|hosvd|higher.order svd|candecomp|parafac"),
]
