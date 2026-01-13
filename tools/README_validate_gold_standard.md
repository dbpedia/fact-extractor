# Gold Standard Validation Tool

## Purpose

This tool identifies and reports missing sentence annotations in the gold standard file. It helps address GitHub issue #84 by systematically detecting which sentences lack annotations.

## What is the Gold Standard?

The gold standard is a manually annotated test dataset used to evaluate the accuracy of the fact extraction pipeline. Each sentence in the gold standard contains:
- Sentence ID
- Token-level annotations including:
  - Part-of-speech tags
  - Lemmas
  - Frame labels (semantic frames)
  - Named entity tags

## The Problem

Some sentences exist in the corpus but lack annotations in the gold standard, causing evaluation warnings like:
```
[WARNING] evaluate_against_gold - No gold standard for sentence [0120]. Skipping...
```

This incomplete coverage leads to:
- Inaccurate evaluation metrics
- Skipped sentences during testing
- Incomplete validation of the pipeline

## Solution

This tool automatically identifies which sentences are missing and generates a detailed report.

## Usage

### Basic Usage
```bash
python tools/validate_gold_standard.py
```

### Show Missing Sentence Content
```bash
python tools/validate_gold_standard.py --verbose
```

### Custom File Paths
```bash
python tools/validate_gold_standard.py --gold-standard path/to/gold-standard.final \
                                       --sentences path/to/sentences.txt
```

## Output

The tool generates a report showing:
1. **Summary statistics**
   - Total sentences available
   - Sentences already in gold standard
   - Number of missing sentences

2. **List of missing sentence IDs**
   - Numbered list of all gaps

3. **Sentence content** (with `--verbose` flag)
   - Full text of each missing sentence

4. **Next steps**
   - Instructions for adding missing annotations

## Example Output

```
================================================================================
GOLD STANDARD VALIDATION REPORT
================================================================================

Total sentences available:       487
Sentences in gold standard:      474
Missing from gold standard:      13

--------------------------------------------------------------------------------
MISSING SENTENCE IDs:
--------------------------------------------------------------------------------
  [ 1] Sentence 120
  [ 2] Sentence 121
  [ 3] Sentence 124
  ...

--------------------------------------------------------------------------------
NEXT STEPS:
--------------------------------------------------------------------------------
1. Extract the missing sentences using this script with --verbose flag
2. Manually annotate them following the gold standard format:
   sentence_id	token_id	chunk	pos	lemma	frame	tag
3. Add the annotated sentences to the gold standard file
4. Re-run this script to verify all sentences are covered
```

## Next Steps for Resolving Issue #84

1. **Run this tool** to identify the gaps
2. **Extract missing sentences** with `--verbose` flag
3. **Manually annotate them** using the established tagging conventions
4. **Add annotations** to `resources/gold-standard.final`
5. **Verify completion** by running this tool again

## Annotation Format

Gold standard annotations follow this TSV format:
```
sentence_id	token_id	chunk	pos	lemma	frame	tag
```

Where:
- `sentence_id`: Numeric ID (0, 1, 2, ...)
- `token_id`: Token position in sentence
- `chunk`: Surface form of the token
- `pos`: Part-of-speech tag
- `lemma`: Base form of the word
- `frame`: Semantic frame (e.g., "Attività", "Sconfitta")
- `tag`: Annotation tag (LU, FE_FRAME, O for outside)

See `resources/gold-standard.final` for examples.

## Implementation Details

The tool:
- Parses the gold standard TSV file
- Loads sentence IDs from the sentences file
- Compares the two sets
- Reports gaps and provides guidance

## Related Files

- `resources/gold-standard.final` - Main gold standard file
- `resources/gold-standard.final.sentences` - Raw sentences
- `unsupervised/evaluate.py` - Evaluation script that uses gold standard

## GitHub Issue

This tool addresses: [Issue #84 - Add missing sentences to gold standard](https://github.com/dbpedia/fact-extractor/issues/84)
