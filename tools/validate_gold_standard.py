#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Tool to identify missing sentences in the gold standard.

This script compares sentence IDs between the gold standard file and
the sentences file to identify which sentences lack annotations.
It generates a detailed report to help fix issue #84.

Usage:
    python tools/validate_gold_standard.py
    python tools/validate_gold_standard.py --gold-standard resources/gold-standard.final
    python tools/validate_gold_standard.py --sentences resources/gold-standard.final.sentences --verbose
"""

import argparse
import os
import sys
from collections import defaultdict


def load_gold_standard_ids(gold_standard_file):
    """
    Load all sentence IDs from the gold standard annotation file.
    
    Gold standard format:
        sentence_id\ttoken_id\tchunk\tpos\tlemma\tframe\ttag
    
    :param str gold_standard_file: Path to gold standard TSV file
    :return: Set of sentence IDs present in gold standard
    :rtype: set
    """
    sentence_ids = set()
    
    try:
        with open(gold_standard_file, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    parts = line.split('\t')
                    sentence_id = str(int(parts[0]))  # Convert to int then back to string for consistency
                    sentence_ids.add(sentence_id)
                except (IndexError, ValueError) as e:
                    print(f"[WARNING] Could not parse line: {line}")
                    continue
    except IOError as e:
        print(f"[ERROR] Could not read file: {gold_standard_file}")
        sys.exit(1)
    
    return sentence_ids


def load_all_sentences_ids(sentences_file):
    """
    Load all sentence IDs from the sentences file.
    
    Sentences file format:
        One sentence per line with implicit ID based on line number (0-indexed)
    
    :param str sentences_file: Path to sentences file
    :return: Set of sentence IDs
    :rtype: set
    """
    sentence_ids = set()
    
    try:
        with open(sentences_file, 'r', encoding='utf-8') as f:
            for idx, line in enumerate(f):
                line = line.strip()
                if not line:
                    continue
                # Use simple integer ID to match gold standard format
                sentence_id = str(idx)
                sentence_ids.add(sentence_id)
    except IOError as e:
        print(f"[ERROR] Could not read file: {sentences_file}")
        sys.exit(1)
    
    return sentence_ids


def generate_missing_report(all_sentences, gold_standard_sentences, sentences_file, verbose=False):
    """
    Generate a report of missing sentences.
    
    :param set all_sentences: All available sentence IDs
    :param set gold_standard_sentences: Sentence IDs with annotations
    :param str sentences_file: Path to sentences file (for content retrieval)
    :param bool verbose: If True, show sentence content
    :return: Report string
    :rtype: str
    """
    missing_ids = sorted(all_sentences - gold_standard_sentences, key=int)
    
    report = []
    report.append("\n" + "="*80)
    report.append("GOLD STANDARD VALIDATION REPORT")
    report.append("="*80)
    report.append("")
    
    # Summary
    report.append(f"Total sentences available:       {len(all_sentences)}")
    report.append(f"Sentences in gold standard:      {len(gold_standard_sentences)}")
    report.append(f"Missing from gold standard:      {len(missing_ids)}")
    report.append("")
    
    if missing_ids:
        report.append("-"*80)
        report.append("MISSING SENTENCE IDs:")
        report.append("-"*80)
        
        # List missing IDs in groups for easier reading
        for i, sid in enumerate(missing_ids, 1):
            report.append(f"  [{i:2d}] Sentence {sid}")
        
        report.append("")
        
        # If verbose, show content of missing sentences
        if verbose:
            report.append("-"*80)
            report.append("MISSING SENTENCE CONTENT:")
            report.append("-"*80)
            
            try:
                with open(sentences_file, 'r', encoding='utf-8') as f:
                    lines = f.readlines()
                    for sid in missing_ids:
                        idx = int(sid)
                        if idx < len(lines):
                            sentence = lines[idx].strip()
                            report.append(f"\nID {sid}:")
                            report.append(f"  {sentence}")
            except IOError:
                report.append("[WARNING] Could not read sentence content")
        
        report.append("")
        report.append("-"*80)
        report.append("NEXT STEPS:")
        report.append("-"*80)
        report.append("1. Extract the missing sentences using this script with --verbose flag")
        report.append("2. Manually annotate them following the gold standard format:")
        report.append("   sentence_id\\ttoken_id\\tchunk\\tpos\\tlemma\\tframe\\ttag")
        report.append("3. Add the annotated sentences to the gold standard file")
        report.append("4. Re-run this script to verify all sentences are covered")
        report.append("")
    else:
        report.append("-"*80)
        report.append("✓ SUCCESS: All sentences are present in the gold standard!")
        report.append("-"*80)
        report.append("")
    
    report.append("="*80)
    
    return "\n".join(report)


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description='Validate and report missing sentences in gold standard',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  python tools/validate_gold_standard.py
  python tools/validate_gold_standard.py --verbose
  python tools/validate_gold_standard.py --gold-standard path/to/gold-standard.final
        '''
    )
    
    parser.add_argument(
        '--gold-standard',
        default='resources/gold-standard.final',
        help='Path to gold standard file (default: resources/gold-standard.final)'
    )
    
    parser.add_argument(
        '--sentences',
        default='resources/gold-standard.final.sentences',
        help='Path to sentences file (default: resources/gold-standard.final.sentences)'
    )
    
    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Show content of missing sentences'
    )
    
    args = parser.parse_args()
    
    # Verify files exist
    for filepath in [args.gold_standard, args.sentences]:
        if not os.path.exists(filepath):
            print(f"[ERROR] File not found: {filepath}")
            sys.exit(1)
    
    # Load data
    gold_standard_ids = load_gold_standard_ids(args.gold_standard)
    all_sentence_ids = load_all_sentences_ids(args.sentences)
    
    # Generate and print report
    report = generate_missing_report(all_sentence_ids, gold_standard_ids, args.sentences, args.verbose)
    print(report)


if __name__ == '__main__':
    main()
