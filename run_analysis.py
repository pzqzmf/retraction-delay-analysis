"""Execute every analysis notebook code cell in order.

Scientific dependencies are listed in requirements.txt. Outputs use the
standard nbformat 4 structure and can subsequently be opened in Jupyter/VS Code.
The process stops at the first error; an executed notebook is saved either way.
"""
import argparse
import contextlib
import copy
import datetime
import io
import json
import os
from pathlib import Path
import sys
import time
import traceback

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--notebook', default='analysis.ipynb')
    parser.add_argument('--output-dir', help='Optional separate output directory for validation runs')
    args=parser.parse_args()
    root=Path(__file__).resolve().parent
    os.chdir(root)
    if args.output_dir:
        os.environ['ANALYSIS_OUTPUT_ROOT']=str(Path(args.output_dir).resolve())
    output_root=Path(os.environ.get('ANALYSIS_OUTPUT_ROOT',str(root/'outputs')))
    os.environ.setdefault('MPLCONFIGDIR',str(output_root/'.mplcache'))
    os.environ.setdefault('OPENBLAS_NUM_THREADS','2')
    os.environ.setdefault('OMP_NUM_THREADS','2')
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    source=root/args.notebook
    nb=json.loads(source.read_text(encoding='utf-8'))
    executed=root/'analysis.ipynb'
    code_cells=[cell for cell in nb['cells'] if cell['cell_type']=='code']
    for cell in code_cells:
        cell['outputs']=[]
        cell['execution_count']=None
    namespace={'__name__':'__analysis__'}
    run_rows=[]
    started=time.perf_counter()
    failure=None
    for order,cell in enumerate(code_cells,1):
        print(f'Running analysis cell {order}/{len(code_cells)}',flush=True)
        out=io.StringIO(); err=io.StringIO()
        cell['execution_count']=order
        t0=time.perf_counter()
        def flush_streams():
            for stream,label in [(out,'stdout'),(err,'stderr')]:
                content=stream.getvalue()
                if content:
                    cell['outputs'].append({'output_type':'stream','name':label,'text':content})
                    stream.seek(0); stream.truncate(0)
        def capture(data):
            flush_streams()
            cell['outputs'].append({'output_type':'display_data','data':data,'metadata':{}})
        namespace['_CAPTURE_DISPLAY']=capture
        try:
            with contextlib.redirect_stdout(out),contextlib.redirect_stderr(err):
                code=''.join(cell['source'])
                exec(compile(code,f'analysis_cell_{order}','exec'),namespace)
            flush_streams()
            status='passed'
        except Exception as exc:
            flush_streams()
            failure=exc; status='failed'
            cell['outputs'].append({'output_type':'error','ename':type(exc).__name__,
                                    'evalue':str(exc),'traceback':traceback.format_exc().splitlines()})
            traceback.print_exc()
        run_rows.append({'cell':order,'status':status,'seconds':round(time.perf_counter()-t0,3)})
        executed.write_text(json.dumps(nb,ensure_ascii=False,indent=1),encoding='utf-8')
        if failure:
            break
        print(f'Finished analysis cell {order}',flush=True)
    report={'execution_method':'Sequential Python execution of every notebook code cell in a fresh process',
            'finished_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
            'total_code_cells':len(code_cells),'completed_code_cells':len(run_rows),
            'all_passed':failure is None,'seconds':round(time.perf_counter()-started,3),'cells':run_rows}
    valid=output_root/'validation'; valid.mkdir(parents=True,exist_ok=True)
    (valid/'execution_report.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    print('Saved executed notebook:',executed.name,flush=True)
    print('All cells passed:',failure is None,flush=True)
    if failure:
        raise SystemExit(1)

if __name__=='__main__':
    main()
