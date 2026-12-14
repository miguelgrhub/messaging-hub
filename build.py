from pathlib import Path
import json,re,collections,sys
root=Path(__file__).parent
brands={'nexus':'NexusTours','royalton':'Royalton','ph':'Planet Hollywood','planet':'Planet Hollywood','westjet':'WestJet Vacations','swg':'Sunwing','ve':'Vacation Express','princess':'Princess','hype':'Hype','latam':'LATAM','luxe':'Luxe','prime':'Prime Travelers Club','vistasol':'Vistasol'}
order=['POSTBOOKING','POSTBOOKING_TBA','PREARRIVAL_20','PREARRIVAL_20_TBA','PREARRIVAL_10','PREARRIVAL_10_TBA','PREARRIVAL_7','PREARRIVAL_7_TBA','PREARRIVAL_3','PREARRIVAL_3_TBA','WELCOME','FOLLOWUP_1','FOLLOWUP_2','PICKUP_1','PICKUP_2']
items=[]; raws={}
for p in sorted((root/'templates').rglob('*.html')):
 flow,lang,name=p.relative_to(root/'templates').parts
 s=p.read_bytes().decode('utf-8',errors='replace'); stem=p.stem
 m=re.match(r'^(postbooking(?:_tba)?|prearrival_\d+(?:_tba)?|followup_\d+|welcome|pickup)_(.*)$',stem)
 prefix,tail=m.groups() if m else ('',stem)
 inferred=prefix.upper()
 if prefix=='pickup': inferred='PICKUP_2' if tail.endswith('_2') else 'PICKUP_1'; tail=re.sub(r'_2$','',tail)
 key=tail.split('_')[0].split('(')[0]; brand=brands.get(key,key)
 if re.search(r'(?:^|_)groups(?:_|$)',tail) and key in ('nexus','royalton','ph','planet'):
  brand={'nexus':'Nexus Groups','royalton':'Royalton Groups','ph':'Planet Groups','planet':'Planet Groups'}[key]
 variant=[]
 for pat,label in [('no_cards','Sin tarjetas'),('quebec','Québec'),('_ai','AI'),('_gnl','GNL'),('holafly_actualizado','Holafly actualizado')]:
  if pat in tail:variant.append(label)
 vars=sorted(set(re.findall(r'\{\{\s*([^{}]+?)\s*\}\}',s)))
 id=f't{len(items)+1:03d}'
 items.append(dict(id=id,flow=flow,lang='FR' if lang in ('FR','FRA') else 'EN' if lang=='ENG' else 'ES',sourceLang=lang,brand=brand,variant=' · '.join(variant) or 'Estándar',name=name,path=p.relative_to(root).as_posix(),variables=vars,bytes=p.stat().st_size,holafly='holafly' in s.lower(),mismatch=inferred!=flow,inferred=inferred))
 raws[id]=s
items.sort(key=lambda x:(order.index(x['flow']) if x['flow'] in order else 999,x['brand'],x['variant'],x['lang'],x['name']))
empty=[]
for p in sorted((root/'templates').glob('*/*')):
 if p.is_dir() and not list(p.glob('*.html')):empty.append('/'.join(p.relative_to(root/'templates').parts))
def js(obj):return json.dumps(obj,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c').replace('\u2028','\\u2028').replace('\u2029','\\u2029')
base=(root/'portal.template').read_text()
base=base.replace('/*__MANIFEST__*/',js(items)).replace('/*__EMPTY__*/',js(empty))
(root/'index.html').write_text(base.replace('/*__RAW__*/','null'))
if '--standalone' in sys.argv:
 (root.parent/'Portal_Mensajeria.html').write_text(base.replace('/*__RAW__*/',js(raws)))
print(len(items),len(set(i['brand'] for i in items)),collections.Counter(i['flow'] for i in items),sum(i['mismatch'] for i in items),len(empty))
