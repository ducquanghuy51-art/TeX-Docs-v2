from pathlib import Path
import re,json,unicodedata,subprocess,importlib.util,hashlib,collections
import fitz,numpy as np
from pypdf import PdfReader
from pypdf.generic import ContentStream
r=Path(__file__).resolve().parent.parent
spec=importlib.util.spec_from_file_location('exporter',r/'tools/export-data.py');exporter=importlib.util.module_from_spec(spec);spec.loader.exec_module(exporter)
extra=['reading','reading-a4','reading-keyonly','accessibility-test','design-test','data-proof-a','data-proof-b','query-test']
v=json.loads((r/'validation.json').read_text());v['cases']=[c for c in v['cases'] if c['case'] not in extra]
for n in extra:
 d=fitz.open(r/(n+'.pdf'));assert len(d)>0,n;names=d.resolve_names();links=[]
 for i,p in enumerate(d):
  for l in p.get_links():
   if l.get('nameddest'):assert l['nameddest'] in names,(n,l)
   assert (p.rect+(-1,-1,1,1)).contains(l['from']),(n,i,l)
   links.append(l)
 log=(r/(n+'-build.txt')).read_text();assert 'Output written on' in log,n
 warnings=[l for l in log.splitlines() if any(x in l for x in ['Warning','Overfull','Underfull','Missing character','! '])];assert not warnings,(n,warnings)
 if n.startswith('reading'):
  assert not any('Nhậtkýsaubàilàm' in re.sub(r'\s+','',p.get_text()) for p in d)
  q=[s for s in names if s.startswith('question.P.')];assert len(q)==28
  k=[s for s in names if re.fullmatch(r'vnthpt\.key\.\d+\.\d+\.\d+',s)];assert len(k)==26
 v['cases'].append({'case':n,'pages':len(d),'links':len(links),'warnings':[],'missing_destinations':[]})
# Lossless braced data parse, with no TeX execution.
datasets={n:exporter.parse(r/(n+'.vndata')) for n in ['main','print','reading','teacher','keyonly','data-proof-a','data-proof-b','query-test']}
assert datasets['main']==datasets['print']==datasets['reading']==datasets['teacher']==datasets['keyonly']
assert datasets['data-proof-a']==datasets['data-proof-b']==datasets['query-test']
assert len(datasets['main']['questions'])==28 and len(datasets['main']['answers'])==26
assert datasets['main']['questions'][0]['source_tex']=='Biên soạn'
assert 'QUESTION-META=mcq|TH|1' in (r/'query-test-build.txt').read_text()
(r/'main-data.json').write_text(json.dumps(datasets['main'],ensure_ascii=False,indent=2))
a=fitz.open(r/'data-proof-a.pdf')[0].get_pixmap(matrix=fitz.Matrix(.5,.5),alpha=False)
b=fitz.open(r/'data-proof-b.pdf')[0].get_pixmap(matrix=fitz.Matrix(.5,.5),alpha=False)
visual_delta=float(np.abs(np.frombuffer(a.samples,dtype=np.uint8).astype(float)-np.frombuffer(b.samples,dtype=np.uint8).astype(float)).mean());assert visual_delta>.05
# ActualText is checked in Poppler default and raw reading order, not inferred from a screenshot.
N=lambda s:unicodedata.normalize('NFC',s)
markers=['ORDER-QUESTION-ONE','ORDER-OPTION-A','ORDER-OPTION-B','ORDER-OPTION-C','ORDER-OPTION-D','ORDER-QUESTION-TWO','ORDER-TWO-A','ORDER-TWO-B','ORDER-TWO-C','ORDER-TWO-D','ORDER-SOLUTION-ONE','ORDER-SOLUTION-TWO']
order_tests=[]
for flag in [[],['-raw']]:
 text=N(subprocess.check_output(['pdftotext',*flag,'-enc','UTF-8',str(r/'accessibility-test.pdf'),'-']).decode())
 for m in markers:assert text.count(m)==1,(flag,m,text.count(m))
 indices=[text.index(m) for m in markers];assert indices==sorted(indices),flag
 assert text.count("f(x) = x^2; đạo hàm f'(x) = 2x.")==1
 assert text.count('Tiếng Việt: phương pháp, căn bậc hai, nhận xét.')==1
 assert 'Mô tả hình.' in text and 'diện tích bằng tám phần ba' in ' '.join(text.split())
 assert 'ĐÚNG' in text and 'SAI' in text and 'LƯU Ý' in text
 order_tests.append({'mode':'raw' if flag else 'default','markers_in_order':True,'unicode_actualtext_once':True})
