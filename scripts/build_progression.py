from pathlib import Path
import re,json
s=Path('reference/scout-progression-112.txt').read_text(encoding='utf8')
heads=list(re.finditer(r'[壹貳參肆伍陸]、(?:初級|中級|高級|獅級|長城級|國花級)童軍[：:]?',s))
levels=[]
for i,m in enumerate(heads):
 text=s[m.end():heads[i+1].start() if i+1<len(heads) else len(s)].strip(); name=re.search(r'、(.+?)童軍',m[0])[1]
 blocks=re.split(r'(?m)(?=^[一二三四五六七八九十]+、)',text)
 sections=[]
 for c in blocks[1:]:
  c=c.strip(); lines=c.splitlines()
  if '童軍技能方面' in lines[0]:
   skills=re.split(r'(?=\([一二三四五六七八九十]+\))', '\n'.join(lines[1:]))
   for skill in skills:
    if not skill.strip(): continue
    sl=skill.strip().splitlines(); sections.append({'id':str(len(sections)),'title':sl[0],'text':'\n'.join(sl[1:])})
  else:
   title=lines[0]; body='\n'.join(lines[1:])
   if len(title)>42: body=c; title=title[:40]+'…'
   sections.append({'id':str(len(sections)),'title':title,'text':body or c})
 levels.append({'id':['tenderfoot','second','first','lion','wall','flower'][i],'name':name,'intro':blocks[0].strip(),'sections':sections})
Path('progression-data.js').write_text('const progressionLevels = '+json.dumps(levels,ensure_ascii=False,indent=2)+';\n',encoding='utf8')
