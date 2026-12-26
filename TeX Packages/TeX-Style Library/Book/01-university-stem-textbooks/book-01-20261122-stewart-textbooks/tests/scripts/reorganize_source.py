from pathlib import Path
from collections import Counter
import re
R=Path.cwd();s=(R/'build-reorganize/stewartvn-before.sty').read_text(encoding='utf-8')
marks=[('options','%%  0. PACKAGE OPTIONS'),('basicdeps','%%  1. ENCODING'),('typography','%%  2. TYPOGRAPHY'),('palette','%%  3. STEWART'),('drawingdeps','%%  4. TIKZ'),('geometry','%%  5. PAGE GRID'),('bookstate','%%  6. BOOK /'),('numberpolicy','% Shared numbering policy.'),('letterspace','% Letter-spaced text'),('pagestyles','%%  7. HEADER'),('marginbase','%%  8. MARGIN NOTES'),('chapter','%%  9. CHAPTER OPENER'),('section','%% 10. SECTION'),('objectives','%% 11. LESSON OBJECTIVES'),('subsection','%% 12. SUB-SECTION'),('marginalia','%%  STEP 2 -- MARGINALIA'),('titlepage','%%  STEP 2 -- TITLE PAGE'),('toc','%%  STEP 2 -- TABLE OF CONTENTS'),('exampleintro','%%  STEP 3 -- WORKED EXAMPLES'),('difficultypalette','%% ---- 17.'),('examplecounters','\\newcounter{stex}'),('examplehelpers','\\pgfkeys{/stex/mucdo'),('exampleenv','%% ---- 18.'),('solutionenv','%% ---- 19.'),('adaptive','%% ---- 20--21.'),('practice','%% ---- 22.'),('modelintro','%%  STEP 4 -- REAL-WORLD'),('fieldpalette','%% ---- 23.'),('modelhelpers','\\pgfkeys{/stmod/linhvuc'),('modelenv','%% ---- 24.'),('modelphase','%% ---- 25.'),('project','%% ---- 26.'),('theoryintro','%%  STEP 5 -- MODULE 2:'),('marginfixcomment','%% ---- 26b.'),('theorycounters','%% ---- 27.'),('theoryhelpers','% vertical rhythm shared'),('definition','%% ---- 28.'),('theorem','%% ---- 29.'),('corollaryproperty','%% ---- 30.'),('formula','%% ---- 31.'),('proof','%% ---- 32.'),('discovery','%% ---- 33.'),('toolsintro','%%  STEP 6 -- MODULE 3:'),('tables','%% ---- 34.'),('immini','%% ---- 35.'),('graph','%% ---- 36.'),('strategy','%% ---- 37.'),('comparison','%% ---- 38.'),('pitfall','%% ---- 39.'),('tip','%% ---- 40.'),('exerciseintro','%%  STEP 7 -- MODULE 4'),('qcounter','%% ---- 41.'),('answerregs','%% ---- single-source answer streaming:'),('qmodes','\\newif\\ifst@showans'),('qwidth','\\newlength{\\st@exw}'),('exercisebanner','%% ---- 42.'),('partbanner','%% ---- 43.'),('qlabel','%% ---- 44.'),('qrecord','% ghi lai loai cau,'),('store','% \\loigiai{...} : cat TOKEN'),('qrun','% Questions are captured once'),('mcq','%% ---- 45.'),('tf','%% ---- 46.'),('exercise2intro','%%  STEP 7 (PHAN 2)'),('shapes','\\usetikzlibrary{shapes.geometric}'),('qkeys','%% ---- 47.'),('saq','%% ---- 48.'),('essay','%% ---- 49.'),('review','%% ---- 50.'),('answerintro','%%  STEP 8 (GIAI DOAN CUOI,'),('answerhelpers','% (stOK / stNO are defined'),('cards','%% ---- 51.'),('answerheadings','%% ---- 52.'),('matrix','%% ---- 53.'),('detail','%% ---- 54.'),('teacher','%% ---- 54b.'),('print','%% ---- 55.'),('flowhooks','%% ---- 55b.'),('cheatsheet','%% ---- 55c.'),('hyperref','%% ---- 56.'),('end','\\endinput')]
p={};pos=0;prev='preamble'
for key,m in marks:
 end=s.index(m,pos);p[prev]=s[pos:end];pos=end;prev=key
