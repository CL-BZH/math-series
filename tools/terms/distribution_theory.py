"""Standard results of distribution theory, as regular expressions matched
against lower-case text, in English and French.

DOMAINS decides which texts treat each part of the topic: a text counts
for a domain if it matches the domain's marker at least the given number
of times. "distributions" is the theory of distributions proper (test
functions, tempered distributions); "fourier" the Fourier transform of
functions and its applications; "sobolev" Sobolev spaces; "kernels" the
reproducing kernel Hilbert spaces of machine learning. Each entry of TERMS
is (domain, name, label of the result in the Distribution Theory book or
'' if the book does not state it, regular expression).
"""

DOMAINS = {
    "distributions": (r"tempered distributions?|distributions? temp[ée]r[ée]es?|"
                      r"test(ing)? functions?|fonctions?[- ]tests?|"
                      r"schwartz space|espace de schwartz", 10),
    "fourier": (r"fourier transforms?|transform[ée]e?s? de fourier", 40),
    "sobolev": (r"sobolev", 20),
    "kernels": (r"reproducing kernel|noyaux? reproduisants?|\brkhs\b", 5),
}

TERMS = [
    # Test functions and distributions
    ("distributions", "Test functions / C_c^infinity", "test-functions:def:support",
     r"test functions?|fonctions?[- ]tests?|c_c\^?∞|c ∞ c|c∞c"),
    ("distributions", "Bump function e^{-1/t}", "test-functions:prop:bumps",
     r"bump functions?|e\s?[−-]\s?1\s?/\s?t|exp\s?\(\s?[−-]\s?1\s?/"),
    ("distributions", "Mollifier / regularisation", "test-functions:thm:mollify",
     r"mollifi|r[ée]gularis|approximate identit|approximation de l['’]unit"),
    ("distributions", "Partition of unity", "test-functions:thm:partition",
     r"partitions? of unity|partitions? de l['’]unit"),
    ("distributions", "Cut-off function", "test-functions:prop:cutoff",
     r"cut-?off|fonctions? plateau|troncature"),
    ("distributions", "Du Bois-Reymond / fundamental lemma", "test-functions:lem:dubois",
     r"bois[- ]reymond|fundamental lemma of (the )?calculus of variations|"
     r"lemme fondamental"),
    ("distributions", "Convergence in D (test functions)", "test-functions:def:convergence",
     r"converges? in \s?d\b|convergence dans d\b|inductive limit|limite inductive"),
    ("distributions", "Distribution (definition)", "distributions:def:distribution",
     r"\bdistributions?\b"),
    ("distributions", "Order of a distribution", "distributions:def:order",
     r"order of (a|the) distribution|finite order|ordre (fini|d['’]une distribution)"),
    ("distributions", "Dirac delta", "distributions:def:dirac",
     r"dirac"),
    ("distributions", "Principal value p.v. 1/x", "distributions:def:pv",
     r"principal value|valeur principale|\bp\.\s?v\."),
    ("distributions", "Finite part (Hadamard)", "distributions:def:fp",
     r"finite part|partie finie|\bpf\s?\(|\bf\.\s?p\."),
    ("distributions", "Positive distributions are measures", "distributions:thm:positive",
     r"positive distributions?|distributions? positives?"),
    ("distributions", "Derivative of a distribution", "derivatives:def:derivative",
     r"derivative of a distribution|distributional derivative|"
     r"d[ée]riv[ée]e au sens des distributions|weak derivative"),
    ("distributions", "Heaviside derivative is delta", "derivatives:prop:basic",
     r"heaviside"),
    ("distributions", "Jump formula", "derivatives:thm:jump",
     r"jump formula|formule des sauts|jump"),
    ("distributions", "Zero derivative implies constant", "derivatives:thm:constant",
     r"derivative (is )?zero.{0,40}constant|d[ée]riv[ée]e nulle.{0,40}constante"),
    ("distributions", "Weak / distributional convergence", "convergence:def:convergence",
     r"converges? in (the sense of )?distributions|converges? in d\s?[′']|"
     r"converges? in d\b|convergence (au sens )?des "
     r"distributions|weak\s?\*"),
    ("distributions", "Sokhotski-Plemelj", "convergence:thm:plemelj",
     r"plemelj|sokhotsk|sochozki"),
    ("distributions", "Banach-Steinhaus / uniform boundedness", "convergence:thm:banach-steinhaus",
     r"banach[- ]steinhaus|uniform boundedness"),
    ("distributions", "Multiplication by smooth functions", "operations:def:multiplication",
     r"multipl\w* (a distribution )?(by|with) (a )?(smooth|c\s?∞)|"
     r"multipl\w* distributions? (by|with) c\s?∞|produit par une fonction"),
    ("distributions", "x T = 0 implies T = c delta (division)", "operations:thm:division",
     r"division problem|probl[èe]me de (la )?division|xt\s?=\s?0"),
    ("distributions", "No product of distributions (Schwartz)", "operations:thm:no-product",
     r"product of (two )?distributions|produit de (deux )?distributions|"
     r"impossibility"),
    ("distributions", "Support of a distribution", "support:def:support",
     r"support of (a |the )?(distribution|t\b)|support d['’]une distribution"),
    ("distributions", "Singular support", "support:def:singsupp",
     r"singular support|support singulier|sing\s?supp"),
    ("distributions", "Compactly supported distributions E'", "support:def:compact",
     r"compact(ly)? support(ed)? (tempered )?distributions?|"
     r"compact support on r\S* distribution|distributions? [àa] support compact"),
    ("distributions", "Distributions supported at a point", "support:thm:point",
     r"supported at (a|one) point|supported at the origin|"
     r"support(ed)? (in|at) \{\s?0\s?\}|"
     r"support (r[ée]duit [àa]|ponctuel)"),
    ("distributions", "Tensor product of distributions", "convolution:thm:tensor",
     r"tensor products? of distributions|produit tensoriel"),
    ("distributions", "Convolution of distributions", "convolution:def:two",
     r"convolution of (two )?distributions|convol[ée]e? de (deux )?distributions|"
     r"convolution"),
    ("distributions", "Density of test functions in D'", "convolution:thm:regularisation",
     r"dense in \s?d\s?[′']|dense dans \s?d\s?[′']|densit[ée] de .{0,30}dans "
     r"d\s?[′']|dense in (the space of )?distributions"),
    ("distributions", "Structure theorem (locally a derivative)", "convolution:thm:structure",
     r"structure theorem|th[ée]or[èe]me de structure"),
    ("distributions", "Fundamental solution", "fundamental-solutions:def:fundamental",
     r"fundamental solutions?|solutions? [ée]l[ée]mentaires?|green['’]?s function"),
    ("distributions", "Fundamental solution of the Laplacian", "fundamental-solutions:thm:laplace",
     r"1\s?/\s?\(?4\s?π\s?\|?\s?x|newton(ian)? potential|potentiel newtonien|"
     r"fundamental solution (of|for) the laplac|solution [ée]l[ée]mentaire du "
     r"laplacien"),
    ("distributions", "Hypoellipticity / Weyl's lemma", "fundamental-solutions:thm:hypoelliptic",
     r"hypoellipti|weyl['’]?s lemma|lemme de weyl"),
    ("distributions", "Malgrange-Ehrenpreis", "",
     r"malgrange|ehrenpreis"),
    ("distributions", "Green's formula / layers", "jump-green:thm:green",
     r"green['’]?s (formula|identit|theorem)|formule de green|double layer|"
     r"simple couche|double couche"),
    ("distributions", "Rankine-Hugoniot", "jump-green:thm:rankine-hugoniot",
     r"rankine|hugoniot"),
    # Fourier
    ("fourier", "Fourier transform on L1", "fourier-schwartz:def:fourier",
     r"fourier transforms?|transform[ée]e?s? de fourier"),
    ("fourier", "Riemann-Lebesgue lemma", "fourier-schwartz:prop:l1",
     r"riemann[- ]lebesgue"),
    ("fourier", "Gaussian is its own transform", "fourier-schwartz:prop:gaussian",
     r"gaussian|gaussienne"),
    ("fourier", "Schwartz space", "fourier-schwartz:def:schwartz",
     r"schwartz (space|class|function)|espace de schwartz|rapidly decreasing|"
     r"d[ée]croissance rapide"),
    ("fourier", "Fourier inversion", "fourier-schwartz:thm:inversion",
     r"inversion (formula|theorem)|formule d['’]inversion|fourier inversion"),
    ("fourier", "Plancherel / Parseval", "fourier-schwartz:thm:plancherel",
     r"plancherel|parseval"),
    ("fourier", "Heisenberg uncertainty", "fourier-schwartz:thm:heisenberg",
     r"heisenberg|uncertainty principle|principe d['’]incertitude"),
    ("fourier", "Convolution theorem", "fourier-schwartz:cor:bijection",
     r"convolution"),
    ("fourier", "Tempered distributions", "tempered:def:tempered",
     r"tempered distributions?|distributions? temp[ée]r[ée]es?"),
    ("fourier", "Fourier transform of tempered distributions", "tempered:def:fourier",
     r"fourier transform of (a )?(tempered )?distribution|transform[ée]e de fourier "
     r"(d['’]une|des) distributions?"),
    ("fourier", "Paley-Wiener", "paley-wiener:thm:pws",
     r"paley[- ]wiener"),
    ("fourier", "Band-limited / Shannon sampling", "periodic:thm:sampling",
     r"band[- ]?limited|shannon|sampling theorem|[ée]chantillonnage|nyquist"),
    ("fourier", "Fourier series", "periodic:thm:series",
     r"fourier series|s[ée]ries? de fourier"),
    ("fourier", "Fejer kernel / Cesaro means", "periodic:thm:fejer",
     r"fej[ée]r|ces[àa]ro"),
    ("fourier", "Poisson summation formula", "periodic:thm:poisson",
     r"poisson summation|formule sommatoire de poisson|formule de poisson"),
    ("fourier", "Dirac comb", "periodic:ex:comb",
     r"dirac comb|peigne de dirac|\bcombs?\b|\bpeignes?\b|\bш\b"),
    ("fourier", "Heat equation by Fourier", "pde-fourier:thm:heat",
     r"heat (equation|kernel)|[ée]quation de la chaleur|noyau de la chaleur"),
    ("fourier", "Wave equation / Kirchhoff / d'Alembert", "pde-fourier:thm:wave",
     r"wave equation|[ée]quation des ondes|kirchhoff|d['’]alembert"),
    ("fourier", "Huygens' principle", "pde-fourier:prop:kirchhoff",
     r"huygens"),
    ("fourier", "Schrodinger equation", "pde-fourier:thm:schrodinger",
     r"schr[öo]dinger"),
    ("fourier", "Elliptic operator / regularity", "pde-fourier:def:elliptic",
     r"elliptic|elliptique"),
    ("fourier", "Laplace transform", "laplace:def:laplace",
     r"laplace transforms?|transform[ée]e?s? de laplace"),
    ("fourier", "Abel integral equation", "laplace:thm:abel",
     r"abel['’]?s integral equation|[ée]quation int[ée]grale d['’]abel|"
     r"abel integral"),
    ("fourier", "Volterra equation", "laplace:prop:volterra",
     r"volterra"),
    ("fourier", "Duhamel's principle", "laplace:thm:ivp",
     r"duhamel"),
    # Sobolev
    ("sobolev", "Sobolev spaces W^{k,p}", "sobolev:def:wkp",
     r"sobolev spaces?|espaces? de sobolev"),
    ("sobolev", "H^s via Fourier transform", "sobolev:def:hs",
     r"h\s?\^?\s?s\s?\(\s?r|fractional sobolev|bessel potential"),
    ("sobolev", "Sobolev embedding", "sobolev:thm:embedding",
     r"sobolev (embedding|imbedding|inequalit)|injection de sobolev|"
     r"morrey"),
    ("sobolev", "Poincare inequality", "sobolev:prop:poincare",
     r"poincar[ée]"),
    ("sobolev", "Weak solution / Dirichlet problem", "sobolev:thm:dirichlet",
     r"weak solutions?|solutions? faibles?"),
    ("sobolev", "Lax-Milgram", "",
     r"lax[- ]milgram"),
    ("sobolev", "Rellich compactness", "",
     r"rellich|kondrachov"),
    ("sobolev", "Trace theorem", "",
     r"trace (theorem|operator)|th[ée]or[èe]me de trace"),
    # Kernels
    ("kernels", "Positive definite kernel", "positive-definite:def:kernel",
     r"positive (semi-?)?definite kernel|noyau d[ée]fini positif"),
    ("kernels", "RKHS", "positive-definite:def:rkhs",
     r"reproducing kernel hilbert|\brkhs\b"),
    ("kernels", "Moore-Aronszajn", "positive-definite:thm:moore-aronszajn",
     r"aronszajn|moore"),
    ("kernels", "Representer theorem", "positive-definite:thm:representer",
     r"representer theorem"),
    ("kernels", "Kernel ridge regression", "positive-definite:thm:krr",
     r"kernel ridge|ridge regression"),
    ("kernels", "Bochner's theorem", "positive-definite:thm:bochner",
     r"bochner"),
    ("kernels", "Random Fourier features", "positive-definite:thm:random-features",
     r"random (fourier )?features"),
    ("kernels", "Gaussian / RBF kernel", "positive-definite:ex:kernels",
     r"gaussian kernel|rbf kernel|radial basis"),
]

# Text extraction breaks lines inside names: let a space match any run of
# white space.
TERMS = [(d, n, lab, p.replace(" ", r"\s+")) for d, n, lab, p in TERMS]
