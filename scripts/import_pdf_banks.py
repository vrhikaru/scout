"""Import the nine supplied exam banks; preserve PDF layout and mask answer keys.
Run with a Python environment containing pdfplumber, pypdfium2 and Pillow.
"""
import json,re,logging,sys
from pathlib import Path
import pdfplumber,pypdfium2 as pdfium
from PIL import Image,ImageDraw
logging.getLogger('pdfminer').setLevel(logging.ERROR)
SOURCE=Path(sys.argv[1]) if len(sys.argv)>1 else Path('C:/Users/Rex/OneDrive/文档/LineFiles')
ROOT=Path(__file__).resolve().parents[1]
SPECS=[('01群體生活題庫.pdf','group','群體生活'),('02 觀察題庫.pdf','observation','觀察'),('03訊號題庫.pdf','signals','訊號'),('04急救題庫.pdf','firstAid','急救'),('05結繩題庫.pdf','knots','結繩'),('06露營題庫.pdf','camping','露營'),('07估測題庫.pdf','estimation','估測'),('08製圖題庫.pdf','mapping','製圖'),('10資訊處理題庫.pdf','information','資訊處理')]
START=re.compile(r'^(?:【\s*([ＯＯOXＸ○〇ox１２３４1-4])\s*】\s*(\d+)\s*[.．、]|(\d+)\s*[.．、]\s*【\s*([ＯOXＸ○〇ox１２３４1-4])\s*】)')
OPTION=re.compile(r'[（(【]\s*([1-4１-４])\s*[）)】]')
def clean(s): return re.sub(r'\s+',' ',s).strip()
banks={}; report=[]
for filename,key,title in SPECS:
 cache=ROOT/'tmp/pdfs'/f'{key}-layout.json'
 cache.parent.mkdir(parents=True,exist_ok=True)
 if cache.exists(): pages=json.loads(cache.read_text(encoding='utf-8'))
 else:
  pages=[]
  with pdfplumber.open(SOURCE/filename) as pdf:
   for pg in pdf.pages:
    lines=pg.extract_text_lines()
    pages.append({'width':pg.width,'height':pg.height,'lines':[{k:l[k] for k in ['text','x0','x1','top','bottom','chars']} for l in lines]})
  cache.write_text(json.dumps(pages,ensure_ascii=False),encoding='utf-8')
 records=[]; boundaries=[]; section='TF'
 for pi,page in enumerate(pages):
  for li,line in enumerate(page['lines']):
   text=line['text']
   if re.match(r'二\s*[、，.]',text):
    section='MC'; boundaries.append((pi,line['top']))
   m=START.match(text)
   if m and line['x0'] < 90:
    ans=m[1] or m[4]; number=int(m[2] or m[3]); typ='TF' if ans in 'ＯOXＸ○〇ox' else 'MC'
    records.append({'page':pi,'line':li,'top':line['top'],'number':number,'type':typ,'ans':ans,'prefix':m.end()})
 # Require complete sequential source numbering, so omitted questions fail the import.
 for typ in ['TF','MC']:
  nums=[r['number'] for r in records if r['type']==typ]
  assert nums==list(range(1,max(nums)+1)),(key,typ,nums)
 doc=pdfium.PdfDocument(str(SOURCE/filename)); rendered={}; questions=[]
 folder=ROOT/'assets/question-banks'/key; folder.mkdir(parents=True,exist_ok=True)
 for ri,r in enumerate(records):
  nxt=records[ri+1] if ri+1<len(records) else None
  endpage=nxt['page'] if nxt else len(pages)-1
  parts=[]; texts=[]
  for pi in range(r['page'],endpage+1):
   page=pages[pi]; top=r['top']-2 if pi==r['page'] else 35
   bottom=nxt['top']-3 if nxt and pi==nxt['page'] else page['height']-35
   for bp,bt in boundaries:
    if bp==pi and top<bt<bottom: bottom=bt-3
   if bottom<=top: continue
   included=[l for l in page['lines'] if l['top']>=top and l['top']<bottom]
   if not included: continue
   # Ignore blank footer area; actual figures remain within the question's full vertical band.
   # Keep the full band so figures below text are preserved.
   if pi not in rendered: rendered[pi]=doc[pi].render(scale=1.7).to_pil().convert('RGB')
   im=rendered[pi].crop((round(38*1.7),round(top*1.7),round((page['width']-32)*1.7),round(bottom*1.7)))
   if pi==r['page']:
    line=page['lines'][r['line']]
    # Find exact answer marker characters, preserving the printed question number.
    chars=line['chars']; astart=next(i for i,c in enumerate(chars) if c['text']=='【'); aend=next(i for i in range(astart,len(chars)) if chars[i]['text']=='】')
    selected=chars[astart:aend+1]
    box=((min(c['x0'] for c in selected)-38-1)*1.7,(min(c['top'] for c in selected)-top-1)*1.7,(max(c['x1'] for c in selected)-38+1)*1.7,(max(c['bottom'] for c in selected)-top+1)*1.7)
    ImageDraw.Draw(im).rectangle(box,fill='white')
   parts.append(im)
   texts.extend(l['text'] for l in included)
  assert parts,(key,r)
  image=Image.new('RGB',(max(p.width for p in parts),sum(p.height for p in parts)), 'white'); y=0
  for part in parts: image.paste(part,(0,y)); y+=part.height
  name=f"{r['type'].lower()}-{r['number']:03}.webp"; image.save(folder/name,'WEBP',quality=88)
  text=clean(' '.join(texts)); text=START.sub('',text,count=1).strip()
  q={'type':r['type'],'q':text,'a':r['ans'] in 'ＯO○〇o' if r['type']=='TF' else int(r['ans'])-1,'image':f'assets/question-banks/{key}/{name}','sourceNumber':r['number'],'sourcePage':r['page']+1}
  if q['type']=='MC':
   markers=list(OPTION.finditer(text)); nums=[int(m[1]) for m in markers]
   assert nums==list(range(1,len(nums)+1)) and 2<=len(nums)<=4,(key,r['number'],nums,text)
   q['q']=text[:markers[0].start()].strip()
   q['o']=[clean(text[m.end():markers[i+1].start() if i+1<len(markers) else len(text)]) for i,m in enumerate(markers)]
   assert q['a']<len(q['o']),(key,r)
  if key=='estimation' and q['type']=='MC' and r['number'] in [6,8,14,20]:
   # Original embedded figure bounds in PDF points (the 300x300 image is a watermark).
   bounds={6:(405.28,516.798,521.28,574.788),8:(299.3,114.52,542.3,242.457),14:(371.3,505.908,494.3,563.524),20:(363.3,105.828,542.3,195.943)}[r['number']]
   full=doc[r['page']].render(scale=3).to_pil().convert('RGB')
   diagram=full.crop(tuple(round(v*3) for v in bounds))
   diagram_name=f"diagram-{r['number']:03}.webp"
   diagram.save(folder/diagram_name,'WEBP',quality=95)
   q['diagram']=f'assets/question-banks/{key}/{diagram_name}'
  questions.append(q)
 banks[key]={'title':title+'（高級考驗）','source':filename,'questions':questions}
 report.append({'subject':title,'file':filename,'pages':len(pages),'trueFalse':sum(q['type']=='TF' for q in questions),'multipleChoice':sum(q['type']=='MC' for q in questions)})
 print(title,len(questions),flush=True)
(ROOT/'advanced-questions.js').write_text('// Generated by scripts/import_pdf_banks.py; answers follow the supplied exam banks.\nObject.assign(questionBanks, '+json.dumps(banks,ensure_ascii=False,indent=2)+');\n',encoding='utf-8')
(ROOT/'scripts/import-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

