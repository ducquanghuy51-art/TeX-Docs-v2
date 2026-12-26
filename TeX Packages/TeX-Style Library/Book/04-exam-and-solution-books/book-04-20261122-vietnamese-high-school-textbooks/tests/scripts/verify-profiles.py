from pathlib import Path
import fitz,json,re,unicodedata,hashlib,numpy as np
r=Path(__file__).resolve().parent.parent
cases=['main','print','a4','print-a4','print-simplex','cover-crowded','cover-long','cover-long-a4','cover-long-print','cover-long-a4-print','cover-dense','jacket-long','jacket-long-print','teacher','keyonly','omr-start','compact','relaxed','legacy-math','scorecard-compact','semantic-test','columns-test','analytics-test','omr-long','omr-long-a4','omr-long-teacher','navigation-minimal','jacket','jacket-a4','jacket-print','jacket-thin','profile-metrics','profile-metrics-print','profile-metrics-a4','profile-metrics-print-a4']
def norm(s):return re.sub(r'\s+','',unicodedata.normalize('NFKC',s))
reports=[]
for n in cases:
 d=fitz.open(r/(n+'.pdf'));assert len(d)>0,(n,'empty PDF')
 names=d.resolve_names();links=[]
 for i,p in enumerate(d):
  for l in p.get_links():
   if l.get('nameddest'):assert l['nameddest'] in names,(n,i,l)
   assert (p.rect+(-1,-1,1,1)).contains(l['from']),(n,i,l)
   links.append((i,l))
 for level,title,page in d.get_toc():assert 1<=page<=len(d),(n,title,page)
 log=(r/(n+'-build.txt')).read_text(errors='replace');assert 'Output written on' in log,(n,'incomplete build output')
 issues=[s for s in log.splitlines() if any(w in s for w in ['Warning','Overfull','Underfull','Missing character','! '])];assert not issues,(n,issues)
 blanks=[i+1 for i,p in enumerate(d) if not p.get_text().strip()]
 rep={'case':n,'pages':len(d),'links':len(links),'blank_pages':blanks,'missing_destinations':[],'warnings':[]}
 if n in ['main','a4','teacher','keyonly','omr-start','compact','relaxed','legacy-math','scorecard-compact','print-simplex']:assert not blanks,(n,blanks)
 if n in ['main','a4','print','print-a4','print-simplex','teacher','keyonly']:
  qnames={s for s in names if s.startswith('question.P.')};assert len(qnames)==28,(n,len(qnames))
  knames={s for s in names if re.fullmatch(r'vnthpt\.key\.\d+\.\d+\.\d+',s)};assert len(knames)==26,(n,len(knames))
  targets={l.get('nameddest') for _,l in links}
  for k in knames:assert k.replace('vnthpt.key.','question.P.') in targets
  if n=='keyonly':assert knames<=targets and not any(s.startswith('question.S.') for s in names)
  else:
   sols={s for s in names if s.startswith('question.S.')};assert len(sols)==28 and sols<=targets and qnames<=targets,(n,'two-way links')
  if n!='keyonly':
   study=[i+1 for i,p in enumerate(d) if 'Nhậtkýsaubàilàm' in norm(p.get_text())];assert len(study)==1,(n,study)
   t=norm(d[study[0]-1].get_text())
   for f in ['Mìnhđãsaiởđâu','Vìsaomắclỗi','Nộidungcầnôn','Ngàylàmlại','Dấuhiệuđãtiếnbộ']:assert f in t,(n,f)
  footlinks=[l for i,l in links if l['from'].y0>d[i].rect.height-58]
  rep['footer_links']=len(footlinks)
  if n in ['print','print-a4','print-simplex']:assert not footlinks,(n,'print footer should be uncluttered')
  else:assert len(footlinks)>12,(n,'screen navigation absent')
 if n in ['print','print-a4']:
  assert len(d)%2==0
  for target in ['vnthpt.nav.problem.1','vnthpt.nav.problem.2','vnthpt.nav.key.1','vnthpt.nav.key.2']:
   assert (names[target]['page']+1)%2==1,(n,target,names[target])
  for _,t,p in d.get_toc():
   if t.startswith('PHẦN') or t=='Trang tên sách':assert p%2==1,(n,t,p)
  assert d.get_toc()[-1][1]=='Bìa sau' and d.get_toc()[-1][2]%2==0
  for i in blanks:
   px=d[i-1].get_pixmap(matrix=fitz.Matrix(.2,.2),colorspace=fitz.csGRAY);assert min(px.samples)==255,(n,i,'blank verso has ink')
 if n.startswith('profile-metrics'):
  W=210 if n.endswith('a4') else 190;pr='print' in n
  expected=(31,20) if pr and W==210 else ((28,18) if pr else ((22,22) if W==210 else (20,20)))
  obs=[]
  for i,p in enumerate(d):
   left=p.search_for('PAGE-'+('ONE' if i==0 else 'TWO')+'-LEFT')[0].x0*25.4/72
   right=(p.rect.width-p.search_for('PAGE-'+('ONE' if i==0 else 'TWO')+'-RIGHT')[0].x1)*25.4/72
   exp=expected if i==0 or not pr else expected[::-1]
   assert abs(left-exp[0])<.15 and abs(right-exp[1])<.15,(n,i,left,right,exp)
   spans=[sp for b in p.get_text('dict')['blocks'] if 'lines' in b for line in b['lines'] for sp in line['spans'] if sp['text']==str(i+1) and sp['bbox'][1]>p.rect.height-60]
   assert len(spans)==1,(n,i,spans)
   center=(spans[0]['bbox'][0]+spans[0]['bbox'][2])/2
   assert (center>p.rect.width/2)==(i==0 or not pr),(n,i,'page number side')
   obs.append({'left_mm':left,'right_mm':right})
  rep['measured_margins']=obs
 if n.startswith('cover-'):
  t=norm(d[0].get_text());tp=norm(d[1 if 'print' not in n else 2].get_text())
  authornames=['NguyễnMinhAn','TrầnThuHà','LêHoàngNam','PhạmNgọcAnh','VũThanhBình','ĐỗKhánhLinh','BùiQuangHuy','HoàngHảiYến']
  if n in ['cover-dense','cover-crowded']:authornames+=['NguyễnHảiĐăng','TrầnMinhChâu','LêNhậtLinh','PhạmAnhKhoa']
  if n=='cover-crowded':authornames+=['NguyễnThanhTú','TrầnHoàiAn','LêBảoNgọc','PhạmMinhQuân']
  for a in authornames:assert a in t and a in tp,(n,a)
  assert 'TẬPII/IV' in t and 'Giảitíchvàứngdụng' in t
  assert 'vậndụngchuyênsâu' in norm(d.metadata['title']),(n,d.metadata)
  for a in authornames:assert a in norm(d.metadata['author']),(n,'author metadata',a)
  fit=re.findall(r'COVER-FIT: title=(\d+); subtitle=(\d+); authors=(\d+); graph-height=([\d.]+)pt',log);assert fit,n
  title,sub,auth,gh=fit[0];assert int(title)>=25 and int(sub)>=12 and int(auth)>=9
  rep.update({'title_pt':int(title),'subtitle_pt':int(sub),'authors_pt':int(auth),'graph_height_mm':float(gh)*25.4/72.27,'author_count':len(authornames)})
  if float(gh)*25.4/72.27<=36:assert 'f(x)=x2' in t,(n,'compact mathematical motif absent')
  W=210 if 'a4' in n else 190;H=297 if W==210 else 270
  for b in d[0].get_text('blocks'):
   assert b[0]>=0 and b[1]>=0 and b[2]<=W*72/25.4+.2 and b[3]<=H*72/25.4+.2,(n,b)
 if n.startswith('jacket'):
  p=d[0];W,H=(210,297) if n=='jacket-a4' else (190,270);spine=6 if n=='jacket-thin' else 12
  assert abs(p.mediabox.width*25.4/72-(2*W+spine+6))<.02
  assert abs(p.trimbox.width*25.4/72-(2*W+spine))<.02
  assert abs(p.trimbox.height*25.4/72-H)<.02
  assert 'THIN-SPINE-TEXT-MUST-NOT-APPEAR' not in p.get_text()
 if n in ['print','print-a4','print-simplex','cover-long-print','cover-long-a4-print','jacket-long-print','jacket-print']:
  delta=0
  for p in d:
   pix=p.get_pixmap(matrix=fitz.Matrix(.3,.3),colorspace=fitz.csRGB);a=np.frombuffer(pix.samples,dtype=np.uint8).reshape(-1,3).astype(int);delta=max(delta,int(np.ptp(a,axis=1).max()))
  assert delta<=1,(n,delta);rep['max_rgb_delta']=delta
 if n in ['main','print']:
  px=d[0].get_pixmap(matrix=fitz.Matrix(.7,.7),colorspace=fitz.csGRAY);coverage=1-np.frombuffer(px.samples,dtype=np.uint8).mean()/255
  rep['mean_cover_darkness']=float(coverage)
  assert coverage>.75 if n=='main' else coverage<.12,(n,coverage)
  rep['pdf_page_layout']=d.xref_get_key(d.pdf_catalog(),'PageLayout')[1]
  assert rep['pdf_page_layout']==('/OneColumn' if n=='main' else '/TwoPageRight')
 reports.append(rep)
(r/'validation.json').write_text(json.dumps({'version':'3.1','source_sha256':hashlib.sha256((r/'vnthptbook.sty').read_bytes()).hexdigest(),'cases':reports},ensure_ascii=False,indent=2))
print('Passed',len(reports),'configurations')
