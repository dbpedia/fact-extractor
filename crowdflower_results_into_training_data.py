#!/usr/bin/env python
# -*- coding: utf-8 -*-

import codecs
import re
import sys
import csv
import json
import HTMLParser
import argparse
import os
from collections import Counter, defaultdict


def read_full_results(results_file):
    """ Reads and aggregates the results from an open stream"""
    h = HTMLParser.HTMLParser()
    processed = {}

    # TODO csv lib doesn't handle unicode
    results = csv.DictReader(results_file)
    fields = results.fieldnames
    # fe_amount = len([f for f in fields if re.match(r'fe[0-9]{2}$', f)])
    token_amount = len([f for f in fields if re.match(r'token[0-9]{2}$', f)])

    # Skip gold
    regular = [row for row in results if row['_golden'] != 'true']
    for row in regular:
        for k, v in row.iteritems():
            row[k] = v.decode('utf8')

        sentence_id = row['id']
        sentence = h.unescape(row['sentence'])

        # initialize data structure with sentence, frame, lu and token list
        if not sentence_id in processed:
            processed[sentence_id] = dict()
            processed[sentence_id]['sentence'] = sentence
            processed[sentence_id]['frame'] = row['frame']
            processed[sentence_id]['lu'] = row['lu']

            processed[sentence_id]['tokens'] = dict()
            for n in xrange(0, token_amount):
                entity = row['orig_token%02d' % n]
                if entity:
                    processed[sentence_id]['tokens'][n] = {
                        'word': entity,
                        'judgments': 0,
                        'answers': list(),
                    }

        # update judgments for each token
        for n in xrange(0, token_amount):
            entity = row['orig_token%02d' % n]
            answer = row.get('token%02d' % n)
            if answer and entity:
                processed[sentence_id]['tokens'][n]['judgments'] += 1
                processed[sentence_id]['tokens'][n]['answers'].append(answer)

    return processed


def set_majority_vote_answer(results_json):
    """ Determine the correct entity which corresponds to a given FE """

    for sentence_id, annotations in results_json.iteritems():
        for token, info in annotations['tokens'].iteritems():
            answers_count = Counter(info['answers'])
            majority = info['judgments'] / 2.0
            for answer,freq in answers_count.iteritems():
                if freq > majority:
                    info['majority'] = answer

            if not info.get('majority'):
                print "HEADS UP! No majority answer for sentence [%s], FE [%s]" % (
                        sentence_id, info['word'])


def tag_entities(sentence_id, annotations, treetagger_output, progressive_tagging):
    """ Creates the IOB tag for each entity found. """
    frame = annotations['frame']

    # find tokens' position based on their index in order to avoid
    # ambiguity between identical tokens appearing in different FEs
    sorted_tokens = [token for (position, token) in sorted(annotations['tokens'].iteritems(),
                                                           key=lambda x: x[0])]
    j = 0
    tokens = list()
    for i, (word, _, _) in enumerate(treetagger_output):
        token_info = annotations['tokens'][j]
        if word == token_info['word']:
            token_info['position'] = i
            fe = token_info.get('majority', 'Nessuno')
            if fe != 'Nessuno':
                tokens.append((token_info['word'], i, fe))

            j += 1
            if j == len(sorted_tokens):
                break

    # tag tokens and LU
    annotations['entities'] = dict()
    annotations['entities']['lu'] = [ (token, '%s-LU' % ('B' if i == 0 else 'I'))
        for i, token in enumerate(annotations['lu'].split())
    ]

    if not tokens:
        return

    entities = list()  # entities cannot be distinguished by name
    occurrences = defaultdict(lambda: 0 if progressive_tagging else '')
    sorted_tokens = sorted(tokens, key=lambda x: x[1])  # sort by position

    for token, previous in zip(sorted_tokens + [None], [None] + sorted_tokens[:-1]):
        if not previous or previous[1] < token[1] - 1 or token[2] != previous[2]:
            # first token appearing in sentence or start of entity
            if progressive_tagging:
                occurrences[token[2]] += 1
            tag = 'B-%s%s_%s' % (token[2], str(occurrences[token[2]]), frame)
            entities.append([(token[0], tag)])
        else:  # if previous[1] == token[1] - 1 and token[2] == previous[2]:
            # same entity as previous token
            tag = 'I-%s%s_%s' % (token[2], str(occurrences[token[2]]), frame)
            entities[-1].append((token[0], tag))

    annotations['entities'].update((i, e) for i, e in enumerate(entities))


