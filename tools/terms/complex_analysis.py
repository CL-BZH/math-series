"""Standard results of complex analysis, as regular expressions matched
against lower-case text, in English and French.

DOMAINS decides which texts treat each part of the topic: a text counts
for a domain if it matches the domain's marker at least the given number
of times. "complex" is the theory of holomorphic functions of one
variable; "transforms" the Fourier, Laplace and z-transforms seen through
complex analysis. Each entry of TERMS is (domain, name, label of the
result in the Complex Analysis book or '' if the book does not state it,
regular expression).
"""

DOMAINS = {
    "complex": (r"residue theorem|th[ée]or[èe]me des r[ée]sidus|"
                r"cauchy['’]?s? integral formula|formule (int[ée]grale )?de "
                r"cauchy|laurent series|s[ée]ries? de laurent", 15),
    "transforms": (r"laplace transforms?|transform[ée]e?s? de laplace|"
                   r"z-transforms?|transform[ée]e en z", 15),
}

TERMS = [
    # The plane, differentiability, power series
    ("complex", "De Moivre's formula", "complex-plane:prop:polar-product",
     r"de moivre|moivre"),
    ("complex", "n-th roots of unity", "complex-plane:thm:roots",
     r"roots? of unity|racines? (n-i[èe]mes? )?de l['’]unit[ée]"),
    ("complex", "Riemann sphere / stereographic projection",
     "complex-plane:prop:stereographic",
     r"riemann sphere|sph[èe]re de riemann|stereographic|st[ée]r[ée]ographique"),
    ("complex", "Extended complex plane / point at infinity",
     "complex-plane:def:extended",
     r"extended (complex )?plane|point at infinity|point [àa] l['’]infini"),
    ("complex", "Domain / region (open connected set)", "complex-plane:def:domain",
     r"\bdomains?\b|\bregions?\b|ouverts? connexes?"),
    ("complex", "Holomorphic function", "differentiability:def:holomorphic",
     r"holomorph|fonctions? holomorphes?"),
    ("complex", "Entire function", "differentiability:def:holomorphic",
     r"entire functions?|fonctions? enti[èe]res?"),
    ("complex", "Cauchy-Riemann equations", "differentiability:thm:cr-necessary",
     r"cauchy[- ]riemann"),
    ("complex", "Wirtinger derivatives / d/dz-bar", "differentiability:prop:wirtinger",
     r"wirtinger|∂/∂z̄|d/dz̄|\\bar\{?z\}?|∂ ?f ?/ ?∂ ?z̄"),
    ("complex", "Conformal map (angle preserving)", "differentiability:thm:conformal",
     r"conformal|conforme"),
    ("complex", "Radius of convergence", "power-series:thm:radius",
     r"radius of convergence|rayon de convergence"),
    ("complex", "Cauchy-Hadamard formula", "power-series:thm:radius",
     r"cauchy[- ]hadamard|formule d['’]hadamard|hadamard['’]?s formula"),
    ("complex", "Term-by-term differentiation of power series",
     "power-series:thm:holomorphic",
     r"term[- ]by[- ]term|terme [àa] terme"),
    ("complex", "Weierstrass M-test", "power-series:thm:m-test",
     r"m-test|weierstrass test|convergence normale|normalement convergente?"),
    ("complex", "Complex exponential", "power-series:def:exp",
     r"exponential function|exponentielle complexe|fonction exponentielle"),
    ("complex", "Branch of the logarithm", "power-series:def:branch",
     r"branch(es)? of the log|branche.{0,20}logarithme|d[ée]termination.{0,20}"
     r"logarithme"),
    ("complex", "Principal logarithm / principal value", "power-series:def:branch",
     r"principal (branch|logarithm|value)|d[ée]termination principale|"
     r"logarithme principal"),
    ("complex", "Complex powers z^a", "power-series:def:powers",
     r"complex powers?|principal power|puissances? complexes?"),
    # Integration and Cauchy's theorem
    ("complex", "Contour / line integral", "contour-integrals:def:integral",
     r"contour integral|line integral|int[ée]grale curviligne|"
     r"int[ée]grale le long"),
    ("complex", "ML-inequality / estimation lemma", "contour-integrals:prop:properties",
     r"ml[- ]inequality|estimation lemma|ml[- ]estimate|"
     r"in[ée]galit[ée] de la moyenne"),
    ("complex", "Primitive / antiderivative", "contour-integrals:thm:ftc",
     r"antiderivatives?|primitives?"),
    ("complex", "Winding number / index", "contour-integrals:def:winding",
     r"winding numbers?|indice d['’]un point|indice de .{0,20} par rapport"),
    ("complex", "Goursat's theorem", "cauchy-theorem:thm:goursat",
     r"goursat"),
    ("complex", "Cauchy's theorem (integral theorem)", "cauchy-theorem:thm:star",
     r"cauchy['’]?s? (integral )?theorem|th[ée]or[èe]me (int[ée]gral )?de "
     r"cauchy|cauchy[- ]goursat"),
    ("complex", "Star-shaped / convex domain", "cauchy-theorem:def:star",
     r"star[- ]shaped|[ée]toil[ée]"),
    ("complex", "Homotopy", "cauchy-theorem:def:homotopy",
     r"homotop"),
    ("complex", "Simply connected domain", "cauchy-theorem:def:simply-connected",
     r"simply[- ]connected|simplement connexe"),
    # Cauchy's formula and consequences
    ("complex", "Cauchy integral formula", "cauchy-formula:thm:formula-disc",
     r"cauchy['’]?s? integral formula|formule (int[ée]grale )?de cauchy"),
    ("complex", "Mean value property", "cauchy-formula:thm:formula-disc",
     r"mean[- ]value (property|theorem)|propri[ée]t[ée] de la moyenne|"
     r"formule de la moyenne"),
    ("complex", "Holomorphic implies analytic (Taylor series)",
     "cauchy-formula:thm:taylor",
     r"taylor series|taylor expansion|s[ée]rie de taylor|d[ée]veloppable en "
     r"s[ée]rie enti[èe]re|analytic functions?|fonctions? analytiques?"),
    ("complex", "Cauchy's estimates / inequalities", "cauchy-formula:thm:estimates",
     r"cauchy['’]?s? (estimates?|inequalit)|in[ée]galit[ée]s? de cauchy"),
    ("complex", "Liouville's theorem", "cauchy-formula:thm:liouville",
     r"liouville"),
    ("complex", "Fundamental theorem of algebra", "cauchy-formula:thm:fta",
     r"fundamental theorem of algebra|th[ée]or[èe]me fondamental de l['’]alg[èe]bre|"
     r"d['’]alembert[- ]gauss"),
    ("complex", "Morera's theorem", "cauchy-formula:thm:morera",
     r"morera"),
    ("complex", "Weierstrass convergence theorem", "cauchy-formula:thm:weierstrass",
     r"uniformly on (every )?compact|uniform[ée]ment sur (tout )?compact|"
     r"locally uniform"),
    ("complex", "Zeros are isolated / order of a zero", "cauchy-formula:prop:order",
     r"isolated zeros?|zeros? (are|is) isolated|z[ée]ros? isol[ée]s?|"
     r"order of (the|a) zero|ordre d['’]un z[ée]ro|multiplicit"),
    ("complex", "Identity theorem / analytic continuation principle",
     "cauchy-formula:thm:identity",
     r"identity theorem|uniqueness theorem|principe (des z[ée]ros isol[ée]s|"
     r"du prolongement analytique)|prolongement analytique"),
    ("complex", "Maximum modulus principle", "cauchy-formula:thm:maximum",
     r"maximum[- ]modulus|principe du maximum|maximum principle"),
    ("complex", "Homology version of Cauchy / cycles", "cauchy-formula:thm:homology",
     r"homolog|\bcycles?\b"),
    # Laurent series and residues
    ("complex", "Laurent series", "laurent:thm:laurent",
     r"laurent"),
    ("complex", "Isolated singularity", "laurent:def:singularity",
     r"isolated singular|singularit[ée]s? isol[ée]es?"),
    ("complex", "Removable singularity (Riemann)", "laurent:thm:riemann",
     r"removable singular|singularit[ée]s? (apparentes?|effa[cç]ables?)|"
     r"fausses? singularit"),
    ("complex", "Pole of order m", "laurent:thm:poles",
     r"\bpoles?\b|\bp[ôo]les?\b"),
    ("complex", "Essential singularity", "laurent:def:singularity",
     r"essential singular|singularit[ée]s? essentielles?"),
    ("complex", "Casorati-Weierstrass", "laurent:thm:casorati",
     r"casorati"),
    ("complex", "Picard's theorem", "",
     r"picard['’]?s (great |little )?theorem|th[ée]or[èe]me de picard|"
     r"great picard|little picard"),
    ("complex", "Meromorphic function", "laurent:def:meromorphic",
     r"meromorph|m[ée]romorphe"),
    ("complex", "Principal part", "laurent:def:singularity",
     r"principal part|partie principale|partie polaire"),
    ("complex", "Residue", "residues:def:residue",
     r"\bresidues?\b|\br[ée]sidus?\b"),
    ("complex", "Residue theorem", "residues:thm:residue",
     r"residue theorem|th[ée]or[èe]me des r[ée]sidus"),
    ("complex", "Jordan's lemma", "residues:lem:jordan",
     r"jordan['’]?s (lemma|inequality)|lemme de jordan|in[ée]galit[ée] de jordan"),
    ("complex", "Principal value (Cauchy)", "residues:lem:small-arc",
     r"principal value|valeur principale|\bp\.? ?v\.?\b"),
    ("complex", "Keyhole / branch-cut contour", "residues:ex:keyhole",
     r"keyhole|branch cut|trou de serrure|coupure"),
    ("complex", "Trigonometric integrals by residues", "residues:ex:trig",
     r"trigonometric integrals?|int[ée]grales? trigonom[ée]triques?"),
    ("complex", "Summing series with cot", "residues:ex:basel",
     r"\bcot ?\(?π ?z|π ?cot ?π|cotan(gente)?\(?π"),
    # Argument principle, local theory
    ("complex", "Logarithmic derivative", "argument-principle:lem:log-derivative",
     r"logarithmic derivative|d[ée]riv[ée]e logarithmique"),
    ("complex", "Argument principle", "argument-principle:thm:argument",
     r"argument principle|principe de l['’]argument"),
    ("complex", "Rouche's theorem", "argument-principle:thm:rouche",
     r"rouch[ée]"),
    ("complex", "Open mapping theorem", "argument-principle:thm:open",
     r"open mapping|application ouverte"),
    ("complex", "Holomorphic inverse function", "argument-principle:thm:inverse",
     r"inverse function theorem|th[ée]or[èe]me d['’]inversion locale|"
     r"local inverse"),
    ("complex", "Hurwitz's theorem", "argument-principle:thm:hurwitz",
     r"hurwitz"),
    # Harmonic functions
    ("complex", "Harmonic function", "harmonic:def:harmonic",
     r"harmonic functions?|fonctions? harmoniques?"),
    ("complex", "Harmonic conjugate", "harmonic:thm:conjugate",
     r"harmonic conjugate|conjugu[ée]e? harmonique"),
    ("complex", "Poisson integral / kernel", "harmonic:thm:poisson",
     r"poisson (integral|kernel|formula)|noyau de poisson|"
     r"int[ée]grale de poisson|formule de poisson"),
    ("complex", "Dirichlet problem", "harmonic:thm:dirichlet",
     r"dirichlet problem|probl[èe]me de dirichlet"),
    ("complex", "Harnack's inequality", "",
     r"harnack"),
    # Conformal maps
    ("complex", "Mobius / linear fractional transformation", "conformal:def:mobius",
     r"m[öo]bius|linear fractional|bilinear transformation|homographi"),
    ("complex", "Cross-ratio", "conformal:def:cross-ratio",
     r"cross[- ]ratio|birapport"),
    ("complex", "Schwarz lemma", "conformal:thm:schwarz",
     r"schwarz['’]?s? lemma|lemme de schwarz"),
    ("complex", "Automorphisms of the disc", "conformal:thm:aut-disc",
     r"automorphisms? of the (unit )?disc|automorphismes? du disque|blaschke"),
    ("complex", "Normal family / Montel", "conformal:thm:montel",
     r"montel|normal famil|famille normale"),
    ("complex", "Riemann mapping theorem", "conformal:thm:riemann",
     r"riemann mapping|th[ée]or[èe]me de (la repr[ée]sentation conforme|riemann)"),
    ("complex", "Joukowski map", "",
     r"joukowsk|zhukovsk"),
    # Continuation, products, special functions
    ("complex", "Analytic continuation along a path", "continuation:def:element",
     r"analytic continuation|continuation along|prolongement analytique"),
    ("complex", "Monodromy theorem", "continuation:thm:monodromy",
     r"monodrom"),
    ("complex", "Schwarz reflection principle", "continuation:thm:reflection",
     r"reflection principle|symmetry principle|principe de r[ée]flexion|"
     r"sym[ée]trie de schwarz"),
    ("complex", "Natural boundary", "continuation:ex:natural",
     r"natural boundary|fronti[èe]re naturelle|coupure naturelle"),
    ("complex", "Riemann surface", "continuation:ex:sqrt",
     r"riemann surfaces?|surfaces? de riemann"),
    ("complex", "Infinite products", "entire:def:product",
     r"infinite products?|produits? infinis?"),
    ("complex", "Weierstrass factorisation", "entire:thm:weierstrass",
     r"weierstrass (factori[sz]ation|product)|factorisation de weierstrass|"
     r"produit de weierstrass"),
    ("complex", "Mittag-Leffler theorem", "entire:thm:mittag-leffler",
     r"mittag[- ]leffler"),
    ("complex", "Product formula for sine", "entire:thm:cot-sin",
     r"product (formula )?for (the )?sin|sin ?π ?z ?= ?π ?z ?∏|"
     r"formule.{0,20}produit.{0,20}sinus"),
    ("complex", "Gamma function", "entire:def:gamma",
     r"gamma function|fonction gamma|\bγ ?\(z\)"),
    ("complex", "Reflection formula for Gamma", "entire:thm:gamma",
     r"γ ?\(z\) ?γ ?\(1 ?− ?z\)|gamma\(z\)gamma\(1-z\)|"
     r"formule des compl[ée]ments|reflection formula|complement formula"),
    ("complex", "Riemann zeta function", "entire:thm:zeta",
     r"zeta function|fonction z[êe]ta|\bζ ?\(s\)"),
    ("complex", "Hadamard factorisation / order of growth", "",
     r"hadamard factori|order of (growth|an entire)|ordre (de croissance|"
     r"d['’]une fonction enti[èe]re)"),
    ("complex", "Jensen's formula", "",
     r"jensen['’]?s formula|formule de jensen"),
    ("complex", "Phragmen-Lindelof", "",
     r"phragm[ée]n"),
    ("complex", "Runge's theorem", "",
     r"runge"),
    # Transforms
    ("transforms", "Laplace transform", "transforms:def:laplace",
     r"laplace transforms?|transform[ée]e?s? de laplace"),
    ("transforms", "Bromwich / inverse Laplace integral", "transforms:thm:bromwich",
     r"bromwich|inverse laplace|inversion (formula|de la transform)|"
     r"formule d['’]inversion|mellin"),
    ("transforms", "Convolution theorem", "transforms:thm:laplace",
     r"convolution"),
    ("transforms", "z-transform", "transforms:def:z",
     r"z-transforms?|transform[ée]e en z"),
    ("transforms", "Fourier transform", "transforms:thm:inversion",
     r"fourier transforms?|transform[ée]e?s? de fourier"),
    ("transforms", "Poisson summation formula", "transforms:thm:poisson",
     r"poisson summation|formule sommatoire de poisson"),
    ("transforms", "Paley-Wiener", "transforms:thm:paley-wiener",
     r"paley[- ]wiener"),
]

# Text extraction breaks lines inside names: let a space match any run of
# white space.
TERMS = [(d, n, lab, p.replace(" ", r"\s+")) for d, n, lab, p in TERMS]
