from pathlib import Path
import pymupdf as pdf

root=Path(__file__).resolve().parent
source=root/'after'
mm=72/25.4

def line(page,x1,y1,x2,y2):
    page.draw_line((x1*mm,y1*mm),(x2*mm,y2*mm),color=(0,0,0),width=.55)

def ruler(page,x,y):
    line(page,x,y,x+100,y)
    for dx in range(0,101,10):
        line(page,x+dx,y-1,x+dx,y+1)
    page.insert_text(((x+103)*mm,(y+1)*mm),'100 mm',fontsize=7)

with pdf.open() as proof, pdf.open(source/'cover-long-a4-print.pdf') as cover, pdf.open(source/'print-a4.pdf') as book:
    proof.insert_pdf(cover,from_page=0,to_page=0,links=False)
    proof.insert_pdf(book,from_page=11,to_page=12,links=False)
    assert 'MÃ ĐỀ' in proof[1].get_text() and 'Nhật ký' in proof[2].get_text()
    ruler(proof[1],48,289)
    ruler(proof[2],48,289)
    proof.set_metadata({'title':'A4 print proof - cover and worksheets'})
    proof.save(root/'in-thu-a4.pdf')

with pdf.open() as proof, pdf.open(source/'jacket-long-print.pdf') as jacket:
    p=proof.new_page(width=420*mm,height=297*mm)
    rect=jacket[0].rect
    x=(p.rect.width-rect.width)/2
    y=(p.rect.height-rect.height)/2
    p.show_pdf_page(pdf.Rect(x,y,x+rect.width,y+rect.height),jacket,0)
    x=x/mm
    y=y/mm
    left,right=x+3,x+395
    top,bottom=y+3,y+273
    for edge in (left,right):
        for yy,sign in [(top,-1),(bottom,1)]:
            line(p,edge,yy+sign*3,edge,yy+sign*7)
        sign=-1 if edge==left else 1
        for yy in (top,bottom):
            line(p,edge+sign*3,yy,edge+sign*7,yy)
    for fold in (left+190,left+202):
        line(p,fold,top-3,fold,top-6)
        line(p,fold,bottom+3,fold,bottom+6)
    ruler(p,35,291)
    proof.set_metadata({'title':'A3 print proof - 190 x 270 mm wraparound cover'})
    proof.save(root/'in-thu-bia-trai-a3.pdf')
