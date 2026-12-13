"""Import 11411 specialty banks; retain ambiguous and written material for self review.
Dependencies: pdfplumber, pypdfium2, Pillow. Sources listed in reference/specialty-sources.json.
"""
import json,re,sys,logging
from pathlib import Path
from collections import Counter
import pdfplumber,pypdfium2 as pdfium
from PIL import Image,ImageDraw
logging.getLogger('pdfminer').setLevel(logging.ERROR)
ROOT=Path(__file__).resolve().parents[1]
SOURCE=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'tmp/specialty-pdfs'
KEYS={'01':'hygiene','02':'publicHealth','03':'astronomy','05':'music','06':'photography','08':'safety','09':'earthScience','11':'radio','12':'computerRepair','14':'painting','15':'fitness','17':'citizen','18':'nationalCitizen','19':'bicycleRepair','20':'electrician','21':'ballSports','22':'environment'}
START=re.compile(r'^【\s*([ＯO〇○ＸXx１２３４1-4])\s*】\s*(\d+)(?:[.．、]|\s|$)\s*')
SECTION=re.compile(r'^[一二三四五六七八九十]+[、．]')
OPTION=re.compile(r'[【（(]\s*([1-4１-４])\s*[】）)]')
CLEAN=lambda s:re.sub(r'\s+',' ',s).strip()
banks={};reports=[]
only=set(sys.argv[2].split(',')) if len(sys.argv)>2 else None
if only:
 banks=json.loads((ROOT/'specialty-questions.js').read_text(encoding='utf8').split('Object.assign(questionBanks,',1)[1].rsplit(');',1)[0])
 reports=json.loads((ROOT/'scripts/specialty-import-report.json').read_text(encoding='utf8'))
