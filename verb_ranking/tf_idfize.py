#!/usr/bin/env python
# coding: utf-8

import click
import os
import sys
import codecs
import numpy
import json
import regex
import tfidf
from collections import Counter, OrderedDict

# tf_idfize.py lives in verb_ranking/ while lib/ lives at the repo root, so
# make the repo root importable whether this script is run directly
# (python verb_ranking/tf_idfize.py, as the Makefile does) or imported.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from lib import stopwords


def compute_tfidf_matrix(corpus_dir, stop_words):
    t = tfidf.tfidf()
    stop_words = set(stop_words)
    for path, subdirs, files in os.walk(corpus_dir):
        for name in files:
            f = os.path.join(path, name)
            with codecs.open(f, 'rb', 'utf-8') as i:
                tokens = []
                for line in i:
                    # Skip <doc> tags
                    if not regex.match(ur'</?doc', line):
                        l_tokens = regex.split(ur'[^\p{L}]+', line.lower())
                        tokens += [token for token in l_tokens
                                         if token and token not in stop_words]
                t.addDocument(f, tokens)
    return t


def dump_tfidf(ranking, outfile='tfidf.json'):
    with open(outfile, 'wb') as f:
        json.dump(ranking, f, indent=2)
    return 0


def get_distributions(tokens, tfidf_matrix, threshold):
    variances = {}
    stdevs = {}
    threshold_rank = {}
    tfidf_ranking = {}
    for token in tokens:
        relevance = 0
        ranking = tfidf_matrix.similarities([token])
        non_null = {doc: score for (doc, score) in ranking if score}
        ordered = OrderedDict(sorted(non_null.items(), key=lambda x: x[1], reverse=True))
        tfidf_ranking[token] = ordered
        scores = [pair[1] for pair in ranking]
        variances[token] = numpy.var(scores)
        stdevs[token] = numpy.std(scores)
        for score in scores:
            if score > threshold:
                relevance += 1
        threshold_rank[token] = relevance

    return (OrderedDict(sorted(variances.items(), key=lambda x: x[1], reverse=True)),
           OrderedDict(sorted(stdevs.items(), key=lambda x: x[1], reverse=True)),
           OrderedDict(sorted(threshold_rank.items(), key=lambda x: x[1], reverse=True)),
           tfidf_ranking)


@click.command()
@click.argument('corpus', type=click.Path(exists=True, file_okay=False))
@click.argument('tokens', type=click.File('r'))
@click.option('--threshold', '-t', default=0.6)
@click.option('--language', '-l', default='italian',
              help='Language of the corpus. Stopwords are loaded from '
                   'resources/stop-words/ via lib/stopwords.py '
                   '(e.g. bulgarian, dutch, english, french, german, '
                   'italian, portugese, russian, spanish). Defaults to '
                   'italian, the language the pipeline was built for.')
@click.option('--dump-tfidf/--no-dump-tfidf', default=False)
@click.option('--variance-out', type=click.File('w'), default='variances.json')
@click.option('--stdevs-out', type=click.File('w'), default='stdevs.json')
@click.option('--threshold-rank-out', type=click.File('w'), default='threshold_rank.json')
@click.option('--tfidf-rank-out', type=click.File('w'), default='tfidf.json')
def main(corpus, tokens, threshold, dump_tfidf, variance_out, stdevs_out,
         threshold_rank_out, tfidf_rank_out, language):

    print "Loading tokens..."
    tokens = [token.strip() for token in tokens]

    language = language.strip().lower()
    stop_words = stopwords.StopWords.words(language)
    if not stop_words:
        # StopWords.words() returns [] for an unknown language; fail loudly
        # instead of silently ranking with no stopwords filtered out.
        raise click.BadParameter(
            "unsupported language %r (supported: %s)" % (
                language, ", ".join(stopwords.StopWords.languages())))
    print "Loaded %d stopwords for language '%s'." % (len(stop_words),
                                                      language)

    print "Building TF/IDF matrix against corpus %s ..." % corpus
    t = compute_tfidf_matrix(corpus, stop_words)

    print "Computing variance, standard deviation, and ranking"
    vars, stdevs, threshold_rank, tfidf_ranking = get_distributions(tokens, t, threshold)

    print "Dumping results to JSON ..."
    json.dump(vars, variance_out, indent=2)
    json.dump(stdevs, stdevs_out, indent=2)
    json.dump(threshold_rank, threshold_rank_out, indent=2)

    if dump_tfidf:
        json.dump(tfidf_ranking, tfidf_rank_out, indent=2)


if __name__ == "__main__":
    main()
