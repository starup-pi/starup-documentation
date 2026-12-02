#!/usr/bin/env python3
"""Validate staged or committed StarUP Docs-as-Code (Python 3.10+, stdlib only)."""
import argparse,csv,hashlib,io,json,posixpath,re,subprocess,sys
from pathlib import Path
from urllib.parse import unquote,urlsplit
P='entrega-parte-2/docs-as-code/'
M='metadados/manifesto-sha256.csv'
FIELDS={'document_id','title','version','status','created_at','updated_at','authors','domain','tech_stack','compliance_standards','project_id','product_version','document_type','source_scope'}

def parse_header(text):
    # Strict YAML subset: JSON-quoted scalars/arrays and explicit author mapping sequence.
    if not text.startswith('---\n'):raise ValueError('frontmatter ausente')
    body=text.split('\n---\n',1)[0][4:];data={}; current=None
    for line in body.splitlines():
        if line=='authors:':
            if 'authors' in data:raise ValueError('campo duplicado')
            data['authors']=[];current=None;continue
        if line.startswith('  - name: '):
            current={'name':json.loads(line[len('  - name: '):])};data['authors'].append(current);continue
        if line.startswith('    role: ') and current is not None:
            current['role']=json.loads(line[len('    role: '):]);continue
        k,v=line.split(': ',1)
        if k in data:raise ValueError('campo duplicado '+k)
        data[k]=json.loads(v)
    if '\n---\n' not in text:raise ValueError('delimitador final ausente')
    if set(data)!=FIELDS:raise ValueError('campos divergentes '+str(set(data)^FIELDS))
    for key in FIELDS-{'authors','tech_stack','compliance_standards'}:
        if not isinstance(data[key],str) or not data[key].strip():raise ValueError('campo vazio '+key)
    if len(data['authors'])!=6 or any(set(a)!={'name','role'} or not all(isinstance(v,str) and v for v in a.values()) for a in data['authors']):raise ValueError('autoria inválida')
    if len(set(a['name'] for a in data['authors']))!=6:raise ValueError('autoria duplicada')
    if data['project_id']!='PI-05-STARUP' or data['product_version']!='2.0' or data['version']!='2.0.0':raise ValueError('versão/projeto divergente')
    if not re.fullmatch(r'DOC-PI-05-STARUP-(?:001|[A-F0-9]{12})',data['document_id']):raise ValueError('ID inválido')
    if data['status'] not in ['Em revisão','Aprovado','Produção']:raise ValueError('status inválido')
    for k in ('created_at','updated_at'):
        if not re.fullmatch(r'\d{4}-\d{2}-\d{2}',data[k]):raise ValueError('data inválida')
    for k in ('tech_stack','compliance_standards'):
        if not isinstance(data[k],list) or not data[k] or any(not isinstance(v,str) or not v for v in data[k]):raise ValueError('lista inválida '+k)
    return data

