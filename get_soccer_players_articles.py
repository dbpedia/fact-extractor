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

    # compiling regular expression to match
    pattern = re.compile("doc_([0123456789]*)")
    # walk directory structure rooted at corpus
    for path, subdirs, files in os.walk(corpus_dir):
        # for each file in corpus
        for name in files:
            # matching regular expression with filename
            match = pattern.match(name)
            # skipping non matches
            if not match:
                continue
            # generating path
            f = os.path.join(path, name)
            # extracting current article ID
            current_id = match.group(1)
            if DEBUG:
                # debugging: files read
                print "file = [%s] - Wiki ID = [%s]" % (f, current_id)
            if current_id in article_ids:
                # copying matched files to output directory
                shutil.copy(f, output_dir)
                if DEBUG:
                    # debugging: files matched
                    print "matched [%s]" % (current_id)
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