for source in sorted(json.loads((ROOT/'reference/specialty-sources.json').read_text(encoding='utf8')),key=lambda f:f['title']):
 filename=source['title'];key=KEYS[filename[:2]]
 if only and key not in only:continue
 reports=[r for r in reports if r['key']!=key]
 title=re.search(r'^\d+(.+?)專科章',filename)[1].strip();cache=ROOT/'tmp/specialty-layout'/f'{key}.json';cache.parent.mkdir(parents=True,exist_ok=True)
 if cache.exists():pages=json.loads(cache.read_text(encoding='utf8'))
 else:
  pages=[]
  with pdfplumber.open(SOURCE/filename) as pdf:
   for pg in pdf.pages:
    pages.append({'width':pg.width,'height':pg.height,'lines':[{k:l[k] for k in ['text','x0','x1','top','bottom','chars']} for l in pg.extract_text_lines()], 'images':[{k:im[k] for k in ['x0','x1','top','bottom','width','height']} for im in pg.images]})
  cache.write_text(json.dumps(pages,ensure_ascii=False),encoding='utf8')
 print('extracted',title,len(pages),flush=True)
 events=[];section='';sid=0;written=False;issues=[]
 for pi,page in enumerate(pages):
  for li,line in enumerate(page['lines']):
   text=line['text'];m=START.match(text)
   if SECTION.match(text) and (line['x0']<100 or any(t in text for t in ['是非題','選擇題','問答題','簡答題','填充題'])):
    section=text;sid+=1;written=not any(t in text for t in ['是非','選擇']);events.append({'kind':'section','page':pi,'top':line['top'],'section':section,'sid':sid,'written':written});continue
   if m and line['x0']<78 and not written:
    event_top=line['top']
    if not text[m.end():].strip():
     prior=[l for l in page['lines'][:li] if l['x0']>=78 and 0<line['top']-l['top']<=14]
     if prior:event_top=min(l['top'] for l in prior)
    events.append({'kind':'question','page':pi,'top':event_top,'line':li,'section':section,'sid':sid,'number':int(m[2]),'answer':m[1],'prefix':m.end()})
   elif '#REF!' in text and line['x0']<100:
    events.append({'kind':'broken','page':pi,'top':line['top'],'section':section,'sid':sid,'number':int(re.search(r'\d+',text)[0]) if re.search(r'\d+',text) else 0});issues.append({'section':section,'page':pi+1,'issue':'原檔含 #REF! 錯誤，保留原頁對照，不列入自動計分。'})
 doc=pdfium.PdfDocument(str(SOURCE/filename));rendered={};questions=[];review=[];folder=ROOT/'assets/specialty-banks'/key;folder.mkdir(parents=True,exist_ok=True)
 def render_band(pi,top,bottom,mask=None,name=None):
  page=pages[pi];top=max(0,top);bottom=min(page['height']-38,bottom)
  if bottom<=top:return None
  if pi not in rendered:rendered[pi]=doc[pi].render(scale=1.7).to_pil().convert('RGB')
  im=rendered[pi].crop((round(24*1.7),round(top*1.7),round((page['width']-16)*1.7),round(bottom*1.7)))
  if mask:
   chars=mask['chars'];start=next(i for i,c in enumerate(chars) if c['text']=='【');end=next(i for i in range(start,len(chars)) if chars[i]['text']=='】');selected=chars[start:end+1];box=((min(c['x0'] for c in selected)-25)*1.7,(min(c['top'] for c in selected)-top-1)*1.7,(max(c['x1'] for c in selected)-23)*1.7,(max(c['bottom'] for c in selected)-top+1)*1.7);ImageDraw.Draw(im).rectangle(box,fill='white')
  return im
 def save_images(parts,stem):
  paths=[]
  for i,part in enumerate(parts):
   name=f'{stem}-{i+1}.webp';part.save(folder/name,'WEBP',quality=88);paths.append(f'assets/specialty-banks/{key}/{name}')
  return paths
 for ei,event in enumerate(events):
  nxt=events[ei+1] if ei+1<len(events) else None
  if event['kind']=='section':
   if not event['written']:continue
   # Written-response sections remain complete source-page cards; reveal only after recall.
   endevent=next((e for e in events[ei+1:] if e['kind']=='section'),None);last=endevent['page'] if endevent else len(pages)-1;parts=[]
   for pi in range(event['page'],last+1):
    top=event['top']-2 if pi==event['page'] else 40;bottom=endevent['top']-3 if endevent and pi==endevent['page'] else pages[pi]['height']-40
    im=render_band(pi,top,bottom)
    if im:parts.append(im)
   review.append({'title':event['section'],'kind':'written','sourcePage':event['page']+1,'images':save_images(parts,f'written-{event["sid"]}'),'note':'先在紙上或筆記區完成原題，再展開原題與參考答案自行對照；不納入自動計分。'})
   continue
  if event['kind']=='broken':
   end=nxt['top']-3 if nxt and nxt['page']==event['page'] else pages[event['page']]['height']-40
   im=render_band(event['page'],event['top']-2,end)
   review.append({'title':event['section']+'・原檔公式錯誤','kind':'sourceIssue','prompt':'此題原檔顯示 #REF!，請向出題單位確認。','answer':'原檔未提供可辨識答案。','images':save_images([im],f'broken-{ei}') if im else [],'sourcePage':event['page']+1,'note':'原檔有缺漏，保留原題對照，不列入自動計分。'})
   continue
  pi0=event['page'];last=nxt['page'] if nxt else len(pages)-1;parts=[];texts=[];figures=[]
  for pi in range(pi0,last+1):
   page=pages[pi];top=event['top']-2 if pi==pi0 else 40;bottom=nxt['top']-3 if nxt and pi==nxt['page'] else page['height']-40
   if bottom<=top:continue
   lines=[l for l in page['lines'] if top<=l['top']<bottom and l['top']>38 and l['bottom']<page['height']-38]
   im=render_band(pi,top,bottom,page['lines'][event['line']] if pi==pi0 else None)
   if im:parts.append(im)
   for l in lines:
    line_text=l['text']
    if pi==pi0 and l is page['lines'][event['line']]:line_text=START.sub('',line_text,count=1)
    if not re.fullmatch(r'\d+',line_text.strip()):texts.append(line_text)
   for fig in page['images']:
    if fig['width']>=290 and abs(fig['width']-fig['height'])<2:continue
    center=(fig['top']+fig['bottom'])/2
    if top<=center<bottom:
     # Preserve actual embedded graphics at their native PDF location, excluding watermark.
     full=doc[pi].render(scale=2.5).to_pil().convert('RGB');crop=full.crop(tuple(round(v*2.5) for v in (fig['x0'],max(top,fig['top']),fig['x1'],min(bottom,fig['bottom']))));figures.append(crop)
  raw=CLEAN(' '.join(texts));text=START.sub('',raw,count=1).strip();typ='TF' if event['answer'] in 'ＯO〇○ＸXx' else 'MC';a=event['answer'] in 'ＯO〇○' if typ=='TF' else int(event['answer'])-1;stem=f'q-{ei:04}';paths=save_images(parts,stem)
  q={'type':typ,'q':text,'a':a,'image':paths[0],'sourceImages':paths,'sourceNumber':event['number'],'sourceSection':event['section'],'sourcePage':pi0+1}
  valid=True;reason=''
  if typ=='MC':
   matches=list(OPTION.finditer(text));nums=[int(m[1]) for m in matches]
   if nums!=list(range(1,len(nums)+1)) or not 2<=len(nums)<=4:
    valid=False;reason='選項序號或數量無法可靠解析，保留原題對照。'
   else:
    q['q']=text[:matches[0].start()].strip();q['o']=[CLEAN(text[m.end():matches[i+1].start() if i+1<len(matches) else len(text)]) for i,m in enumerate(matches)]
    if a>=len(q['o']):valid=False;reason='原檔標示答案不在可辨識選項範圍，保留原題對照。'
    if not figures and any(not any(c.isalnum() for c in o) and not re.search(r'[\u2190-\u27ff+\-]',o) for o in q['o']):valid=False;reason='原題含無法辨識的選項，保留原題對照。'
    if any(not o for o in q['o']):
     if figures:q['o']=[o or '圖示選項（請看附圖）' for o in q['o']]
     else:valid=False;reason='原題存在空白選項，保留原題對照。'
  if not q['q']:valid=False;reason='題幹無法可靠解析，保留原題對照。'
  if valid:
   if figures:q['diagrams']=save_images(figures,f'fig-{ei:04}')
   questions.append(q)
  else:
   # The answer-masked original is still available; reveal the source answer with the review button.
   review.append({'title':f"{event['section']}・原題 {event['number']}",'kind':'sourceIssue','prompt':text,'answer':('○ 正確' if a else '╳ 錯誤') if typ=='TF' else f'原檔標示第 {a+1} 選項','images':paths,'sourcePage':pi0+1,'note':reason});issues.append({'section':event['section'],'number':event['number'],'page':pi0+1,'issue':reason})
 # Audit source numbering without inventing missing source questions.
 for section_id in sorted({e['sid'] for e in events if e['kind']=='question'}):
  rows=[e for e in events if e['kind']=='question' and e['sid']==section_id];nums=[e['number'] for e in rows];missing=sorted(set(range(1,max(nums)+1))-set(nums));duplicates=[n for n,c in Counter(nums).items() if c>1]
  if missing or duplicates:issues.append({'section':rows[0]['section'],'sourceNumberGaps':missing,'sourceDuplicateNumbers':duplicates})
 assert len(questions)>0,(filename,'no graded questions')
 banks[key]={'title':title+'專科章','category':'specialty','source':filename,'sourceUrl':source['url'],'version':'114 年 11 月版','questions':questions,'review':review,'sourceIssues':issues}
 reports.append({'key':key,'title':title,'source':filename,'pages':len(pages),'sourceObjectiveQuestions':sum(e['kind']=='question' for e in events),'trueFalse':sum(q['type']=='TF' for q in questions),'multipleChoice':sum(q['type']=='MC' for q in questions),'reviewSections':sum(r['kind']=='written' for r in review),'reviewQuestions':sum(r['kind']=='sourceIssue' for r in review),'issues':issues})
 print('imported',title,len(questions),'review',len(review),'issues',len(issues),flush=True)
 (ROOT/'specialty-questions.js').write_text('// Generated by scripts/import_specialty_banks.py. Source answers are retained.\nObject.assign(questionBanks,'+json.dumps(banks,ensure_ascii=False,indent=2)+');\n',encoding='utf8')
 reports.sort(key=lambda r:r['source'])
 (ROOT/'scripts/specialty-import-report.json').write_text(json.dumps(reports,ensure_ascii=False,indent=2)+'\n',encoding='utf8')

# Prune only generated WebP files in these known bank directories after successful import.
referenced=set()
for bank in banks.values():
 for q in bank['questions']:
  referenced.update(q.get('sourceImages',[]));referenced.update(q.get('diagrams',[]))
  if q.get('image'):referenced.add(q['image'])
 for r in bank.get('review',[]):referenced.update(r.get('images',[]))
asset_root=(ROOT/'assets/specialty-banks').resolve()
removed=0
for key in banks:
 folder=asset_root/key
 assert folder.resolve().is_relative_to(asset_root)
 for path in folder.glob('*.webp'):
  if path.relative_to(ROOT).as_posix() not in referenced:
   path.unlink();removed+=1
print('pruned unused generated assets',removed,flush=True)