def process_sentence(sentence_id, annotations, lines):
    """ Processes a sentence by merging tagged words, LU and FEs """

    processed = list()
    for i, (token, pos, lemma) in enumerate(lines):
        processed.append([
            sentence_id, str(i), token, pos, lemma, annotations['frame'], 'O'
        ])

    # find the entities in the sentence and set iob tags accordingly
    # checking for single tokens is not enough, entities have to be matched as a
    # whole (i.e. all its tokens must appear in sequence)
    for entity_id, tokens in annotations['entities'].iteritems():
        found = False
        i = j = punctuation = 0
        while i < len(processed):
            # if we are tagging the LU then grab the infinitive of the verb instead
            # of the actual declined verb
            word = processed[i][2] if entity_id != 'lu' else processed[i][4]

            if word in {',', ';', ':'} and j > 0:
                punctuation += 1
            elif tokens[j][0] == word:
                j += 1
                if j == len(tokens):
                    found = True
                    break
            else:
                j = punctuation = 0
            i += 1

        if found:
            full_tokens = tokens + [tokens[-1]] * punctuation
            match_start = i - len(tokens) - punctuation + 1
            for line, (token, tag) in zip(processed[match_start:i + 1], full_tokens):
                line[-1] = tag

    return processed


def produce_training_data(annotations, pos_tagged_sentences_dir, progressive_tagging, debug):
    """ Adds to the treetagger output information about frames """
    output = []
    for sentence_id, annotations in annotations.iteritems():

        # open treetagger output with tagged words
        with(codecs.open(pos_tagged_sentences_dir + sentence_id, 'rb', 'utf-8')) as i:
            lines = [l.strip().split('\t') for l in i.readlines()]

            tag_entities(sentence_id, annotations, lines, progressive_tagging)
            if debug:
                print 'Entities tagged'
                print json.dumps(annotations, indent=2)

            processed = process_sentence(sentence_id, annotations, lines)
            output.extend(processed)

            if debug:
                print 'Annotations'
                print json.dumps(annotations, indent=2)
                print 'Result'
                print '\n'.join(repr(x) for x in processed)
 
    return output


def main(crowdflower_csv, pos_data_dir, output_file, progressive_tagging, debug):
    results = read_full_results(crowdflower_csv)
    if debug:
        print 'Results from crowdflower'
        print json.dumps(results, indent=2)

    set_majority_vote_answer(results)
    if debug:
        print 'Computed majority vote'
        print json.dumps(results, indent=2)

    output = produce_training_data(results, pos_data_dir, progressive_tagging, debug)

    output_file.writelines('\t'.join(l).encode('utf-8') + '\n'
                           for l in output
                           if '<strong>' not in l and '</strong>' not in l)

    return 0


def create_cli_parser():
    parser = argparse.ArgumentParser()
    parser.add_argument('crowdflower_csv', type=argparse.FileType('r'),
                        help='CSV file with the results coming from crowdflower')
    parser.add_argument('pos_data_dir',
                        help='Directory containing the output of treetagger')
    parser.add_argument('output_file', type=argparse.FileType('w'),
                        help='Where to store the produced training data')
    parser.add_argument('--debug', dest='debug', action='store_true')
    parser.add_argument('-d', dest='debug', action='store_true')
    parser.add_argument('--no-debug', dest='debug', action='store_false')
    parser.add_argument('--progressive-entities', dest='progressive', action='store_true')
    parser.add_argument('--no-progressive-entities', dest='progressive', action='store_false')
    parser.add_argument('-p', dest='progressive', action='store_true')

    return parser


if __name__ == "__main__":
    parser = create_cli_parser()
    args = parser.parse_args()
    assert os.path.exists(args.pos_data_dir)

    sys.exit(main(args.crowdflower_csv, args.pos_data_dir, args.output_file,
                  args.progressive, args.debug))