p[prev]=s[pos:];used=set();late=[];deps=[]
def take(k):
 assert k not in used,k
 used.add(k);return p[k]
def move_lines(k,test,out):
 keep=[]
 for line in p[k].splitlines(keepends=True):
  if test(line):out.append(line)
  else:keep.append(line)
 p[k]=''.join(keep)
for k in ['basicdeps','typography','palette','drawingdeps','geometry','pagestyles','toolsintro','shapes']:
 move_lines(k,lambda x:x.startswith('\\RequirePackage') or x.startswith('\\usetikzlibrary'),deps)
move_lines('typography',lambda x:x.startswith('\\AddToHook'),late)
move_lines('qcounter',lambda x:x.startswith('\\pretocmd'),late)
move_lines('flowhooks',lambda x:x.startswith('\\AtBeginEnvironment'),late)
i=p['pagestyles'].index('% Extend header and footer rules');late.append(p['pagestyles'][i:]);p['pagestyles']=p['pagestyles'][:i]
t=p['toc'];i=t.index('\\newcommand*{\\stfrontmatter}');j=t.index('\\newcommand{\\sttoc}',i);front=t[i:j];t=t[:i]+t[j:];i=t.index('% Switch from front matter');main=t[i:];p['toc']=t[:i]
r=p['review'];i=r.index('% tieu de mot khoi:');j=r.index('% \\stconcept{',i);blockhead=r[i:j];p['review']=r[:i]+r[j:]
def clean(t):
 t=t.replace('theme palette in section 3','theme palette in M03').replace('(see section 0)','(see M01)')
 return '\n'.join(x for x in t.splitlines() if not re.match(r'^%%\s*[-=]{5,}',x) and not re.match(r'^%%\s*(?:STEP\b|\d+[a-z]?(?:--\d+)?\.)',x)).strip()+'\n'
def codes(t):
 out=[]
 for line in t.splitlines():
  end=len(line)
  for i,c in enumerate(line):
   if c=='%':
    n=0;j=i-1
    while j>=0 and line[j]=='\\':n+=1;j-=1
    if n%2==0:end=i;break
  x=re.sub(r'\s+','',line[:end])
  if x:out.append(x.replace('v4.10','v4.9'))
 return out
for k in ['exampleintro','modelintro','theoryintro','marginfixcomment','toolsintro','exerciseintro','exercise2intro','answerintro','basicdeps','drawingdeps','shapes']:
 assert not codes(take(k)),k
blocks=[]
def mod(n,title,role,api,state,depends,check,items):
 text='%% '+('='*76)+f'\n%% [M{n:02d}] '+title+'\n'
 for k,v in [('Vai trò',role),('Công khai',api),('Sở hữu',state),('Phụ thuộc',depends),('Kiểm chứng',check)]:text+='%% '+k+': '+v+'\n'
 text+='%% '+('='*76)+'\n\n'
 for j,(label,code) in enumerate(items,1):text+=f'% -- [{n:02d}.{j:02d}] '+label+'\n'+clean(code)+'\n'
 blocks.append(text)
