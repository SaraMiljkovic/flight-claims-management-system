import re, sys, pathlib, yaml
from jsonschema import Draft7Validator, FormatChecker
p=pathlib.Path(sys.argv[1]); d=yaml.safe_load(p.read_text()); issues=[]; ops=set(); nreq=nresp=0
assert d['openapi'].startswith('3.0.') and d['info']['title'] and d['info']['version'] and d['paths']
def checkrefs(x):
 if isinstance(x,dict):
  if '$ref' in x:
   v=d
   try:
    for key in x['$ref'][2:].split('/'):v=v[key]
   except Exception: issues.append('Missing '+x['$ref'])
  for v in x.values():checkrefs(v)
 elif isinstance(x,list):
  for v in x:checkrefs(v)
checkrefs(d)
def resolve(x):
 if isinstance(x,dict):
  if '$ref' in x:
   v=d
   for key in x['$ref'][2:].split('/'):v=v[key]
   return resolve(v)
  y={k:resolve(v) for k,v in x.items() if k not in ('nullable','discriminator','writeOnly')}
  if x.get('nullable'):
   return {'anyOf':[y,{'type':'null'}]}
  return y
 if isinstance(x,list):return [resolve(v) for v in x]
 return x
def check_example(op,where,mt):
 examples = [mt['example']] if 'example' in mt else [x['value'] for x in mt.get('examples',{}).values()]
 if not examples:issues.append(f'{op} {where}: missing example');return
 sc=resolve(mt['schema'])
 for example in examples:
  for er in Draft7Validator(sc,format_checker=FormatChecker()).iter_errors(example): issues.append(f'{op} {where}: {er.message}')
for path,item in d['paths'].items():
 for method,op in item.items():
  name=op['operationId']; assert name not in ops;ops.add(name)
  expected=set(re.findall(r'\{(\w+)\}',path)); got={q['name'] for q in op.get('parameters',[]) if q['in']=='path' and q.get('required')}
  if expected!=got:issues.append(f'{name} path params mismatch')
  for sec in op.get('security', []):
   for s in sec:
    if s not in d.get('components', {}).get('securitySchemes', {}):issues.append(f'{name}: unknown security')
  if 'requestBody' in op:
   nreq+=1;check_example(name,'request',op['requestBody']['content']['application/json'])
  if not any(str(code).startswith('2') for code in op['responses']):issues.append(f'{name} no successful response')
  for code,r in op['responses'].items():
   media=r.get('content', {}).get('application/json')
   if media is not None:
    nresp+=1; check_example(name,code,media)
print(f'Operations: {len(ops)}; request examples: {nreq}; response examples: {nresp}; issues: {len(issues)}')
for x in issues: print(x)
sys.exit(bool(issues))
