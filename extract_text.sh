#!/bin/bash
# call this script with the language you want to work with
# the accepted argument can be a language or a language code, e.g., 'en' OR 'english'
# sh extract_text.sh english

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
#wget $URL
echo "[CHECK] downloaded Wikipedia dump to " $(pwd)

# create directory to extract text
if [ ! -d "extracted" ]; then
    mkdir extracted
    echo "[CHECK] extracted directory created in " $(pwd)
else
    echo "[CHECK] extracted directory already exists in " $(pwd)
fi

# extract files (note: check system path to fact-extractor directory)
#bzcat "$LANGCODE"wiki-latest-pages-articles.xml.bz2 | fact-extractor/lib/WikiExtractor.py -o extracted
echo "[CHECK] extracted files"

# create directory to split extraction by article
if [ ! -d "corpus" ]; then
    mkdir corpus
    echo "[CHECK] corpus directory created in " $(pwd)
else
    echo "[CHECK] corpus directory already exists in " $(pwd)
fi

# split files and remove headers
#cat extracted/*/* | sed 's/<doc id="[[:alnum:]]*" url="[[:alnum:]\:\/\.\?\=]*" title="[[:alnum:][:space:]]*">//g' | csplit -z -s -f 'corpus/doc_' - '/</doc>/' {*}
#sed -i 's/<\/doc>//g' corpus/*
echo "[CHECK] split files"

# extract verbs and sort (note: check system path to tree-tagger directory)
find corpus -type f -exec bash -c "cat '{}' | tree-tagger/cmd/tree-tagger-"$LANGUAGE" | grep V[[:upper:]*] >> verbs" \;
sort -u verbs > unique-verbs
echo "[CHECK] extracted verbs"
