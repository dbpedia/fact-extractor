#!/usr/bin/env python
# -*- coding: utf-8 -*-

import os
import re
import shutil
import sys

# variable used for debugging
DEBUG = True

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

    # walk directory structure rooted at corpus
    for path, subdirs, files in os.walk(corpus_dir):
        # for each file in corpus
        for name in files:
            # generating path
            f = os.path.join(path, name)
            with open(f) as i:
                # extracting content
                content = ''.join(i.readlines())
            # matching regular expression with Wikipedia header
            match = re.search('id="([^"]+)"', content)
            # skipping non matches
            if not match:
                continue
            # extracting current article ID
            current_id = match.group(1)
            if DEBUG:
                # debugging: files read
                print "File = [%s] - Wiki ID = [%s]" % (f, current_id)
            if current_id in article_ids:
                # copying matched files to output directory
                shutil.copy(f, output_dir)
                if DEBUG:
                    # debugging: files matched
                    print "MATCHED! [%s]" % content
    return 0

if __name__ == "__main__":

    """ main function
    """

    # clarifying usage
    if len(sys.argv) != 4:
        print "Usage: %s <ARTICLE_IDS> <CORPUS_DIR> <OUTPUT_DIR>" % __file__
        sys.exit(1)
    else:
        # loading IDs from file
        ids = load_wiki_ids(sys.argv[1])
        # extracting articles by ID
        extract_articles(ids, sys.argv[2], sys.argv[3])
