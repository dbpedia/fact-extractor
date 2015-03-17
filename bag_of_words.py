#!/usr/bin/env python
# -*- coding: utf-8 -*-

import codecs
import json
import re
import sys
from collections import Counter, OrderedDict

# clarifying usage (note: langcode is assumed to be consistent with extract_verbs.sh)
if len(sys.argv) != 3:
    print "usage: %s <LANGCODE> <FILENAME>" % __file__
    sys.exit(1)

# populating stop words list from file
with open('resources/stopwords/' + sys.argv[1]) as f:
    STOPWORDS = [l.strip() for l in f.readlines()]
print "[CHECK] ", len(STOPWORDS), "stopwords loaded"

# initializing empty dict of tokens
tokens = []

# regular expressions to match <doc> tags
HEAD = re.compile('<doc id="([0123456789]*)" url="[^"]*" title="[^"]*">')
TAIL = re.compile('</doc>')

# reading input file
print "[CHECK] reading input file"
with open(sys.argv[2]) as i:
    lines = i.readlines()
    # for each line
    for l in lines:
        # skipping <doc> tags
        if not (HEAD.match(l) or TAIL.match(l)):
            l_tokens = l.split()
            # adding tokens
            tokens += [token for token in l_tokens if token and token not in STOPWORDS]
print "[CHECK] read input file"

# generating sorted frequencies
print "[CHECK] populating frequencies"
freq = Counter(tokens)
voc = OrderedDict(sorted(freq.items(), key=lambda x: x[1], reverse=True))

# creating JSON dump
json.dump(voc, codecs.open('../vocabolario.json', 'wb', 'utf-8'), ensure_ascii=False, indent=2)
print "[CHECK] populated frequencies"
