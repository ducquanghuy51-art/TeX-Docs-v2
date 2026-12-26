from pathlib import Path
import concurrent.futures,hashlib,json,subprocess,sys
import pymupdf as fitz
ROOT=Path.cwd()
CASES=['demo_stewartvn.tex']+['build-duplex/'+n+'.tex' for n in ['book-section','book-chapter','book-continuous','book-keyonly','book-teacher','adaptive-solutions','alignment-duplex','alignment-simplex','harden-long','harden-even-start','harden-teacher','harden-trial','harden-trial-off','font-calibration-test','review-edge-cases']]
def digest(value):return hashlib.sha256(json.dumps(value,ensure_ascii=False,sort_keys=True).encode()).hexdigest()
def snapshot(pdf):
 d=fitz.open(pdf);pages=[]
 for p in d:
  spans=[]
  for block in p.get_text('dict')['blocks']:
   for line in block.get('lines',[]):
    for span in line['spans']:
     spans.append([span['text'],span['font'],round(span['size'],5),span['color'],[round(v,4) for v in span['bbox']]])
  links=[]
  for link in p.get_links():
   links.append({k:str(v) if k in ['from','to'] else v for k,v in link.items() if k not in ['xref','id']})
  pages.append({'pixels':hashlib.sha256(p.get_pixmap(matrix=fitz.Matrix(.65,.65),alpha=False).samples).hexdigest(),'text':digest(spans),'links':digest(links)})
 return {'pages':pages,'toc':d.get_toc(),'page_count':len(d)}
def run_case(src,phase):
 out=ROOT/'build-reorganize'/phase;out.mkdir(exist_ok=True)
 stem=Path(src).stem
 for attempt in range(4):
  result=subprocess.run(['pdflatex','-interaction=batchmode','-halt-on-error','-output-directory='+str(out),src],cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
  log=(out/(stem+'.log')).read_text(encoding='utf-8',errors='replace')
  if result.returncode:raise RuntimeError(stem+' failed: '+log[-1500:])
  unstable=any(t in log for t in ['Label(s) may have changed','There were undefined references','Rerun to get outlines right'])
  if attempt>=1 and not unstable:break
 if unstable:raise RuntimeError(stem+' did not stabilize')
 state=snapshot(out/(stem+'.pdf'))
 state['guard']=[line.strip() for line in log.splitlines() if line.startswith('GUARD-')]
 (out/(stem+'.snapshot.json')).write_text(json.dumps(state,ensure_ascii=False,indent=2),encoding='utf-8')
 if phase=='after':
  old=json.loads((ROOT/'build-reorganize/before'/(stem+'.snapshot.json')).read_text(encoding='utf-8'))
  if old!=state:
   differences=[k for k in old if old[k]!=state[k]]
   raise RuntimeError(stem+' changed: '+','.join(differences))
 return stem+': '+str(state['page_count'])+' pages'+(' -- identical' if phase=='after' else ' -- baseline saved')
if __name__=='__main__':
 phase=sys.argv[1]
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
  futures=[pool.submit(run_case,src,phase) for src in CASES]
  for f in concurrent.futures.as_completed(futures):print(f.result(),flush=True)
 print('ALL '+str(len(CASES))+' CASES PASSED',flush=True)
