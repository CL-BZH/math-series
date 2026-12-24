"""Standard results of convex optimization, as regular expressions matched
against lower-case text, in English and French.

DOMAINS decides which texts treat each part of the topic: a text counts
for a domain if it matches the domain's marker at least the given number
of times. Each entry of TERMS is (domain, name, label of the result in
the Convex Optimization book or '' if the book does not state it, regular
expression).
"""

DOMAINS = {
    "analysis": (r"convex (set|function|hull)s?|(ensemble|fonction|"
                 r"enveloppe)s? convexes?", 60),
    "duality": (r"dual (problem|function|feasible|program)|"
                r"probl[èe]me dual", 15),
    "algorithms": (r"(sub)?gradient (descent|methods?|algorithm)|"
                   r"descente de gradient|newton.?s method", 40),
    "learning": (r"support vector|empirical risk|training (data|set|"
                 r"sample)", 40),
    "transport": (r"optimal transport|transport optimal", 30),
}

TERMS = [
    ("analysis", "Convex hull", "sets:prop:hull-combinations", r"convex hull|enveloppe convexe"),
    ("analysis", "Caratheodory", "sets:thm:caratheodory", r"carath[eé´' ]*odory"),
    ("analysis", "Relative interior", "sets:thm:ri-nonempty", r"relative\s+interior|int[ée]rieur relatif"),
    ("analysis", "Separating hyperplane", "separation:thm:point", r"separat\w+\s+(hyperplane|theorem)|hyperplane\w*\s+separat|hyperplans? s[ée]par"),
    ("analysis", "Supporting hyperplane", "separation:thm:supporting", r"support(ing)?\s+hyperplane|hyperplan d.appui"),
    ("analysis", "Extreme points", "separation:thm:minkowski", r"extreme\s+point|extremal\s+point|points? extr[ée]ma"),
    ("analysis", "Epigraph", "functions:def:convex", r"epigraph|[ée]pigraphe"),
    ("analysis", "Jensen", "functions:def:convex", r"jensen"),
    ("analysis", "Strong convexity", "functions:def:strong", r"strong(ly)?\s+conve|fortement convexe"),
    ("analysis", "Lower semicontinuity", "functions:prop:closed", r"lower\s+semi-?\s*continu|semi-continu"),
    ("analysis", "Subgradient", "subgradients:def:subgradient", r"subgradient|sous-gradient|subdifferential|sous-diff[ée]rentiel"),
    ("analysis", "Conjugate function", "conjugates:def:conjugate", r"conjugate\s+function|fenchel\s+conjugate|convex\s+conjugate|legendre"),
    ("analysis", "Fenchel-Young", "conjugates:prop:fenchel-young", r"fenchel.{0,15}(young|inequality)|young.{0,12}fenchel"),
    ("analysis", "Support function", "conjugates:thm:support", r"support\s+function|fonction d.appui"),
    ("analysis", "Dual norm", "subgradients:prop:norm", r"dual\s+norm|norme duale"),
    ("duality", "Farkas", "separation:thm:farkas", r"farkas"),
    ("duality", "Linear program", "linear:def:program", r"linear\s+program|programmation lin[ée]aire"),
    ("duality", "Simplex method", "linear:thm:simplex", r"simplex\s+(method|algorithm)|m[ée]thode du simplexe"),
    ("duality", "Weak duality", "lagrangian:thm:weak", r"weak\s+duality|dualit[ée] faible"),
    ("duality", "Strong duality", "lagrangian:thm:slater", r"strong\s+duality|dualit[ée] forte"),
    ("duality", "Complementary slackness", "linear:thm:slackness", r"complementar\w+\s+slackness|[ée]carts compl[ée]mentaires"),
    ("duality", "Slater's condition", "lagrangian:thm:slater", r"slater"),
    ("duality", "KKT", "lagrangian:thm:kkt", r"karush|\bkkt\b|kuhn"),
    ("duality", "Saddle point", "lagrangian:thm:saddle", r"saddle.?point|point.?selle|point col"),
    ("duality", "Minimax theorem", "lagrangian:thm:minimax", r"minimax|min-max|von neumann"),
    ("duality", "Conic / semidefinite programs", "conic:def:dual", r"conic\s+(program|optimi|form)|cone\s+program|semidefinite\s+program"),
    ("algorithms", "Gradient descent", "descent:thm:convex", r"gradient\s+(descent|method)|descente de gradient"),
    ("algorithms", "Condition number", "descent:thm:strong", r"condition\s+number|conditionnement"),
    ("algorithms", "Backtracking / Armijo", "descent:prop:backtracking", r"backtracking|armijo|line\s+search"),
    ("algorithms", "Acceleration", "descent:thm:accelerated", r"accelerated\s+(gradient|proximal)|nesterov.{0,30}(acceler|momentum)|fast\s+gradient"),
    ("algorithms", "Lower complexity bounds", "descent:thm:lower-convex", r"lower\s+(complexity\s+)?bounds?"),
    ("algorithms", "Conjugate gradient", "descent:thm:cg-finite", r"conjugate\s+gradient|gradient conjugu[ée]"),
    ("algorithms", "Subgradient method", "mirror:thm:subgradient", r"subgradient\s+(method|descent)"),
    ("algorithms", "Mirror descent / Bregman", "mirror:def:bregman", r"mirror\s+descent|bregman"),
    ("algorithms", "Proximal operator", "proximal:thm:prox", r"proximal\s+(operator|mapping|map|gradient|point)|prox\b"),
    ("algorithms", "Newton's method", "interior:def:newton-step", r"newton.?s?\s+(method|algorithm|iteration)|m[ée]thode de newton"),
    ("algorithms", "Barrier / central path", "interior:prop:central-path", r"central\s+path|barrier\s+(method|function)|interior.point"),
    ("algorithms", "ADMM", "splitting:thm:admm", r"\badmm\b|alternating\s+direction"),
    ("algorithms", "Stochastic gradient", "stochastic:def:sgd", r"stochastic\s+(sub)?gradient|gradient stochastique"),
    ("learning", "Lasso", "models:thm:lasso-optimality", r"\blasso\b|ℓ1|l1.{0,12}(regulari|penal)"),
    ("learning", "Logistic regression", "models:thm:logistic", r"logistic\s+regression|logistic\s+loss"),
    ("learning", "Margin, SVM", "models:def:svm", r"support\s+vector|(hard|soft).margin"),
    ("learning", "Support vectors", "models:thm:support-vectors", r"support\s+vectors\b"),
    ("learning", "Representer theorem", "models:thm:representer", r"representer"),
    ("learning", "Kernels", "models:prop:kernel-svm", r"kernel\s+(function|trick|method|matrix)|reproducing kernel"),
    ("learning", "Mini-batches", "stochastic:prop:minibatch", r"mini-?\s?batch"),
    ("learning", "Variance reduction", "stochastic:thm:svrg", r"\bsvrg\b|variance.reduc"),
    ("transport", "Kantorovich problem", "transport:def:problem", r"kantorovich"),
    ("transport", "Wasserstein distance", "transport:def:wasserstein", r"wasserstein"),
    ("transport", "Sinkhorn", "transport:thm:sinkhorn", r"sinkhorn"),
]
