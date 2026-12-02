#!/usr/bin/env python3
"""Sondagem pública somente leitura; não cria contas, não grava dados nem armazena corpos/tokens."""
import argparse, datetime, json, pathlib, time, urllib.request, urllib.error, concurrent.futures
FRONT='https://staruppi.vercel.app'; BACK='https://starup-backend.onrender.com'
CHECKS=[('PUB-01',FRONT+'/', 'html'),('PUB-02',FRONT+'/manifest.json','manifest'),('PUB-03',FRONT+'/service-worker.js','js'),('PUB-04',FRONT+'/privacy.html','html'),('PUB-05',BACK+'/api/v1/auth/csrf/','csrf'),('PUB-06',BACK+'/api/v1/feed/','list'),('PUB-07',BACK+'/api/v1/categories/','list'),('PUB-08',BACK+'/api/v1/matchmaking/traction-showcase/','list'),('PUB-09',BACK+'/api/v1/me/','protected'),('PUB-10',BACK+'/api/v1/matchmaking/recommended-demands/','protected')]
def probe(entry):
 ident,url,kind=entry; start=time.monotonic();result={'id':ident,'url':url,'expected':'401 ou 403' if kind=='protected' else '200 e tipo de conteúdo esperado'}
 try:
  with urllib.request.urlopen(urllib.request.Request(url,headers={'Accept':'application/json' if kind in {'list','csrf','protected','manifest'} else '*/*','User-Agent':'StarUP-QA-public-readonly/2.0'}),timeout=45) as r:
   result.update(http=r.status,content_type=r.headers.get('Content-Type',''),final_url=r.geturl().split('?')[0]); data=r.read(2_000_001);ctype=result['content_type'].lower();ok=False
   if kind=='html':ok='text/html' in ctype and b'<html' in data.lower()
   elif kind=='js':ok='javascript' in ctype or 'ecmascript' in ctype
   elif kind in {'csrf','list','manifest'}:
    try:
     obj=json.loads(data)
     if kind=='csrf':ok=isinstance(obj,dict) and isinstance(obj.get('csrf_token'),str) and bool(obj.get('policy_version'))
     elif kind=='manifest':ok=isinstance(obj,dict) and bool(obj.get('start_url')) and bool(obj.get('icons'))
     else:ok=isinstance(obj,list) or isinstance(obj,dict) and isinstance(obj.get('results'),list)
    except (ValueError,TypeError):pass
   result['result']='PASSOU' if r.status==200 and ok else 'DIVERGENTE'
 except urllib.error.HTTPError as e:
  result.update(http=e.code,result='PASSOU' if kind=='protected' and e.code in (401,403) else 'DIVERGENTE')
 except Exception as e:result.update(result='BLOQUEADO',error_type=type(e).__name__)
 result['elapsed_ms']=round((time.monotonic()-start)*1000);return result
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--out',default='resultados-publicacao.json');a=parser.parse_args()
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:results=list(pool.map(probe,CHECKS))
 report={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'GET público, sem autenticação ou persistência; não valida fluxos completos. Não são gravados tokens, cookies, corpos ou dados de usuários.','results':results}
 pathlib.Path(a.out).write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(json.dumps(report,ensure_ascii=False,indent=2));raise SystemExit(0 if all(r['result']=='PASSOU' for r in results) else 1)