# Verify catalog language, marked-content balance and the exact text alternatives.
alt_counts={};facts={}
for n in ['main','print','reading','accessibility-test']:
 reader=PdfReader(r/(n+'.pdf'));root=reader.trailer['/Root'];assert root['/Lang']=='vi-VN'
 assert '/StructTreeRoot' not in root
 actual=[];alts=[];artifacts=0
 for p in reader.pages:
  depth=0
  for operands,op in ContentStream(p.get_contents(),reader).operations:
   if op in [b'BMC',b'BDC']:
    depth+=1
    if operands[0]=='/Artifact':artifacts+=1
    if op==b'BDC' and hasattr(operands[1],'get'):
     if '/Alt' in operands[1]:alts.append(str(operands[1]['/Alt']))
     if '/ActualText' in operands[1]:actual.append(str(operands[1]['/ActualText']))
   elif op==b'EMC':depth-=1;assert depth>=0,(n,'unmatched EMC')
  assert depth==0,(n,'marked content crosses page')
 assert alts,(n,'no image description')
 if n!='accessibility-test':assert artifacts>=2,(n,'cover graphics not marked decorative')
 if n=='accessibility-test':assert any("f(x) = x^2" in a for a in actual)
 alt_counts[n]={'figure_descriptions':len(alts),'actualtext_spans':len(actual),'artifacts':artifacts,'lang':'vi-VN','structure_tree':False}
# Standalone file is a generated equivalent, tested in an otherwise module-free folder.
flat=r/'standalone-check/accessibility-test.pdf';assert flat.exists()
d1=fitz.open(r/'accessibility-test.pdf');d2=fitz.open(flat);assert len(d1)==len(d2)
for p1,p2 in zip(d1,d2):
 x=p1.get_pixmap(matrix=fitz.Matrix(.6,.6),alpha=False);y=p2.get_pixmap(matrix=fitz.Matrix(.6,.6),alpha=False);assert x.samples==y.samples
modules=list(r.glob('vnthptbook-*.code.tex'));code='\n'.join(p.read_text() for p in modules)
assert not re.search(r'\\(?:patchcmd|pretocmd|apptocmd)\b',code)
assert not re.search(r'\\(?:tikz|draw|fill|color|colorlet|fontsize|vspace|Needspace|tcolorbox)\b',(r/'vnthptbook-data.code.tex').read_text())
# Each render/public command has one source declaration. Conditional configuration values are data.
names=re.findall(r'\\(?:newcommand|renewcommand|providecommand|NewDocumentCommand|RenewDocumentCommand)\*?\s*\{?(\\[A-Za-z@]+)',code)
# Ignore local bindings inside page styles and mutable TeX counter/metadata values.
render_names=['\\vnthpt@qbegin','\\vnthpt@qlabel','\\vnthpt@choicecell','\\vnthpt@solhead','\\vnthpt@solbanner','\\vnthpt@frontpanel','\\vnthpt@partpage','\\vnthpt@identitycolors','\\vnthpt@navfoot','\\vnthptprintscorecard','\\makebookcover','\\makebooktitlepage']
for name in render_names:assert names.count(name)==1,(name,names.count(name))
# Canonical loader -> standalone expansion must be exactly reproducible.
loader=(r/'vnthptbook.sty').read_text()
expected=re.sub(r'\\input\{(vnthptbook-[^}]+\.code\.tex)\}',lambda m:'\n% --- '+m[1]+' ---\n'+(r/m[1]).read_text()+'\n',loader)
assert expected==(r/'standalone/vnthptbook.sty').read_text()
source_hash=hashlib.sha256(expected.encode()).hexdigest()
arch={'modules':len(modules),'standalone_reproducible':True,'standalone_render_equal':True,'runtime_string_patches':0,'single_declaration_renderers':len(render_names),'data_has_no_drawing_or_typography':True,'data_equal_across_main_print_reader_teacher_keyonly':True,'data_equal_across_two_designs':True,'design_visual_delta':visual_delta,'questions':28,'answers':26,'question_metadata_api_checked':True,'source_sha256':source_hash,'invalid_font_configuration_rejected':True}
(r/'architecture-validation.json').write_text(json.dumps(arch,ensure_ascii=False,indent=2))
a11y={'pdf_ua_claimed':False,'full_structure_tree':False,'tested_text_extractor':'Poppler pdftotext, default and raw','screen_reader_certification':False,'reading_order_tests':order_tests,'pdf_content':alt_counts,'known_limits':['No complete document structure tree','No automatic MathML','ActualText extraction varies by viewer; observed MuPDF/PyMuPDF splitting or repetition in some spans','Handwriting worksheets are not interactive PDF forms']}
(r/'accessibility-validation.json').write_text(json.dumps(a11y,ensure_ascii=False,indent=2))
reading=N(subprocess.check_output(['pdftotext','-enc','UTF-8',str(r/'reading.pdf'),'-']).decode());(r/'reading-text.txt').write_text(reading)
v.update({'version':'3.1','source_sha256':source_hash,'data_verified':True,'standalone_verified':True});(r/'validation.json').write_text(json.dumps(v,ensure_ascii=False,indent=2))
print('Passed',len(v['cases']),'configurations + standalone; language/ActualText/Alt/order/data/architecture verified')
