"""Validate the recorded notebook execution and its study outputs."""
import argparse
import ast
import csv
import gzip
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent

def csv_rows(path):
    opener=gzip.open if path.suffix=='.gz' else open
    with opener(path,'rt',encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--outputs',type=Path,default=ROOT/'outputs')
    args=parser.parse_args()
    out=args.outputs
    run=json.loads((out/'validation/execution_report.json').read_text(encoding='utf-8'))
    assert run['all_passed'] and run['completed_code_cells']==run['total_code_cells']==22
    if run.get('record_type')=='saved_interactive_notebook_audit':
        env=json.loads((out/'validation/environment.json').read_text(encoding='utf-8'))
        assert run['python']==env['python']
        assert run['seconds'] is None and run['finished_utc'] is None
        recorded_counts=([None]+list(range(2,23)) if run.get('setup_output_cleared',False)
                         else list(range(1,23)))
        assert [c['execution_count'] for c in run['cells']]==recorded_counts
    nb=json.loads((ROOT/'analysis.ipynb').read_text(encoding='utf-8'))
    cells=[c for c in nb['cells'] if c['cell_type']=='code']
    assert len(cells)==22
    setup_cleared=(cells[0]['execution_count'] is None and not cells[0]['outputs'])
    expected_counts=[None]+list(range(2,23)) if setup_cleared else list(range(1,23))
    assert [c['execution_count'] for c in cells]==expected_counts
    if run.get('record_type')=='saved_interactive_notebook_audit':
        assert bool(run.get('setup_output_cleared',False))==setup_cleared
    for cell in cells:
        ast.parse(''.join(cell['source']))
        assert not any(o['output_type']=='error' for o in cell['outputs'])
    assert sum('image/png' in o.get('data',{}) for c in cells for o in c['outputs'])==7
    keys=csv_rows(out/'validation/key_statistics_validation.csv')
    expected={'n_total','n_source_rows','bulk_T10_records','A_R2','B_R2','delta_R2','partial_R2','wald_chi2'}
    assert {row['check'] for row in keys}==expected and all(row['pass']=='True' for row in keys)
    summary=json.loads((out/'validation/analysis_summary.json').read_text(encoding='utf-8'))
    assert summary['design_intercept_columns']==1
    assert summary['design_rank']==summary['design_columns']
    assert summary['raw_processed_ID_set_equal']
    required=['Table_2','Table_3','Table_4']+[f'Table_S{i}' for i in range(1,15)]+[
        'Table_S15_Panel_A','Table_S15_Panel_B','Table_S16']
    for table in required:
        assert csv_rows(out/'tables'/f'{table}.csv'),table
    for file,expected in [('data/raw/retraction_watch.csv.gz',63275),
                           ('data/processed/study_window.csv.gz',56752)]:
        assert len(csv_rows(ROOT/file))==expected,file
    assert len(csv_rows(out/'data/sample_analytic.csv.gz'))==56751
    s10=csv_rows(out/'tables/Table_S10.csv')
    legal=next(row for row in s10 if row['Reason category']=='Legal disputes')
    assert legal['OR, baseline']=='0.90761*\n[0.82377, 0.99998]'
    assert summary['country_harmonisation']['distinct_labels']==182
    assert summary['country_harmonisation']['China_publications']==32559
    assert summary['country_harmonisation']['country_count_changed_records']==101
    print('Passed: 22 analysis code cells, seven embedded figures, and 20 numerical manuscript tables.')
    print('Passed: fixed-input counts, key model statistics, design-matrix checks, and interval formatting.')
    if setup_cleared:
        print('The initialisation-cell output is intentionally cleared; result-cell execution records are retained.')

if __name__=='__main__':
    main()
