"""Standard results of measure theory and probability, as regular
expressions matched against lower-case text, in English and French.

DOMAINS decides which texts treat each part of the topic: a text counts
for a domain if it matches the domain's marker at least the given number
of times. A text that treats measure and integration (with sigma-algebras)
is not therefore a text on probability, and conversely; each result is
compared only with the texts of its domain. Each entry of TERMS is
(domain, name, label of the result in the Measure Theory book or '' if
the book does not state it, regular expression).
"""

DOMAINS = {
    "measure": (r"measurable|mesurable", 100),
    "probability": (r"random variables?|variables? al[ée]atoires?", 30),
    # graduate probability: limit theorems, conditioning, martingales
    "graduate": (r"martingales?|conditional expectation|"
                 r"esp[ée]rances? conditionnelles?|strong law|loi forte", 15),
}

TERMS = [
    ("measure", "Monotone convergence (Beppo Levi)", "integral:thm:mct",
     r"monotone convergence|convergence monotone|beppo[- ]?levi"),
    ("measure", "Fatou's lemma", "integral:thm:fatou", r"fatou"),
    ("measure", "Dominated convergence", "integral:thm:dct",
     r"dominated convergence|convergence domin"),
    ("measure", "Fubini-Tonelli", "products:thm:fubini", r"fubini|tonelli"),
    ("measure", "Caratheodory (outer measure, extension)", "measure-spaces:thm:extension",
     r"carath[ée]odory"),
    ("measure", "Dynkin / monotone class", "measure-spaces:thm:pi-lambda",
     r"dynkin|monotone class|classe monotone|\bπ-system|\bpi-system|"
     r"λ-system|lambda-system|pi-syst|lambda-syst"),
    ("measure", "Vitali non-measurable set", "measurable-sets:thm:vitali",
     r"non-?measurable set|vitali set|ensemble non mesurable"),
    ("measure", "Egorov", "measurable-functions:thm:egorov", r"egoro"),
    ("measure", "Lusin", "measurable-functions:thm:luzin", r"lusin|luzin|louzine"),
    ("measure", "Radon-Nikodym", "signed-rn:cor:rn", r"radon[- ]nikod"),
    ("measure", "Hahn / Jordan decomposition", "signed-rn:thm:hahn",
     r"hahn decomposition|jordan decomposition|d[ée]composition de (hahn|jordan)"),
    ("measure", "Lebesgue-Stieltjes / distribution function", "measure-spaces:thm:stieltjes",
     r"stieltjes|distribution function|fonction de r[ée]partition"),
    ("measure", "Lebesgue differentiation / maximal function", "differentiation:thm:ldt",
     r"lebesgue differentiation|lebesgue point|maximal function|"
     r"maximal inequality|points? de lebesgue|fonction maximale"),
    ("measure", "Absolutely continuous functions", "differentiation:def:ac",
     r"absolutely continuous function|fonctions? absolument continue"),
    ("measure", "Bounded variation", "differentiation:def:bv",
     r"bounded variation|variation born[ée]e"),
    ("measure", "Holder inequality", "lp:thm:holder", r"h[öo]lder"),
    ("measure", "Minkowski inequality", "lp:thm:minkowski", r"minkowski"),
    ("measure", "Riesz-Fischer / completeness of L^p", "lp:thm:riesz-fischer",
     r"riesz[- ]fischer"),
    ("probability", "Jensen inequality", "expectation:thm:jensen", r"jensen"),
    ("probability", "Markov inequality", "integral:prop:first",
     r"markov.s inequality|in[ée]galit[ée] de markov"),
    ("probability", "Chebyshev inequality", "expectation:prop:chebyshev",
     r"chebyshev|tchebychev|bienaym"),
    ("graduate", "Borel-Cantelli", "probability-spaces:thm:borel-cantelli",
     r"borel[- ]cantelli"),
    ("graduate", "Kolmogorov 0-1 law", "probability-spaces:thm:zero-one",
     r"zero[-–]one law|0[-–]1 law|loi du (z[ée]ro[-–]un|0[-–]1)|loi 0[-–]1"),
    ("probability", "Weak law of large numbers", "limit-theorems:thm:weak",
     r"weak law of large|loi faible des grands"),
    ("graduate", "Strong law of large numbers", "limit-theorems:thm:strong",
     r"strong law of large|loi forte des grands"),
    ("graduate", "Central limit theorem", "limit-theorems:thm:clt",
     r"central limit|central[- ]limite|limite centrale"),
    ("graduate", "Levy continuity theorem", "limit-theorems:thm:levy",
     r"l[ée]vy.s continuity|continuity theorem|"
     r"th[ée]or[èe]me de (continuit[ée] de )?l[ée]vy"),
    ("probability", "Characteristic function (probability)", "expectation:def:cf",
     r"characteristic function of (a|the|x)|fonction caract[ée]ristique d"),
    ("measure", "Convolution", "expectation:thm:independent", r"convol"),
    ("graduate", "Scheffe lemma", "convergence:prop:scheffe", r"scheff"),
    ("graduate", "Uniform integrability", "convergence:def:ui",
     r"uniformly integrable|uniform integrability|"
     r"uniform[ée]ment int[ée]grable|[ée]qui-?int[ée]grab"),
    ("measure", "Convergence in measure / probability", "convergence:def:modes",
     r"convergence in measure|convergence in probability|"
     r"convergence en mesure|convergence en probabilit"),
    ("graduate", "Convergence in law / distribution", "limit-theorems:def:distribution",
     r"convergence in (law|distribution)|convergence en loi"),
    ("measure", "Continuity of parameter integrals", "integral:thm:continuity",
     r"depending on a parameter|int[ée]grales? [àa] param[èe]tre|"
     r"continuit[ée] sous le signe"),
    ("measure", "Differentiation under the integral sign", "integral:thm:differentiation",
     r"differentiat\w* under the integral|d[ée]rivation sous le signe"),
    ("measure", "Change of variables / Jacobian", "products:thm:change",
     r"jacobian|jacobien"),
    ("measure", "Polar coordinates", "products:cor:polar",
     r"polar coordinates|coordonn[ée]es polaires"),
    ("measure", "Riemann-Lebesgue lemma", "riemann-lebesgue:exr:riemann-lebesgue",
     r"riemann[- ]lebesgue"),
    ("measure", "Lebesgue criterion for Riemann integrability", "riemann-lebesgue:thm:criterion",
     r"lebesgue.s criterion|crit[èe]re de lebesgue"),
    ("graduate", "Conditional expectation", "conditional-expectation:def:ce",
     r"conditional expectation|esp[ée]rance conditionnelle"),
    ("graduate", "Martingale", "martingales:def:martingale", r"martingale"),
    ("graduate", "Optional stopping", "martingales:thm:optional",
     r"optional (stopping|sampling)|th[ée]or[èe]me d.arr[êe]t"),
    ("measure", "Regularity of measures", "outer-measure:prop:outer-regular",
     r"outer regular|inner regular|regular measure|"
     r"r[ée]gularit[ée] (ext[ée]rieure|int[ée]rieure)|mesure r[ée]guli[èe]re"),
    ("measure", "Density of continuous / step functions", "lp:prop:dense",
     r"continuous functions (with compact support )?are dense|"
     r"dense in l\^?\s?[1p]|densit[ée] des fonctions"),
    ("measure", "Product measure", "products:thm:product",
     r"product measure|mesure produit"),
    ("measure", "Lebesgue measure under linear maps", "products:thm:linear",
     r"\|\s?det\s?[a-z]\s?\||linear (map|transformation)s? .{0,30}lebesgue measure"),
    ("probability", "Generating function", "expectation:def:gf",
     r"generating function|fonctions? g[ée]n[ée]ratrices?"),
    ("measure", "Gamma function", "integral:ex:gamma",
     r"gamma function|fonction gamma|fonction γ"),
    ("measure", "Gaussian integral", "products:ex:gaussian",
     r"gaussian integral|int[ée]grale de gauss"),
    ("measure", "Cantor set / function", "outer-measure:prop:cantor",
     r"cantor set|cantor function|ensemble de cantor|escalier de cantor"),
    ("measure", "Steinhaus theorem", "measurable-sets:exr:steinhaus", r"steinhaus"),
    ("measure", "Hilbert space projection", "lp:thm:projection",
     r"orthogonal projection|projection orthogonale"),
    ("measure", "Dual of L^p", "lp:thm:duality",
     r"dual of l\^?\s?p|dual de l\^?\s?p"),
    ("graduate", "Kolmogorov extension", "probability-spaces:thm:kolmogorov",
     r"kolmogorov.s extension|extension theorem of kolmogorov|"
     r"th[ée]or[èe]me (d.extension|de prolongement) de kolmogorov"),
    ("graduate", "Doob inequalities / martingale convergence", "martingales:thm:convergence",
     r"doob|upcrossing|martingale convergence"),
]
