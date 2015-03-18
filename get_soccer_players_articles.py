#!/usr/bin/env python
# -*- coding: utf-8 -*-

import os
import re
import shutil
import sys

# variable used for debugging
DEBUG = False

def load_wiki_ids(filein):

    """ function to load Wikipedia IDs from file to program

        arguments:
        filein: file containing Wikipedia IDs
    """

    with open(filein) as i:
        return [l.strip() for l in i.readlines()]

def extract_articles(article_ids, corpus_dir, output_dir):

    """ function to copy articles with matching IDs

        arguments:
        article_ids: list of article IDs to match against
        corpus_dir: directory containing extracted Wikipedia corpus
        output_dir: directory to which files with matching IDs are stored
    """

    # for each Wiki article ID
    for current_id in article_ids:
        f = os.path.join(corpus_dir, 'doc_' + current_id)
        # checking if file exists
        if os.path.isfile(f):
            # copying file
            shutil.copy(f, output_dir)
            if DEBUG:
                # debugging: files matched
                print "[CHECK] matched [%s]" % (current_id)
    return 0

if __name__ == "__main__":

    """ main function
    """

    # clarifying usage
    if len(sys.argv) != 4:
        print "usage: %s <ARTICLE_IDS> <CORPUS_DIR> <OUTPUT_DIR>" % __file__
        sys.exit(1)
    else:
        # loading IDs from file
        ids = load_wiki_ids(sys.argv[1])
        # extracting articles by ID
        extract_articles(ids, sys.argv[2], sys.argv[3])
