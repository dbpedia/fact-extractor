#!/usr/bin/env python
# -*- coding: utf-8 -*-

import os
import re
import shutil
import sys

# variable used for debugging
DEBUG = True

# function to load Wikipedia IDs from filein to program
def load_wiki_ids(filein):
    with open(filein) as i:
        return [l.strip() for l in i.readlines()]

# function to extract articles with IDs matching article_ids from corpus_dir to output_dir
def extract_articles(article_ids, corpus_dir, output_dir):
    for path, subdirs, files in os.walk(corpus_dir):
        for name in files:
            f = os.path.join(path, name)
            with open(f) as i:
                content = ''.join(i.readlines())
            match = re.search('id="([^"]+)"', content) # matching regular expression with Wikipedia header
            if not match:
                continue
            current_id = match.group(1) # extracting current article ID
            if DEBUG:
                print "File = [%s] - Wiki ID = [%s]" % (f, current_id) # debugging: files read
            if current_id in article_ids:
                shutil.copy(f, output_dir) # copying matched files to output directory
                if DEBUG:
                    print "MATCHED! [%s]" % content # debugging: files matched
    return 0

# main function
if __name__ == "__main__":
    if len(sys.argv) != 4: # clarifying usage
        print "Usage: %s <ARTICLE_IDS> <CORPUS_DIR> <OUTPUT_DIR>" % __file__
        sys.exit(1)
    else:
        ids = load_wiki_ids(sys.argv[1])
        extract_articles(ids, sys.argv[2], sys.argv[3])
