from pathlib import Path
import fitz,json,re
r=Path(__file__).resolve().parent.parent
# Recheck the rounding engine, unchanged in this release.
cases={41:[1,1,1,0,0],42:[0,0,0,0,7],43:[0,0,0,0,0],44:[1,1,2,1,1],45:[99,1,0,0,0],46:[1,1,1,1,1],47:[123,97,51,6,3],48:[1001]*5};rounding=[]
log=(r/'analytics-test-build.txt').read_text()
for number,counts in cases.items():
 total=sum(counts);percent=[c*1000//total for c in counts] if total else [0]*5
 if total:
  rem=[c*1000%total for c in counts]
  for i in sorted(range(5),key=lambda i:(-rem[i],i))[:1000-sum(percent)]:percent[i]+=1
 hits=re.findall(r'MATRIX-'+str(number)+r'=(\d+),(\d+),(\d+),(\d+),(\d+)',log);assert hits
 for hit in hits:assert list(map(int,hit))==percent
 rounding.append({'case':number,'tenths_percent':percent})
(r/'analytics-validation.json').write_text(json.dumps({'rounding_cases':rounding,'passed':True},indent=2))
cd=fitz.open(r/'columns-test.pdf');assert 'SINGLE-PASS-COUNT=1' in (r/'columns-test-build.txt').read_text();assert '\n'.join(p.get_text() for p in cd).count('FOOTNOTE-CHECK')==1
(r/'columns-validation.json').write_text(json.dumps({'single_pass_counter':1,'footnote_visible_once':True},indent=2))
sd=fitz.open(r/'semantic-test.pdf');markers={}
for word in ['OPENING-A','OPENING-B','FIRST-STEP','LAST-STEP','CONCLUSION','Boundary fixture for the final argument.']:
 hits=[i+1 for i,p in enumerate(sd) if word in p.get_text()];assert len(hits)==1;markers[word]=hits[0]
assert markers['OPENING-A']==markers['OPENING-B'];assert markers['LAST-STEP']==markers['CONCLUSION']>markers['Boundary fixture for the final argument.']
(r/'semantic-validation.json').write_text(json.dumps({'markers':markers,'passed':True},indent=2))
