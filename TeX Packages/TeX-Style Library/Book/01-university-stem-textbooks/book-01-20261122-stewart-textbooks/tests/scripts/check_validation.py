from pathlib import Path
import concurrent.futures,subprocess,json,sys,importlib.util
R=Path.cwd();D=R/'build-validation';(D/'invalid').mkdir(exist_ok=True);(D/'valid').mkdir(exist_ok=True)
def document(body='',opts='',pre=''):
 return '\\documentclass[11pt]{article}\n\\usepackage['+opts+']{stewartvn}\n'+pre+'\n\\begin{document}\n\\stsection{1.1}{Validation test}\n'+body+'\n\\end{document}\n'
def mcq(choices):return r'\begin{stmcq}Question.'+choices+r'\end{stmcq}'
def saq(a):return r'\begin{stsaq}{'+a+r'}Question.\end{stsaq}'
C=[]
def bad(name,code,body='',opts='',pre=''):C.append((name,code,document(body,opts,pre)))
bad('mcq-none','STV-MCQ-TRUE',mcq(r'\choices{A}{B}{C}{D}'))
bad('mcq-two','STV-MCQ-TRUE',mcq(r'\choices{\True A}{\True B}{C}{D}'))
bad('mcq-missing','STV-MCQ-MISSING',mcq(''))
bad('mcq-duplicate','STV-MCQ-DUPLICATE',mcq(r'\choices{\True A}{B}{C}{D}\choices{A}{\True B}{C}{D}'))
bad('tf-missing','STV-TF-MISSING',r'\begin{sttfq}Question.\end{sttfq}')
for name,value,code in [('long','12345','STV-SAQ-LENGTH'),('long-negative','-12,5','STV-SAQ-LENGTH'),('empty','','STV-SAQ-FORMAT'),('point','1.5','STV-SAQ-FORMAT'),('letters','2a','STV-SAQ-FORMAT'),('minus','-','STV-SAQ-FORMAT'),('comma','1,','STV-SAQ-FORMAT'),('plus','+2','STV-SAQ-FORMAT')]:bad('saq-'+name,code,saq(value))
bad('level-example','STV-CHOICE',r'\begin{stexample}[mucdo=WRONG]{Title}Body.\end{stexample}')
bad('level-question','STV-CHOICE',r'\begin{stessay}[mucdo=WRONG]Body.\end{stessay}')
bad('mode','STV-MODE',opts='mode=WRONG')
bad('theme','STV-THEME',opts='theme=WRONG')
bad('inner-negative','STV-DIMENSION',opts='inner=-1cm')
bad('inner-nounit','STV-DIMENSION',opts='inner=2')
bad('outer-small','STV-GRID',opts='outer=3cm')
bad('binding-negative','STV-DIMENSION',opts='bindingoffset=-1mm')
bad('grid-no-width','STV-GRID',opts='inner=17cm,outer=5cm')
bad('font-zero','STV-POSITIVE',pre=r'\stsetsupportsans{0}{12.5}')
bad('font-bad','STV-NUMBER',pre=r'\stsetlabelsans{large}{10}')
bad('font-leading','STV-LEADING',pre=r'\stsetsupportserif{10}{9}')
bad('ratio-one','STV-RATIO',r'\immini[ratio=1]{Text}{\rule{1cm}{1cm}}')
bad('ratio-negative','STV-NONNEGATIVE',r'\immini[ratio=-0.2]{Text}{\rule{1cm}{1cm}}')
bad('gap-negative','STV-NONNEGATIVE',r'\immini[gap=-0.1]{Text}{\rule{1cm}{1cm}}')
bad('align-bad','STV-CHOICE',r'\immini[align=middle]{Text}{\rule{1cm}{1cm}}')
bad('ratio-sum','STV-RATIO',r'\immini[ratio=0.8,gap=0.3]{Text}{\rule{1cm}{1cm}}')
bad('graph-unit','STV-POSITIVE',r'\begin{stgraph}[unit=0]\end{stgraph}')
bad('graph-range','STV-RANGE',r'\begin{stgraph}[xmin=3,xmax=1]\end{stgraph}')
bad('graph-number','STV-NUMBER',r'\begin{stgraph}[xmin=wrong]\end{stgraph}')
bad('graph-ticks','STV-TICKS',r'\begin{stgraph}[xmin=-1.5]\end{stgraph}')
bad('graph-bool','STV-CHOICE',r'\begin{stgraph}[ticks=yes]\end{stgraph}')
bad('bbt-width','STV-POSITIVE',r'\stbbt[colw=0]{0,1}{+}{0,1}')
bad('bbt-sign','STV-BBT-SIGN',r'\stbbt{0,1}{?}{0,1}')
bad('bbt-y-count','STV-BBT-LIST',r'\stbbt{0,1}{+}{0}')
bad('bbt-x-count','STV-BBT-LIST',r'\stbbt{0}{}{0}')
bad('bbt-coefficient','STV-CHOICE',r'\stbbtquad[a=wrong]{0}{1}')
bad('score-negative','STV-NONNEGATIVE',r'\begin{stessay}[diem=-1]Question.\end{stessay}')
bad('score-text','STV-NUMBER',r'\begin{stessay}[diem=wrong]Question.\end{stessay}')
bad('essay-icon','STV-CHOICE',r'\begin{stessay}[icon=unknown]Question.\end{stessay}')
bad('icon-scale','STV-POSITIVE',r'\sticon[-1]{cas}')
bad('icon-name','STV-CHOICE',r'\sticon{unknown}')
bad('model-field','STV-CHOICE',r'\begin{stmodeling}[linhvuc=wrong]{Title}Body.\end{stmodeling}')
bad('project-height','STV-DIMENSION',r'\stprojfig[0cm]{}{Caption}')
bad('margin-height','STV-DIMENSION',r'\renewcommand{\stMarginFigH}{-1cm}\stmarginfig{}{Caption}')
bad('mcq-empty','STV-EMPTY',mcq(r'\choices{\True A}{}{C}{D}'))
bad('mcq-marker-only','STV-EMPTY',mcq(r'\choices{\True}{B}{C}{D}'))
bad('tf-empty','STV-EMPTY',r'\begin{sttfq}\tfchoices{A}{}{C}{D}\end{sttfq}')
bad('tf-duplicate','STV-TF-DUPLICATE',r'\begin{sttfq}\tfchoices{A}{B}{C}{D}\tfchoices{A}{B}{C}{D}\end{sttfq}')
bad('grid-too-narrow','STV-GRID',opts='inner=14cm,outer=5cm')
def invalid(c):
 name,code,text=c;folder=D/'invalid';f=folder/(name+'.tex');f.write_text(text,encoding='utf-8')
 r=subprocess.run(['pdflatex','-interaction=batchmode','-halt-on-error','-output-directory='+str(folder),str(f)],cwd=R,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
 log=(folder/(name+'.log')).read_text(errors='replace')
 if r.returncode==0 or code not in log:raise RuntimeError(name+' did not report '+code+':\n'+log[-1300:])
 return {'case':name,'error':code,'passed':True}
def valid(src):
 spec=importlib.util.spec_from_file_location('snapshotter',R/'build-reorganize/check_reorganization.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 stem=Path(src).stem;folder=D/'valid'
 for i in range(4):
  r=subprocess.run(['pdflatex','-interaction=batchmode','-halt-on-error','-output-directory='+str(folder),src],cwd=R,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
  log=(folder/(stem+'.log')).read_text(errors='replace')
  if r.returncode:raise RuntimeError(stem+' failed:\n'+log[-1400:])
  unstable=any(x in log for x in ['Label(s) may have changed','There were undefined references','Rerun to get outlines right'])
  if i>=1 and not unstable:break
 if unstable:raise RuntimeError(stem+' did not stabilize')
 state=m.snapshot(folder/(stem+'.pdf'));state['guard']=[line.strip() for line in log.splitlines() if line.startswith('GUARD-')]
 old=json.loads((R/'build-reorganize/before'/(stem+'.snapshot.json')).read_text(encoding='utf-8'))
 if state!=old:raise RuntimeError(stem+' valid output changed: '+str([k for k in old if old[k]!=state[k]]))
 return {'case':stem,'pages':state['page_count'],'identical':True}
if __name__=='__main__':
 kind=sys.argv[1]
 if kind=='invalid':jobs=C;fn=invalid
 else:
  spec=importlib.util.spec_from_file_location('cases',R/'build-reorganize/check_reorganization.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
  jobs=[c for c in m.CASES if 'review-edge-cases' not in c];fn=valid
 result=[]
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
  futures=[pool.submit(fn,c) for c in jobs]
  for f in concurrent.futures.as_completed(futures):
   row=f.result();result.append(row);print(row['case']+': PASS',flush=True)
 (D/(kind+'-results.json')).write_text(json.dumps(result,indent=2),encoding='utf-8')
 print('ALL '+str(len(result))+' '+kind.upper()+' CASES PASSED',flush=True)
