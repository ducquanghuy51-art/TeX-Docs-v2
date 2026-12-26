from pathlib import Path
import re
root=Path(__file__).resolve().parent
loader=(root/'vnthptbook.sty').read_text(encoding='utf-8')
def expand(m):return '\n% --- '+m[1]+' ---\n'+(root/m[1]).read_text(encoding='utf-8')+'\n'
flat=re.sub(r'\\input\{(vnthptbook-[^}]+\.code\.tex)\}',expand,loader)
(root/'standalone').mkdir(exist_ok=True)
(root/'standalone/vnthptbook.sty').write_text(flat,encoding='utf-8')
print('Generated standalone/vnthptbook.sty')
