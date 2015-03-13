#!/usr/bin/env python
# -*- coding: utf-8 -*-

import os
import re
import shutil
import sys


DEBUG = True

''' Returns a list with wiki ids from the input file filein'''
def load_wiki_ids(filein):
    with open(filein) as i:
        return [l.strip() for l in i.readlines()]

'''Prints out article present in path corpus directory if its ID is present in "soccer_ids" list'''
def extract_soccer_articles(soccer_ids, corpus_dir, output_dir):
    # Iterating over the files and sub-directories from corpus directory using os.walk function
    for path, subdirs, files in os.walk(corpus_dir):
        # Iterating over all the files
        for name in files:
            f = os.path.join(path, name)
            # Opening a single file f
            with open(f,'r') as i:
                content = ''.join(i.readlines())
            # Finding ALL the doc ids in content using a simple regex.
            match = re.findall('id="([^"]+)"', content)
            # Iterating over all the obtained regex matches
            for m in match:
                current_id = m
                if DEBUG:
                    print "File = [%s] - Wiki ID = [%s]" % (f, current_id)
                # Checking whether current_id is within soccer_ids
                if current_id in soccer_ids:
                    # tagExpression is regex to capture all the documents within a file
                    tagExpression = '<doc id="%s"([^<]*)<\/doc>' %current_id
                    # Extracting a document whose id is in soccer_ids
                    expressionMatch = re.search(tagExpression,  content)
                    # If a match is found
                    if expressionMatch:
                        soccerDoc =expressionMatch.group()
                        # Writing a file in output directory
                        fileO = open("%s/%s" %(output_dir,current_id),"w")
                        fileO.write(soccerDoc)
                        fileO.close()
                    if DEBUG:
                        print "MATCHED! [%s]" % soccerDoc

    return 0


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print "Usage: %s <SOCCER_IDS> <CORPUS_DIR> <OUTPUT_DIR>" % __file__
        sys.exit(1)
    else:
        ids = load_wiki_ids(sys.argv[1])
        extract_soccer_articles(ids, sys.argv[2], sys.argv[3])