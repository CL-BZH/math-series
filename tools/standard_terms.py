#!/usr/bin/env python3
"""Count how often standard results are named in reference texts.

Usage: python3 tools/standard_terms.py TEXT_DIR

TEXT_DIR holds the reference books as plain text (pdftotext -layout).
For each result in TERMS (French regular expressions; measure theory and
probability for now) and each source in SOURCES (a fragment of the text
file name), prints the number of matches and the number of sources that
name the result at all. A result named in many sources is standard; one
named in one or two is specialised. Used to calibrate the stars of an
Essentials volume (see template/README.md). The counts are rough: they
depend on the text extraction and on wording. Add a TERMS list per topic.
"""
import glob
import os
import re
import sys
import unicodedata


def N(s):
    return unicodedata.normalize("NFC", s)


# Measure Theory: Briane-Pages, Ramis L3, Dantzer, Gourdon (both),
# Colmez, Rohart, Tout-en-un MP, Escofier.
SOURCES = {'BP':'Analyse_-_Théorie','L3':'Buff','Dz':'Analyse_et_prob','GoA':'Les_maths_en_tête_-_Analyse','GoP':'Algèbre_et_probabilités_(Gourdon','Col':'Eléments_danalyse','Roh':'Toutes_les_maths_en_MPMPI','MP':'Maths_Tout-en-un_MPMP','Esc':'Toute_lanalyse'}
TERMS = {
'MCT/Beppo Levi':r'convergence monotone|beppo[- ]?levi',
'Fatou':r'fatou',
'DCT':r'convergence domin',
'Fubini/Tonelli':r'fubini|tonelli',
'Caratheodory':r'carath[ée]odory',
'Dynkin/monotone class':r'classe monotone|dynkin|lambda-syst|π-syst|pi-syst',
'uniqueness of measures':r'unicit[ée] (des|de la) mesure',
'Egorov':r'egoro',
'Lusin':r'lusin|louzine',
'Radon-Nikodym':r'radon[- ]nikod',
'Hahn/Jordan decomposition':r'd[ée]composition de (hahn|jordan)',
'Lebesgue-Stieltjes/cdf':r'stieltjes|fonction de r[ée]partition',
'Lebesgue differentiation':r'diff[ée]rentiation de lebesgue|points? de lebesgue|in[ée]galit[ée] maximale',
'abs. continuous function':r'absolument continue',
'Holder':r'h[öo]lder',
'Minkowski':r'minkowski',
'Riesz-Fischer':r'riesz[- ]fischer',
'Jensen':r'jensen',
'Markov ineq':r'in[ée]galit[ée] de markov',
'Bienayme-Chebyshev':r'bienaym|tch[ée]bychev|chebyshev',
'Borel-Cantelli':r'borel[- ]cantelli',
'0-1 law':r'z[ée]ro[- ]un|loi du 0[- ]1|0-1 de kolmogorov',
'weak LLN':r'loi faible des grands',
'strong LLN':r'loi forte des grands',
'CLT':r'central[- ]limite|limite centrale',
'Levy continuity':r'th[ée]or[èe]me de (continuit[ée] de )?l[ée]vy|paul l[ée]vy',
'characteristic function':r'fonction caract[ée]ristique',
'convolution':r'convol',
'Scheffe':r'scheff',
'uniform integrability':r'uniform[ée]ment int[ée]grable|[ée]qui-?int[ée]grab',
'continuity of parameter integrals':r'continuit[ée] (d.une int[ée]grale|sous le signe)|int[ée]grales? [àa] param[èe]tre',
'differentiation under integral':r'd[ée]rivation sous le signe|d[ée]rivabilit[ée] (d.une int[ée]grale|sous)',
'change of variables (Jacobian)':r'jacobien',
'Riemann-Lebesgue lemma':r'riemann[- ]lebesgue',
'Vitali set/non-measurable':r'non mesurable',
'conditional expectation':r'esp[ée]rance conditionnelle',
'martingale':r'martingale',
'regularity':r'r[ée]gularit[ée] (ext[ée]rieure|int[ée]rieure)|mesure r[ée]guli[èe]re',
'density of continuous/step fns':r'densit[ée] des fonctions (continues|[ée]tag)',
'generating function':r'fonctions? g[ée]n[ée]ratrices?',
'Gamma function':r'fonction gamma|fonction γ|γ\(x\)',
'Gaussian integral':r'int[ée]grale de gauss',
'Stirling':r'stirling',
'convergence in probability':r'convergence en probabilit',
'convergence in law':r'convergence en loi',
'Slutsky':r'slutsky',
}


def main():
    os.chdir(sys.argv[1])
    files = {k: [f for f in glob.glob("*.txt") if N(v) in N(f)]
             for k, v in SOURCES.items()}
    text = {k: open(f[0], errors="ignore").read().lower()
            for k, f in files.items() if f}
    print("%-36s" % "result" + "".join("%6s" % k for k in text)
          + "  sources")
    for name, pat in TERMS.items():
        c = [len(re.findall(pat, text[k])) for k in text]
        print("%-36s" % name + "".join("%6d" % x for x in c)
              + "  %d" % sum(1 for x in c if x))


if __name__ == "__main__":
    main()
