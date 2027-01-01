import tiktoken,json,hashlib
enc=tiktoken.get_encoding('o200k_base')
def dump(v):return json.dumps(v,ensure_ascii=False,sort_keys=True)
def n(v):return len(enc.encode_ordinary(v if isinstance(v,str) else dump(v)))
seen=set()
with open('meta','w') as f:
 for x in json.load(open('raw')):
  c=x['contents']
  h=hashlib.sha256(dump(c).encode()).hexdigest()
  if h in seen:continue
  seen.add(h)
  a=[v['action'] for g in c for v in g if v.get('action') is not None]
  o=[v['content'] for g in c for v in g if v['role']=='environment']
  assert int(x['label']) in (0,1)
  print(json.dumps([h,sum(map(n,a+o)),len(a),int(x['label']),n(c)]),file=f)
