#!/bin/bash
# call this script with the language you want to work with
# the accepted argument can be a language or a language code, e.g., 'en' OR 'english'
# sh extract_verbs.sh english

set -e

cd ..

if [[ $# -ne 1 ]]; then
    echo "usage: sh $(basename "$0") <LANGUAGE>"
    exit 1
fi

# lowercase argument
LANGUAGE="$(echo $1 | tr '[:upper:]' '[:lower:]')"

# switch statement to select language
case $LANGUAGE in
    "bulgarian" | "bg")
        LANGUAGE="bulgarian"
        LANGCODE="bg"
        ;;
    "chinese" | "zh")
        LANGUAGE="chinese"
        LANGCODE="zh"
        ;;
    "dutch" | "nl")
        LANGUAGE="dutch"
        LANGCODE="nl"
        ;;
    "english" | "en")
        LANGUAGE="english"
        LANGCODE="en"
    ;;
    "estonian" | "et")
        LANGUAGE="estonian"
        LANGCODE="et"
        ;;
    "finnish" | "fi")
        LANGUAGE="finnish"
        LANGCODE="fi"
        ;;
    "french" | "fr")
        LANGUAGE="french"
        LANGCODE="fr"
        ;;
    "galician" | "gl")
        LANGUAGE="galician"
        LANGCODE="gl"
        ;;
    "german" | "de")
        LANGUAGE="german"
        LANGCODE="de"
        ;;
    "italian" | "it")
        LANGUAGE="italian"
        LANGCODE="it"
        ;;
    "latin" | "la")
        LANGUAGE="latin"
        LANGCODE="la"
        ;;
    "mongolian" | "mn")
        LANGUAGE="mongolian"
        LANGCODE="mn"
        ;;
    "polish" | "pl")
        LANGUAGE="polish"
        LANGCODE="pl"
        ;;
    "portuguese" | "pt")
        LANGUAGE="portuguese"
        LANGCODE="pt"
        ;;
    "russian" | "ru")
        LANGUAGE="russian"
        LANGCODE="ru"
        ;;
    "slovak" | "sk")
        LANGUAGE="slovak"
        LANGCODE="sk"
        ;;
    "spanish" | "es")
        LANGUAGE="spanish"
        LANGCODE="es"
        ;;
    "swahili" | "sw")
        LANGUAGE="swahili"
        LANGCODE="sw"
        ;;
    *)
        echo "invalid language parameter: quitting"
        exit 1
        ;;
esac

# download Wikipedia dump
URL="http://download.wikimedia.org/"$LANGCODE"wiki/latest/"$LANGCODE"wiki-latest-pages-articles.xml.bz2"
echo "[CHECK] downloading Wikipedia dump to " $(pwd)
wget $URL
echo "[CHECK] downloaded Wikipedia dump to " $(pwd)

# create directory to extract text
if [ ! -d "extracted" ]; then
    mkdir extracted
    echo "[CHECK] extracted directory created in " $(pwd)
else
    echo "[CHECK] extracted directory already exists in " $(pwd)
fi

# extract files (note: check system path to fact-extractor directory)
bzcat "$LANGCODE"wiki-latest-pages-articles.xml.bz2 | fact-extractor/lib/WikiExtractor.py -o extracted
echo "[CHECK] extracted files"

# create directory to split extraction by article
if [ ! -d "corpus" ]; then
    mkdir corpus
    echo "[CHECK] corpus directory created in " $(pwd)
else
    echo "[CHECK] corpus directory already exists in " $(pwd)
fi

# split files and remove headers
cat extracted/*/* | sed 's/<doc id="[[:alnum:]]*" url="[[:alnum:]\:\/\.\?\=]*" title="[[:alnum:][:space:]]*">//g' | csplit -z -s -f 'corpus/doc_' - '/</doc>/' {*}
sed -i 's/<\/doc>//g' corpus/*
echo "[CHECK] split files"

# cat extracted/*/* | csplit --suppress-matched -z -f 'corpus/doc_' - '/</doc>/' {*}
# Build a single big file
# find extracted -type f -exec cat {} \; > all-extracted.txt
# Extract verbs with TreeTagger
# N.B. treetagger segfaults with the single big file, run it over each article instead

# extract verbs and sort (note: check system path to tree-tagger directory)
find corpus -type f -exec bash -c "cat '{}' | tree-tagger/cmd/tree-tagger-"$LANGUAGE" | grep V[[:upper:]*] >> verbs" \;

# cat all-extracted.txt | treetagger/cmd/tree-tagger-italian | grep VER | sort -u > verbi.txt
# find extracted -type f -exec bash -c "cat '{}' | treetagger/cmd/tree-tagger-"$LANGUAGE" | grep VER >> verbs" \;

sort -u verbs > unique-sorted-verbs
echo "[CHECK] extracted verbs"

# Extract vocabulary
# python scripts/bag_of_words.py all-extracted.txt
# POS tagging + chunker with TextPro
# perl textpro.pl -verbose -html -l ita -c token+sentence+pos+chunk -o . ~/srl/training/"$LANGCODE"wiki/gold
