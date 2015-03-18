#!/opt/local/bin/python
# -*- coding: utf-8 -*-

import codecs
import re
import sys
import csv
import json
import HTMLParser
import argparse
import os
from collections import Counter


def read_full_results(crowdflower_csv):

    """ function to read and aggregate annotation results from CrowdFlower csv file

        arguments:
        crowdflower_csv: csv file containing CrowdFlower annotation results
    """

    h = HTMLParser.HTMLParser()
    processed = {}

    # TODO csv lib doesn't handle unicode
    results = csv.DictReader(crowdflower_csv)
    fields = results.fieldnames
    fe_amount = len([f for f in fields if re.match('fe_name[0-9]$', f)])

    # skip gold
    regular = [row for row in results if row['_golden'] != 'true']
    for row in regular:
        sentence_id = row['id']
        sentence = h.unescape(row['sentence'].decode('utf-8'))

        # initialize data structure with sentence, frame, lu and entity list
        if not sentence_id in processed:
            processed[sentence_id] = dict()
            processed[sentence_id]['sentence'] = sentence
            processed[sentence_id]['frame'] = row['frame']
            processed[sentence_id]['lu'] = row['lu']
            for n in xrange(0, fe_amount):
                entity = row['orig_fe_name' + str(n)]
                processed[sentence_id][entity] = {
                    'judgments': 0,
                    'answers': list()
                }

        # update judgments for each entity
        for n in xrange(0, fe_amount):
            entity = row['orig_fe_name' + str(n)]
            answer = row.get('fe_name' + str(n))
            if answer:
                processed[sentence_id][entity]['judgments'] += 1
                processed[sentence_id][entity]['answers'].append(answer)

    return processed


def set_majority_vote_answer(results, majority_parameter):

    """ function to determine the correct entity which corresponds to a given FE

        arguments:
        results: aggregated CrowdFlower annotation results
        majority_parameter: fraction of results to match to be considered a majority
    """

    for k, v in results.iteritems():
        for fe in v.keys():
            if fe in {'frame', 'lu', 'sentence'}:
                continue

            answers_count = Counter(v[fe]['answers'])
            majority = v[fe]['judgments'] * majority_parameter
            for answer, freq in answers_count.iteritems():
                # check for majority agreement
                if freq > majority:
                    v[fe]['majority'] = answer

            if not v[fe].get('majority'):
                print "HEADS UP! No majority answer for sentence [%s], FE [%s]" % (k, fe)


def tag_entities(results):

    """ function to create IOB tag for each entity found

        arguments:
        results: aggregated CrowdFlower annotation results
    """

    for annotations in results.values():
        frame = annotations['frame']

        annotations['entities'] = dict()
        for fe in annotations.keys():
            if fe in {'frame', 'lu', 'sentence'}:
                continue

            # skip uncertain answers
            annotation = annotations[fe].get('majority')
            if not annotation:
                continue

            # build token label using token position, FE and frame
            label = '%s_%s' % (fe, frame)
            iob_tagged = [ (token, '%s-%s' % ('B' if i == 0 else 'I', label))
                for i, token in enumerate(annotation.split())
            ]
            annotations['entities'][fe] = iob_tagged


def process_sentence(sentence_id, annotations, lines):

    """ function to process a sentence by merging tagged words, LU and FEs

        arguments:
        sentence_id: identifiers for sentences in POS tagged data directory
        annotations: majority CrowdFlower annotation results
        lines: lines of POS tagged data in sentence
    """

    processed = list()
    for i, (token, pos, lemma) in enumerate(lines):
        # TODO check if LUs can be more than one token
        tag = 'B-LU' if lemma == annotations['lu'] else 'O'
        processed.append([
            sentence_id, str(i), token, pos, lemma, annotations['frame'], tag
        ])

    # find the entities in the sentence and set IOB tags accordingly
    # checking for single tokens is not enough, entities have to be matched as a
    # whole (i.e. all its tokens must appear in sequence)
    for entity, tokens in annotations['entities'].iteritems():
        found = False
        i = j = 0
        while i < len(processed):
            if processed[i][2] == tokens[j][0]:
                j += 1
                if j == len(tokens):
                    found = True
                    break
            else:
                j = 0
            i += 1

        if found:
            for line, (token, tag) in zip(processed[i-len(tokens) + 1:i + 1], tokens):
                line[-1] = tag

    return processed


def produce_training_data(annotations, pos_data_dir, debug):

    """ function to add information about frames to TreeTagger output 

        arguments:
        annotations: annotated results
        pos_data_dir: directory containing POS tagged sentences
        debug: variable used for debugging
    """

    output = []
    for sentence_id, annotations in annotations.iteritems():

        # open treetagger output with tagged words
        with(codecs.open(pos_data_dir + sentence_id, 'rb', 'utf-8')) as i:
            lines = [l.strip().split('\t') for l in i.readlines()]
            processed = process_sentence(sentence_id, annotations, lines)
            output.extend(processed)

            if debug:
                print 'annotations'
                print json.dumps(annotations, indent=2)
                print 'result'
                print '\n'.join(repr(x) for x in processed)

    return output


def main(crowdflower_csv, pos_data_dir, output_file, majority_parameter, debug):

    """ function to read results, set majority vote answers, tag entities and produce training data

        arguments:
        crowdflower_csv: csv file containing CrowdFlower annotation results
        pos_data_dir: directory containing POS tagged sentences
        output_file: file to which training data is written
        majority_parameter: fraction of results to match to be considered a majority
        debug: variable used for debugging
    """

    # reading and aggregating annotation results from CrowdFlower csv file
    results = read_full_results(crowdflower_csv)
    if debug:
        print 'aggregated results from CrowdFlower'
        print json.dumps(results, indent=2)

    # determining the correct entity which corresponds to a given FE
    set_majority_vote_answer(results, majority_parameter)
    if debug:
        print 'computed majority vote'
        print json.dumps(results, indent=2)

    # creating IOB tag for each entity found
    tag_entities(results)
    if debug:
        print 'tagged entities'
        print json.dumps(results, indent=2)

    # adding information about frames to TreeTagger output 
    output = produce_training_data(results, pos_data_dir, debug)
    if debug:
        print 'produced training data'

    # generating output
    output_file.writelines('\t'.join(l).encode('utf-8') + '\n'
                           for l in output
                           if '<strong>' not in l and '</strong>' not in l)

    return 0


def create_cli_parser():

    """ function to parse command line interface parameters
    """

    # parsing command line arguments
    parser = argparse.ArgumentParser()
    parser.add_argument('crowdflower_csv', type = argparse.FileType('r'), help = 'CSV file containing CrowdFlower annotation results')
    parser.add_argument('pos_data_dir', help = 'directory containing the output of treetagger')
    parser.add_argument('output_file', type = argparse.FileType('w'), help = 'file in which to store the produced training data')
    parser.add_argument('majority_parameter', type = float, help = 'fraction of results to match to be considered a majority')
    parser.add_argument('--debug', dest = 'debug', action = 'store_true', default = False)
    parser.add_argument('-d', dest = 'debug', action = 'store_true', default = False)
    parser.add_argument('--no-debug', dest = 'debug', action = 'store_false', default = False)

    return parser


if __name__ == "__main__":

    """ main function
    """

    parser = create_cli_parser()
    args = parser.parse_args()
    assert os.path.exists(args.pos_data_dir)

    sys.exit(main(args.crowdflower_csv, args.pos_data_dir, args.output_file, args.majority_parameter, args.debug))