def run(mode):
    root=Path(subprocess.check_output(['git','rev-parse','--show-toplevel'],text=True).strip());
    def git(*a):return subprocess.check_output(['git','-C',str(root),*a])
    names=(git('ls-files','-z') if mode=='staged' else git('ls-tree','-r','--name-only','-z','HEAD')).decode().split('\0');names=set(names)-{''}
    def blob(p):return git('cat-file','blob',(':' if mode=='staged' else 'HEAD:')+p)
    def text(p):return blob(p).decode('utf-8')
    def obj(p):return json.loads(text(P+p))
    def table(p):return list(csv.DictReader(io.StringIO(text(P+p))))
    errors=[];ids={};links=0
    def check(cond,msg):
        if not cond:errors.append(msg)
    for p in sorted(names):
        if not p.endswith('.md'):continue
        try:
            s=text(p); d=parse_header(s); ident=d['document_id'];check(ident not in ids,'ID duplicado: '+ident);ids[ident]=p
            if p.startswith('entrega-parte-2/'):
                # Ignore fenced code; compare relative link target against tracked paths.
                s=re.sub(r'```.*?```','',s,flags=re.S)
                for l in re.findall(r'!?\[[^\]\n]*\]\(([^)\s]+)\)',s):
                    u=urlsplit(l)
                    if u.scheme or u.netloc or not u.path:continue
                    target=posixpath.normpath(posixpath.join(posixpath.dirname(p),unquote(u.path)));links+=1
                    check(target in names or any(n.startswith(target.rstrip('/')+'/') for n in names),f'Link inexistente: {p} -> {target}')
        except Exception as exc:errors.append(f'{p}: {exc}')
    check(ids.get('DOC-PI-05-STARUP-001')==P+'README.md','Especificação mestre sem ID esperado')
    try:
        c=obj('requisitos-rubrica.json');rs=c['requisitos'];criteria=c['criterios'];refs=obj('referencias.json');cases=table('casos-de-teste.csv');mx=table('rastreabilidade.csv');ops=table('api-catalogo.csv');rules=table('regras-de-negocio.csv')
        check(len(criteria)==10 and sum(x['peso'] for x in criteria)==100,'Pesos da rubrica divergentes')
        check(len(rs)==60 and len({r['id'] for r in rs})==60,'Quantidade/IDs dos requisitos')
        check({r['id'] for r in rs}=={r['id'] for r in mx} and len(mx)==60,'Matriz CSV divergente')
        check(len(cases)==60 and len({x['id'] for x in cases})==60 and {x['requisito'] for x in cases}=={r['id'] for r in rs},'Casos planejados divergentes')
        check(all(x['status']=='PLANEJADO' for x in cases),'Novo caso não pode ser marcado executado sem revisão de evidência')
        ci={x['id']:x for x in criteria};ti={x['id']:x for x in cases};ri={r['id'] for r in rs}
        for r in rs:
            check(r['criterio'] in ci and ci[r['criterio']]['peso']==r['peso_criterio'],'Critério/peso '+r['id'])
            check(r['caso'] in ti and ti[r['caso']]['requisito']==r['id'],'Caso órfão '+r['id'])
            check(r['referencia'] in names,'Módulo ausente '+r['id'])
            check(r['status'] in ['ATENDIDO_DOCUMENTAL','PARCIAL','NAO_COMPROVADO'],'Status inválido '+r['id'])
            check(bool(r['referencias_ids']) and all(k in refs for k in r['referencias_ids']),'Referência órfã '+r['id'])
        for k,v in refs.items():check(posixpath.normpath(v['path']) in names,'Referência ausente '+k)
        check(len([k for k in refs if k.startswith('EV-')])==37,'Total de evidências divergente')
        check(len(ops)==32 and len({(x['method'],x['path']) for x in ops})==32,'Catálogo API divergente')
        published=blob('entrega-parte-2/tecnica/openapi-publicado.yaml')
        check(hashlib.sha1(b'blob '+str(len(published)).encode()+b'\0'+published).hexdigest()=='7c8591ce0f4ad149f337501626f3bdd0d4b0db95','OpenAPI publicado diverge do commit auditado')
        check(len([n for n in names if re.fullmatch(r'docs/[0-9]{2}-[^/]+/README\.md',n)])==17,'Módulos incompletos')
        check('.github/workflows/validar-documentacao.yml' in names,'Workflow documental ausente')
        for r in rs:
            check(all(k in {o['id'] for o in ops} for k in r['api_ids']),'API órfã '+r['id'])
            check(all(k in {x['id'] for x in rules} for k in r['rule_ids']),'Regra órfã '+r['id'])
        for x in rules:check(x['rubrica'] in ri and x['caso'] in refs,'Regra sem vínculo '+x['id'])
        check(len(rules)==12 and len({x['id'] for x in rules})==12,'Regras duplicadas ou ausentes')
        recs=list(csv.DictReader(io.StringIO(text(M))));check(len(recs)==len(names)-1 and {x['arquivo'] for x in recs}==names-{M},'Manifesto não cobre os arquivos versionados')
        for r in recs:
            b=blob(r['arquivo']);check(len(b)==int(r['bytes']) and hashlib.sha256(b).hexdigest()==r['sha256'],'SHA-256 divergente '+r['arquivo'])
        check(not any('uso-academico-nao-publicar' in n or 'Execucao_dos_Testes_2.0_Organizado.docx' in n for n in names),'Arquivo restrito encontrado no Git')
    except Exception as exc:errors.append(str(exc))
    if errors:
        print('\n'.join(errors),file=sys.stderr);return 1
    print(f'VALIDACAO DOCUMENTAL APROVADA ({mode}): {len(ids)} Markdown com frontmatter unico; {len(rs)} requisitos; {len(cases)} casos planejados; {len(ops)} operacoes API; 37 evidencias indexadas; {links} links relativos novos; {len(recs)} hashes SHA-256; peso total 100%.')
    return 0
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--mode',choices=['staged','head'],default='staged');sys.exit(run(p.parse_args().mode))
