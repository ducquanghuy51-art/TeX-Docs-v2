from pathlib import Path
import fitz,unicodedata,re,json,statistics
r=Path(__file__).resolve().parent.parent;reports=[];extracted={}
def compact(text):return re.sub(r'\s+','',unicodedata.normalize('NFC',text)).lower()
for name in ['omr-long','omr-long-a4','omr-long-teacher']:
 d=fitz.open(r/(name+'.pdf'));sheets=[]
 for i,p in enumerate(d):
  text=compact(p.get_text())
  if (('bàilàmcánhân' in text or 'bảnđốichiếu' in text) and 'họvàtên' in text) or 'phiếutrảlời·mãđề731·tiếptheo' in text:sheets.append(i)
 assert len(sheets)>=2,(name,sheets)
 circles=[];cellwidths=[];cellheights=[];filled=0;identifiers=[]
 for n,i in enumerate(sheets):
  p=d[i];text=compact(p.get_text());assert 'phiếutrảlời' in text and '731' in text
  if n:assert 'phiếutrảlời·mãđề731·tiếptheo' in text
  if n<len(sheets)-1:assert 'còntiếpởtrangsau' in text
  else:assert 'còntiếpởtrangsau' not in text
  identifiers.append({'pdf_page':i+1,'name_and_code':True,'continued':n>0,'more_pages_notice':n<len(sheets)-1})
  for item in p.get_drawings():
   box=item['rect']
   if abs(box.width-11*72/72.27)<.05 and abs(box.height-box.width)<.05:
    assert box.x0>=0 and box.y0>=0 and box.x1<=p.rect.width and box.y1<=p.rect.height
    circles.append(box.width*25.4/72)
    if item.get('fill') and sum(item['fill'])/len(item['fill'])<.8:filled+=1
   if abs(box.width-24*72/25.4)<.08 and abs(box.height-6*72/25.4)<.08:
    assert box.x0>=0 and box.y0>=0 and box.x1<=p.rect.width and box.y1<=p.rect.height
    cellwidths.append(box.width/4*25.4/72);cellheights.append(box.height*25.4/72)
 assert len(circles)==576,(name,len(circles))
 assert len(cellwidths)==12,(name,len(cellwidths))
 assert filled==(168 if name.endswith('teacher') else 0),(name,filled)
 assert max(abs(x-6) for x in cellwidths+cellheights)<.02
 report={'case':name,'form_pages':len(sheets),'page_identifiers':identifiers,'circle_count':len(circles),'filled_marks':filled,'mean_circle_diameter_mm':statistics.mean(circles),'writing_groups':len(cellwidths),'mean_cell_width_mm':statistics.mean(cellwidths),'mean_cell_height_mm':statistics.mean(cellheights),'all_shapes_within_page':True}
 reports.append(report)
assert abs(reports[0]['mean_circle_diameter_mm']-reports[1]['mean_circle_diameter_mm'])<.01
assert abs(reports[0]['mean_cell_width_mm']-reports[1]['mean_cell_width_mm'])<.01
(r/'omr-validation.json').write_text(json.dumps({'forms':reports,'physical_sizes_match_across_papers':True},ensure_ascii=False,indent=2))
print('OMR shapes and continuations passed for three variants')