pre='\n'.join(x for x in take('preamble').splitlines() if x.startswith('\\')).replace('v4.9','v4.10')+'\n'
mod(1,'CẤU HÌNH VÀ TÙY CHỌN','Phân tích tùy chọn, giữ nguyên mặc định.','Các khóa mode/theme, hai mặt, mở chương, lề.','st@mode, st@theme, st@print@*.','kvoptions nạp tại đây để khởi động bộ phân tích.','Các chế độ và tùy chọn cũ.',[('Bộ phân tích và mặc định',take('options'))])
mod(2,'NỀN TẢNG VÀ GÓI PHỤ THUỘC','Nạp thư viện theo thứ tự xác định.','Không có lệnh soạn nội dung.','Phụ thuộc ngoài; không sở hữu dữ liệu sách.','M01; hyperref cố ý nạp muộn tại M14.','pdfLaTeX, TeX Live hiện dùng.',[('Thư viện nền',''.join(deps))])
mod(3,'NHẬN DIỆN: PHÔNG CHỮ VÀ BẢNG MÀU','Định nghĩa vai trò chữ và màu ngữ nghĩa.','stbodyfont, stsupportfont, stlabelfont; các lệnh stset*font.','st@support*, st@label*, st@activerole; màu stCrimson/stBlue/...','M01--M02; đăng ký hook phông tại M14.','Cỡ chữ, đổi họ phông, bảng màu.',[('Chữ và cấu hình theo phông',take('typography')),('Bảng màu chủ đề',take('palette')),('Màu mức độ',take('difficultypalette')),('Màu lĩnh vực',take('fieldpalette')),('Giãn chữ dùng chung',take('letterspace'))])
mod(4,'HÌNH HỌC TRANG VÀ LỀ NGOÀI','Khung trang, trục thân bài, vùng trải rộng.','Các khóa lề M01 và tham số hình học hiện có.','st@fw, st@mpw, st@rule*; helper st@*widebox.','M01--M03; st@exfull khai báo M05, chỉ đọc khi dàn tài liệu.','Chẵn/lẻ, gáy, trục chữ, vùng full.',[('Khung trang và helper',take('geometry'))])
mod(5,'TRẠNG THÁI SÁCH, ĐÁNH SỐ VÀ THAM CHIẾU','Trạng thái dùng chung và chính sách số.','stsetbook, stnumbering, stresetex, stresethm, stthm*; stqref; công tắc đáp án/full.','Tiêu đề sách/chương/bài; stex, stthm, stq, stanchor; công tắc chế độ.','M01--M04; định danh PDF hoàn tất M14.','Ba chính sách số, đặt lại số, tham chiếu duy nhất.',[('Trạng thái sách',take('bookstate')),('Chính sách số',take('numberpolicy')),('Bộ đếm ví dụ',take('examplecounters')),('Bộ đếm lý thuyết',take('theorycounters')),('Bộ đếm câu và dấu trang',take('qcounter')),('Công tắc chế độ',take('qmodes'))])
mod(6,'ĐIỀU HƯỚNG: ĐẦU TRANG, CHÂN TRANG, MỤC LỤC','Hiển thị thông tin điều hướng.','sttoc, tableofcontents; kiểu trang stewart/stopener.','Nội dung mark và định dạng điều hướng; đọc trạng thái M05.','M02--M05; chuyển front/main matter M07; khởi tạo M14.','Đầu trang, mục lục, liên kết.',[('Đầu và chân trang',take('pagestyles')),('Mục lục',take('toc'))])
mod(7,'CẤU TRÚC SÁCH: BÌA, CHƯƠNG, BÀI, MỤC','Các điểm vào tạo cấu trúc sách.','sttitlepage, stchapter, stsection, stsubsection, stobjectives; stfrontmatter, stmainmatter.','Tham số mở chương; cập nhật trạng thái M05 qua các điểm vào này.','M03--M06; dấu trang đã khai báo M05.','Bìa/chương, tiêu đề dài, trang bên phải.',[('Bìa',take('titlepage')),('Chuyển phần đầu và phần chính',front+main),('Tiêu đề khối dùng chung',blockhead),('Đo chiều cao tiêu đề',take('flowhooks')),('Mở chương',take('chapter')),('Bài học',take('section')),('Mục tiêu bài học',take('objectives')),('Mục nhỏ',take('subsection'))])
mod(8,'NỘI DUNG LÝ THUYẾT','Dựng đối tượng lý thuyết và chứng minh.','stdefinition, sttheorem, stcorollary, stproperty, stformula, stproof, stdiscovery.','Nhịp khối lý thuyết; st@qed; đọc bộ đếm/chính sách M05.','M03--M07; không ghi kho đáp án M12.','Khung, số, chứng minh, nhãn, ngắt trang.',[('Helper lý thuyết',take('theoryhelpers')),('Định nghĩa',take('definition')),('Định lý',take('theorem')),('Hệ quả và tính chất',take('corollaryproperty')),('Công thức',take('formula')),('Chứng minh',take('proof')),('Khám phá',take('discovery'))])
mod(9,'VÍ DỤ, LỜI GIẢI VÀ ĐO THỬ','Ví dụ, bố cục lời giải, phạm vi đo có bảo vệ.','stexample, stsolution, stexplain, sttwocolsol, stpractice, stsolstep, stresult; API st*trial*.','st@ex* mức độ; st@trial*, st@measuring, box đo.','M03--M08; M11 dùng helper mức độ và đo.','Hai cột/dọc, trạng thái, phông, chú thích.',[('Mức độ và nhãn',take('examplehelpers')),('Ví dụ',take('exampleenv')),('Luồng lời giải và kết luận',take('solutionenv')),('Bố cục và phép đo',take('adaptive')),('Luyện tập',take('practice'))])
mod(10,'THÀNH PHẦN HỖ TRỢ VÀ CÔNG CỤ TRỰC QUAN','Ghi chú, mô hình, dự án, hình/bảng, công cụ tư duy.','stmargin*, stbiobox, stwarningmargin; stmodeling, stproject; stbbt*, immini, stgraph, ststrategy, stpitfall, sttip.','Tham số khung; st@mod*, st@im*, st@g*; bước chiến lược.','M03--M09; màu lĩnh vực thuộc M03.','Ghi chú lề, hình/bảng, Sai/Đúng, bước qua trang.',[('Ghi chú lề cơ bản',take('marginbase')),('Hệ thống ghi chú lề',take('marginalia')),('Chọn lĩnh vực',take('modelhelpers')),('Mô hình hóa',take('modelenv')),('Pha mô hình',take('modelphase')),('Dự án',take('project')),('Bảng biến thiên',take('tables')),('Hình cạnh văn bản',take('immini')),('Hệ trục tọa độ',take('graph')),('Chiến lược',take('strategy')),('Đối chiếu',take('comparison')),('Lỗi thường gặp',take('pitfall')),('Mẹo và phím máy tính',take('tip'))])
mod(11,'BÀI TẬP VÀ CÁC DẠNG CÂU HỎI','Dựng đề, ghi kết quả qua giao thức M12.','stexercises, stexpart, stmcq, choices, sttfq, tfchoices, stsaq, stessay, True, sticon*.','st@exw, st@qlab*, st@ch*, st@tf* giao diện, tham số icon/OMR.','M03--M10; M12 định nghĩa st@recinit/st@storesol và kho dữ liệu.','Dàn một lần, full chẵn/lẻ, đáp án và chế độ.',[('Bề rộng, kiểu lựa chọn',take('qwidth')),('Banner bài tập',take('exercisebanner')),('Phần bài tập',take('partbanner')),('Nhãn câu',take('qlabel')),('Luồng câu hỏi',take('qrun')),('Trắc nghiệm lựa chọn',take('mcq')),('Đúng/Sai',take('tf')),('Khóa tự luận',take('qkeys')),('Trả lời ngắn, OMR',take('saq')),('Tự luận, icon',take('essay'))])
mod(12,'KHO ĐÁP ÁN VÀ XUẤT LỜI GIẢI','Sở hữu dữ liệu M11, dựng đáp án và lời giải.','loigiai, stprintsolutions, stdung, stsai.','st@sid, st@partserial, st@setid, st@pfirst; st@<field>@<id>; kho thẻ.','M03--M11; ngữ cảnh nguồn lấy từ dữ liệu đã lưu.','Chương/Bài/Phần/Câu, liên kết hai chiều, keyonly/teacher.',[('Thanh ghi kho dữ liệu',take('answerregs')),('Ghi ngữ cảnh',take('qrecord')),('Lưu token lời giải',take('store')),('Truy cập và duyệt dữ liệu',take('answerhelpers')),('Thẻ đáp án',take('cards')),('Tiêu đề nhóm',take('answerheadings')),('Bảng đáp án nhanh',take('matrix')),('Chi tiết và nhóm phần nguồn',take('detail')),('Lời giải giáo viên',take('teacher')),('Xuất phần chưa in',take('print'))])
mod(13,'TỔNG KẾT CHƯƠNG VÀ HƯỚNG DẪN','Trang tổng kết và bảng tra lệnh.','stchapterreview, stconcept, stcformula, stmindmap, stmmitem; stcs*, stcmd, starg, stopt.','st@mmw; helper tổng kết/bảng tra.','M03--M12.','Tổng kết, sơ đồ, bảng tra, ngắt tùy chọn.',[('Tổng kết chương',take('review')),('Hướng dẫn và bảng tra',take('cheatsheet'))])
mod(14,'KHỞI TẠO, HOOK VÀ TÍCH HỢP CUỐI GÓI','Đăng ký hook/lệnh vá, hoàn tất PDF.','Không thêm giao diện soạn nội dung.','Hook phông, reset số câu, kiểu trang; metadata hyperref.','M01--M13 đã định nghĩa; marginfix vẫn nạp AtEndOfPackage theo M01.','Đối chiếu hình, chữ, số, mục lục, liên kết trước/sau.',[('Hook và lệnh vá tập trung',''.join(late)),('hyperref và tên tham chiếu',take('hyperref'))])
end=take('end');assert used==set(p),set(p)-used
header='''%% ============================================================================
%% stewartvn.sty -- Một tệp, tổ chức theo các khối chức năng nội bộ
%% Engine: pdfLaTeX; UTF-8, mã phông T5 cho tiếng Việt.
%%
%% MỤC LỤC MÃ: tìm [Mxx] tới khối, [xx.yy] tới thành phần.
%% M01 Cấu hình                     M08 Lý thuyết
%% M02 Nền tảng                     M09 Ví dụ, lời giải, đo thử
%% M03 Phông và màu                 M10 Ghi chú, công cụ hỗ trợ
%% M04 Hình học trang               M11 Bài tập, dạng câu hỏi
%% M05 Trạng thái, số, tham chiếu    M12 Kho đáp án, xuất lời giải
%% M06 Điều hướng                   M13 Tổng kết, hướng dẫn
%% M07 Cấu trúc sách                M14 Khởi tạo, hook, tích hợp
%%
%% QUY ƯỚC BẢO TRÌ
%% - Lệnh có @ là nội bộ; giao diện người soạn giữ nguyên tên/cú pháp.
%% - Mỗi khối ghi vai trò, giao diện, trạng thái sở hữu, phụ thuộc, kiểm chứng.
%% - Phụ thuộc định nghĩa sau chỉ gọi khi dàn tài liệu, không chạy lúc nạp.
%%   M11/M12 hợp tác qua kho dữ liệu; khai báo trước và gọi sau là có chủ ý.
%% - Hook/lệnh vá tập trung tại M14. M01 đăng ký marginfix nạp cuối gói
%%   bằng AtEndOfPackage để giữ đúng thứ tự nạp thư viện đã có.
%% - M05 khai báo trạng thái sách/số; M07 cập nhật chương/bài, M06 xóa
%%   tiêu đề khi mở mục lục; M08/M09/M11 tăng bộ đếm đối tượng tương ứng.
%% - M12 sở hữu kho st@<field>@<id>; M11 ghi num/ans/tf và gọi API thu thập
%%   M12. Chỉ đọc ngữ cảnh đã lưu khi in đáp án, không dùng tiêu đề hiện tại.
%% - M09 được khôi phục bộ đếm và trạng thái đã đăng ký trong phạm vi đo thử.
%% - Các khối là ranh giới tổ chức, không tạo phạm vi TeX riêng cho từng khối.
%% - Đợt tái tổ chức này không sửa lỗi chức năng hoặc thay đổi thiết kế.
%% ============================================================================
'''
new=header+pre+'\n'+''.join(blocks)+clean(end)
a=Counter(codes(s));b=Counter(codes(new));assert a==b,{'missing':list((a-b).elements()),'added':list((b-a).elements())}
(R/'stewartvn.sty').write_text(new,encoding='utf-8')
print('Reorganized',len(p),'fragments into',len(blocks),'internal modules.')
print('All non-comment code lines preserved exactly once, except the version marker.')
