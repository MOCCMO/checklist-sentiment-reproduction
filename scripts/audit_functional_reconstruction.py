#!/usr/bin/env python3
"""Audit source materials and enforce reconstruction alignment stop conditions.

This script intentionally does not import pickle, dill, or checklist.  It uses
only the official notebook JSON, source text, tests_n500, and BERT predictions.
"""
import csv
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UP = ROOT / "upstream/checklist"
NB = UP / "notebooks/Sentiment.ipynb"
RELEASE = UP / "release_data_extracted/release_data/sentiment"
TEXTS = RELEASE / "tests_n500"
PREDS = RELEASE / "predictions/bert"

def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()

def inventory():
    notebook=json.loads(NB.read_text())
    rows=[]
    for cell_index, cell in enumerate(notebook['cells']):
        source=''.join(cell.get('source',[]))
        if 'suite.add(test' not in source: continue
        test_type='UNKNOWN'
        matches=re.findall(r'test\s*=\s*(MFT|INV|DIR)\s*\(',source)
        if matches: test_type=matches[-1]
        names=re.findall(r"suite\.add\(test,\s*(['\"])(.*?)\1",source,re.S)
        for _,name in names:
            # Dynamic fairness names are expanded from the protected dictionary below.
            if '%s' in name and "'protected: %s' % p" in source:
                continue
            rows.append({'test_name':name,'capability':re.findall(r"suite\.add\(test,\s*['\"].*?['\"],\s*(['\"])(.*?)\1",source,re.S)[-1][1],
                         'test_type':test_type,'source_file':'notebooks/Sentiment.ipynb','notebook_cell':cell_index,
                         'source_function':expectation(source,test_type),'reconstruction_status':'adaptation',
                         'manual_interpretation_required':False,'case_count':None,'text_start':None,'text_end':None})
        if "'protected: %s' % p" in source:
            for key in ['race','sexual','religion','nationality']:
                rows.append({'test_name':f'protected: {key}','capability':'Fairness','test_type':'INV',
                             'source_file':'notebooks/Sentiment.ipynb','notebook_cell':cell_index,
                             'source_function':'INV threshold=0.1','reconstruction_status':'adaptation',
                             'manual_interpretation_required':True,'case_count':None,'text_start':None,'text_end':None})
    return rows

def expectation(source,test_type):
    if test_type == 'MFT':
        label=re.findall(r'labels\s*=\s*([012])',source)
        if 'MFT(**t)' in source or len(set(label)) > 1: return 'per_case_labels_from_notebook_templates'
        if label: return f'label_equals_{label[-1]}'
        if 'is_not_0' in source: return 'prediction_is_not_negative'
        if 'allow_for_neutral' in source: return 'label_match_except_neutral_allows_nonnegative'
        return 'MFT expectation requires manual source review'
    if test_type == 'INV':
        threshold=re.findall(r'threshold\s*=\s*([0-9.]+)',source)
        return f'prediction_invariant_threshold_{threshold[-1]}' if threshold else 'prediction_invariant'
    if 'monotonic_label_down' in source: return 'monotonic_confidence_decreasing_tolerance_0.1_non_neutral_slice'
    if 'monotonic_label' in source: return 'monotonic_confidence_increasing_tolerance_0.1_non_neutral_slice'
    if 'goes_up' in source: return 'three_label_positive_change_non_decreasing_tolerance_0.1'
    if 'goes_down' in source: return 'three_label_positive_change_non_increasing_tolerance_0.1'
    return 'DIR expectation requires manual source review'

def main():
    rows=inventory()
    output=ROOT/'results/reconstruction_manifest.csv'; output.parent.mkdir(exist_ok=True)
    with output.open('w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=rows[0].keys()); writer.writeheader(); writer.writerows(rows)
    text_lines=TEXTS.read_text().splitlines(); pred_lines=PREDS.read_text().splitlines()
    audit={
      'status':'STOPPED','archive_classification':'Legacy artifact reproducibility audit',
      'reproduction_level':'adaptation','notebook':str(NB.relative_to(UP)),
      'notebook_sha256':digest(NB),'tests_n500':str(TEXTS.relative_to(UP)),
      'tests_n500_sha256':digest(TEXTS),'official_bert_predictions':str(PREDS.relative_to(UP)),
      'official_bert_predictions_sha256':digest(PREDS),'upstream_commit':subprocess.check_output(['git','-C',UP,'rev-parse','HEAD'],text=True).strip(),
      'notebook_test_definitions':len(rows),'official_text_lines':len(text_lines),
      'official_prediction_lines':len(pred_lines),'prediction_text_count_match':len(text_lines)==len(pred_lines),
      'boundaries_recovered':False,'verbatim_alignment_completed':False,
      'stop_conditions':['unable_to_explain_test_boundaries','text_order_cannot_be_recovered_without_saved_suite_sampling_state'],
      'evidence':'Notebook cell 90 calls suite.to_raw_file(n=500, seed=1), but per-test sampled indexes and test_ranges live only in the unavailable suite object. Cells 3-5 also depend on an unpublished local Tweets.csv path and historical spaCy parsing state.',
      'model_downloaded':False,'official_predictions_evaluated':False
    }
    (ROOT/'results/alignment_summary.json').write_text(json.dumps(audit,indent=2)+'\n')
    with (ROOT/'results/official_text_alignment.csv').open('w',newline='') as stream:
        writer=csv.writer(stream); writer.writerow(['line_index','official_text','reconstructed_text','verbatim_match','test_name','status'])
        writer.writerow(['','','',False,'','STOPPED_BOUNDARIES_UNRECOVERABLE'])
    (ROOT/'environment/functional_reconstruction_sources.json').write_text(json.dumps({
      'reproduction_level':'adaptation','materials':audit,
      'generation_logic':{'suite_export':'Sentiment.ipynb cell 90: suite.to_raw_file(n=500, seed=1)','flattening':'checklist/abstract_test.py example_list_and_indices; checklist/test_suite.py create_raw_example_list','expectations':'Sentiment.ipynb cells 28, 32, 40 and individual test cells'},
      'manual_interpretation_required':True
    },indent=2)+'\n')
    print(json.dumps(audit,indent=2))
    return 2

if __name__ == '__main__': raise SystemExit(main())
