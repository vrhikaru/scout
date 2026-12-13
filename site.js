'use strict';
const STANDARD = 'https://drive.google.com/file/d/1Kd60PQYCt-lI2VNOYiHfY2qP8daRIQAI/view';
const CAMP = 'https://drive.google.com/drive/folders/1cqM9rTsXd48zTEl0ckkxOwmlL8FotpYx';
const FAMILIES = [
 {id:'scouts',name:'童軍・行義童軍',source:STANDARD,version:'總會 112.01.14 修正標準',levels:progressionLevels},
 {id:'beaver',name:'稚齡童軍',source:'https://drive.google.com/file/d/1KCLjCWMW2ihp9uFmunj8C9CDZvvBnCdi/view',version:'總會 106 年修正進程・以下為準備重點摘要',levels:[
  {id:'earth',name:'地球',intro:'年滿五歲、家長同意，經 3 至 6 個月完成進程，由團長或副團長評定。',items:['諾言與規律：背誦並說出意義','完成吼聲與敬禮，認識服務員及小隊伙伴','會唱狼寶寶歌、稚齡童軍歌','說出三種以上自我保護方法']},
  {id:'star',name:'星星',intro:'獲得地球章後，6 個月內完成星星級進程。',items:['獲地球章後，參加至少四次團集會','介紹家人，整理小隊器材並完成任務','日常生活自理與服裝整潔','重要電話、電話禮節，與伙伴共同創作']},
  {id:'moon',name:'月亮',intro:'獲得星星章後，繼續參與活動，於一年內完成進程。',items:['獲星星章後，參加至少六次團集會','介紹同學，參與團部及班級服務','整理家中物品、關心家人','正確使用遊戲器材、分辨交通工具','整理書包、正確握筆、主動打招呼']},
  {id:'sun',name:'太陽',intro:'獲得月亮章後，於一年內完成進程，並鼓勵銜接幼童軍。',items:['獲月亮章後，參加至少六次團集會','邀請伙伴聚會，參與團部與學校服務','簡述住家社區，遵守步行交通規則','與伙伴共同遊戲，注意正確姿勢','閱讀至少三本課外書，展現用餐禮儀']}
 ]},
 {id:'cubs',name:'幼童軍',source:'https://drive.google.com/file/d/1XBypDk6grPzDE8gjjtjvIhrN20qofSC3/view',version:'總會 110.02.21 修正進程・以下為準備重點摘要',levels:[
  {id:'antelope',name:'羚羊',intro:'年滿八歲、家長同意，至少參加四次團集會，完成評核與會籍登記後宣誓。',items:['說明諾言、規律與幼童軍禮節','認識級別、隊名、伙伴與團長','說出團部到家的路線或地址','至少四次團集會與叢林故事、舞劇活動','接受尊長引導、完成任務與幼童軍吼聲']},
  {id:'wolf',name:'狼',intro:'參與羚羊級幼童軍六個月以上，由團長、副團長與家長評核。',items:['國旗禮節與保管、辨識五國國旗','運動與規律身體活動','交通、防災、八方位與資源回收','清潔、洗手與健康生活習慣','服務、口訊傳遞與工具安全','平結、包裹與蝴蝶結','半年蒐集工作與閱讀分享']},
  {id:'deer',name:'鹿',intro:'參與狼級幼童軍六個月以上，由團長、副團長與家長評核。',items:['國旗摺疊與升降旗操作','平衡、跳繩與運動習慣','寄信、緊急求助、資訊搜尋與自然保育','衛生照護與空氣品質認識','社區服務、會場準備與帶領遊戲','工具安全、編織與手工藝','接繩結、稱人結與繩索保管','半年儲蓄計畫、叢林故事及時事閱讀']},
  {id:'leopard',name:'豹',intro:'參與鹿級幼童軍六個月以上，由團長、副團長與家長評核。完整項目與數值請查官方標準。',items:['國旗意義與演唱國歌、國旗歌','體能與規律運動','生活安全、緊急醫療位置、會議與生態常識','體溫脈搏、常見急症與急救包','交通指引、接待與服務工作','工具、日用品製作與標本資料','繩頭處理；其餘進程逐項對照官方全文']}
 ]},
 {id:'rovers',name:'羅浮童軍',source:'https://drive.google.com/file/d/1_CSGa_YQKOvmdFb34oO6fpazeBXevKUL/view',version:'總會文件內文 114.03.15 修正・以下為準備重點摘要',levels:[
  {id:'squire',name:'見習羅浮',intro:'年滿十七歲至二十六歲生日前可依資格加入。曾為高級童軍與新加入者的活動次數要求不同，請對照完整標準。',items:['參加群團活動及戶外活動','認識本群組織、職責與羅浮進程','依個人經歷補足童軍認識與禮節','以成年人的立場詮釋並實踐諾言規律']},
  {id:'warranted',name:'授銜羅浮',intro:'成為見習羅浮滿六個月以上，持續活動並完成八項主題要求，經審查、自省守靜與授銜儀式。',items:['童軍知能與虔敬聚會','社區服務累計三十六小時','戶外活動、不同營地兩夜以上與急救訓練','生活體驗與價值理念','公開展示個人興趣','人際研習與跨伙伴合作','認識至少三個國家或地區']},
  {id:'service',name:'服務羅浮',intro:'成為授銜羅浮滿十二個月以上，完成跨群活動、基本要求及自選主題專案，經正式審查。',items:['籌畫並執行至少兩次跨群活動','心靈發展及持續六個月以上運動','三營地六夜露營、三天兩夜探涉與野外急救','服務學習九十六小時以上及簽證','自選領導、保育或專業職能主題','提出專案計畫、成果與評量報告']}
 ]}
];
const summaries = {
 tenderfoot:['入團與基礎技能','至少 2 個月訓練'],second:['基礎野外生活','初級後至少 4 個月訓練'],first:['技能與小隊領導','中級後至少 5 個月訓練'],lion:['專科章與服務','高級後至少 6 個月訓練'],wall:['規劃、領導與實踐','獅級後至少 8 個月訓練'],flower:['領導與社會服務','長城級後至少 8 個月訓練']
};
const subjects=[['group','群體生活','♧'],['observation','觀察','◉'],['signals','訊號','⚑'],['firstAid','急救','＋'],['knots','結繩','∞'],['camping','露營','⌂'],['estimation','估測','↔'],['mapping','製圖','◇'],['information','資訊處理','⌘']];
const resourceData=[
 ['筆試原檔','專科章 114 年 11 月題庫','17 科原題，含填充、簡答及圖表參考','https://drive.google.com/drive/folders/1Yy7Jmadj31qIUj2HTsbygnVpBZq8CWG7'],
 ['官方標準','童軍諾言、規律、銘言','對照原文與練習用字','https://www.scout.org.tw/autopage/70/468'],
 ['術科工具','童軍摩斯密碼練習器','高級訊號・翻譯、學習、測驗與發報','https://vrhikaru.github.io/morse-practice/'],
 ['官方標準','各級童軍進程','童軍總會・階段與級別','https://www.scout.org.tw/autopage/70/471'],
 ['官方標準','進程合格標準總入口','童軍總會・各階段及專科章文件','https://www.scout.org.tw/autopage/70/466'],
 ['官方標準','童軍／行義童軍完整訓練進程','112 年修正・初級至國花級',STANDARD],
 ['官方標準','專科章合格標準','依各章完整標準準備','https://drive.google.com/file/d/1WYf3RxpacUBIe3jQFRWI4OW52V0oSx3a/view'],
 ['營隊文件','高級考驗營資料夾','臺北市・115 年第 2 次・歷屆參考',CAMP],
 ['營隊文件','考驗標準及方式','115 年第 2 次・內文梯次需向主辦確認','https://drive.google.com/file/d/1x2c3A5Zeh3JWCI-gPDQCVN127W9bRrkr/view'],
 ['行前作業','行前作業規定','115 年第 2 次・作業及繳交要求','https://drive.google.com/file/d/1l8BS2x-ZnTRKGjKFZH2i6RJA8wuFFmIy/view'],
 ['行前作業','露營計畫書','115 年第 2 次・表單參考','https://drive.google.com/file/d/1P-4KchvpPN7vuiH7J3GLPK8_Kg-XklPe/view'],
 ['行前作業','工程計畫書','115 年第 2 次・表單參考','https://drive.google.com/file/d/11pl8e5tS0iYX3YopyncqfZx8TzrKgS77/view'],
 ['行前作業','蠟葉標本製作簡介','115 年第 2 次・觀察作業參考','https://drive.google.com/file/d/14x_1_tBiCys0nEIDUAwnYa2SniZDXQYG/view'],
 ['行前作業','我的永備尺表單','115 年第 2 次・身體尺度記錄','https://drive.google.com/file/d/1FjhOz2GG9-bOFMaiyyZJA9JFbjU88UXJ/view'],
 ['術科評分','八人複式帳評分表','115 年第 2 次・搭帳收帳','https://drive.google.com/file/d/1K6f44EgaZEtXDVxE-yNpw5NARddlr32T/view'],
 ['術科評分','工字型旗竿評分表','115 年第 2 次・小隊合作','https://drive.google.com/file/d/11sOvL0A0cF8oLqmiSPl-czD-AJjLJN-l/view'],
 ['術科評分','包紮評分表','115 年第 2 次・請配合教練操作','https://drive.google.com/file/d/1d8Esn7PBCPftd85ENjBlq4iqzHt0ih29/view'],
 ['術科評分','心肺復甦術評分表','115 年第 2 次・請配合教練操作','https://drive.google.com/file/d/1-7iFmrmnMu4Q2zsy-NaZwSgvMW0mrmjy/view'],
 ['術科評分','擔架製作評分表','115 年第 2 次・請配合教練操作','https://drive.google.com/file/d/1xpEPEzZICFR_jGX4rh0n7tR1MtqUQOTL/view'],
 ['筆試原檔','高級筆試公布題庫','含運動題庫、諾規銘與格子紙','https://drive.google.com/drive/folders/1mXrR7kM4s23gLbi8jxyNVP42SGRuHWgY'],
 ['筆試原檔','運動題庫 PDF','原檔參考・尚未轉為互動題庫','https://drive.google.com/file/d/1K0r52hYRa1WT-tSXqxgiAGEijm5PxlzD/view']
];
let familyId='scouts', levelId='first', saved={};
try {const parsed=JSON.parse(localStorage.getItem('scout-preparation-v1')||'{}'); if(parsed && typeof parsed==='object' && !Array.isArray(parsed)) saved=parsed;} catch {document.getElementById('storage-notice').hidden=false;}
const $=id=>document.getElementById(id);
function element(tag, cls, text) {const e=document.createElement(tag); if(cls)e.className=cls;if(text!==undefined)e.textContent=text;return e;}
function external(url,text,cls='text-link'){const a=element('a',cls,text);a.href=url;a.target='_blank';a.rel='noopener';return a;}
function save(){try{localStorage.setItem('scout-preparation-v1',JSON.stringify(saved));}catch{$('storage-notice').hidden=false;}}
function current(){const family=FAMILIES.find(f=>f.id===familyId); return {family,level:family.levels.find(l=>l.id===levelId)};}
function sectionsOf(level){return level.sections || level.items.map((text,i)=>({id:String(i),title:text,text:'此為準備重點摘要，請開啟官方完整標準核對細項、數量與評核方式。'}));}
function progress(){const {family,level}=current();const sections=sectionsOf(level);const done=sections.filter(s=>saved[family.id+':'+level.id+':'+s.id]===true).length;$('progress-label').textContent=done+' / '+sections.length+' 項已準備';$('preparation-progress').value=done/sections.length*100;}
function renderJourney(){const {family,level}=current();
 $('family-tabs').replaceChildren(...FAMILIES.map(f=>{const b=element('button','',f.name);b.type='button';b.role='tab';b.setAttribute('aria-selected',f.id===familyId);b.onclick=()=>{familyId=f.id;levelId=f.id==='scouts'?'first':f.levels[0].id;renderJourney();};return b;}));
 $('level-tabs').replaceChildren(...family.levels.map(l=>{const b=element('button','',l.name);b.type='button';b.setAttribute('aria-pressed',l.id===levelId);b.onclick=()=>{levelId=l.id;renderJourney();};return b;}));
 $('level-kicker').textContent=family.version;$('level-title').textContent=level.name+(family.id==='scouts'?'童軍':'');
 $('level-intro').textContent=level.intro.replace(/\s*\n\s*/g,'');
 $('level-summary').replaceChildren(...(summaries[level.id]||['依官方進程準備','由團長／相關單位評核']).map(t=>element('span','',t)));
 $('standard-link').href=family.source;
 $('requirements').replaceChildren(...sectionsOf(level).map(section=>{const row=element('div','requirement'),label=element('label'),input=element('input');input.type='checkbox';const key=family.id+':'+level.id+':'+section.id;input.checked=saved[key]===true;input.onchange=()=>{saved[key]=input.checked;save();progress();};label.append(input,element('span','',section.title));const details=element('details'),summary=element('summary','',level.sections?'查看標準內容':'查看準備說明');details.append(summary,element('pre','',section.text));row.append(label,details);return row;}));
 const rec=$('recommended-practice');rec.replaceChildren();
 if(family.id==='scouts'&&levelId==='first'){$('practice-description').textContent='先從一科開始，練習高級考驗題庫。筆試之後，記得安排術科與行前作業。';const a=element('a','button','進入高級考驗準備 ↗');a.href='advanced.html';rec.append(a);}
 else if(family.id==='scouts'&&['lion','wall','flower'].includes(levelId)){$('practice-description').textContent='依級別整理專科章、服務與活動紀錄。站內有 17 科專科章題庫與原題對照，可依自己的進程選科複習。';const a=element('a','button','前往專科章練習 ↗');a.href='quiz.html#specialty';rec.append(a);}
 else {$('practice-description').textContent='這個級別目前提供進程準備重點與官方標準。先和小隊長或服務員安排適合的實作練習。';rec.append(external(family.source,'查閱這個階段的官方標準 ↗'));}
 const reference=element('a','text-link','查閱術科與行前作業 ↓');reference.href=(family.id==='scouts'&&levelId==='first')?'advanced.html#fieldwork':'#resources';rec.append(reference);if(family.id==='scouts'){const memory=element('a','text-link','諾規銘背誦與默寫 ↗');memory.href='recitation.html';rec.append(memory);}progress();
}
function subjectCard(id,name,icon) {const bank=questionBanks[id],a=element('a','subject-card');a.href='quiz.html?bank='+id;a.append(element('span','subject-icon',icon));const text=element('div');text.append(element('h3','',name),element('p','',bank.questions.length+' 題 · '+(bank.category==='specialty'?'專科章':'高級考驗')));a.append(text,element('span','','↗'));return a;}
$('subject-grid').replaceChildren(...subjects.map(([id,name,icon])=>subjectCard(id,name,icon)));
$('specialty-subject-grid').replaceChildren(...Object.entries(questionBanks).filter(([,bank])=>bank.category==='specialty').sort(([,a],[,b])=>a.source.localeCompare(b.source,'zh-Hant',{numeric:true})).map(([id,bank])=>subjectCard(id,bank.title.replace('專科章',''),'✧')));

function renderResources(category='全部'){$('resource-filters').replaceChildren(...['全部','官方標準','營隊文件','行前作業','術科評分','術科工具','筆試原檔'].map(c=>{const b=element('button','',c);b.type='button';b.setAttribute('aria-pressed',c===category);b.onclick=()=>renderResources(c);return b;}));$('resource-list').replaceChildren(...resourceData.filter(r=>category==='全部'||r[0]===category).map(([type,title,description,url])=>{const a=external(url,'','resource-row');a.append(element('span','file-label',type));const t=element('div');t.append(element('strong','',title),element('small','',description));a.append(t,element('span','arrow','↗'));return a;}));}
$('print-plan').onclick=()=>window.print();renderJourney();renderResources();
