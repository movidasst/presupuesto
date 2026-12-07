from pathlib import Path
import json, re, urllib.request, urllib.error
from pypdf import PdfReader
ROOT=Path(__file__).resolve().parents[1]
base="https://lfdmbkzghnwvsapxypvt.supabase.co"
origin="https://empresas.movidasst.com"
source=(ROOT/'presupuesto-config.js').read_text(encoding='utf-8')
key=re.search(r"const SUPABASE_KEY = '([^']+)'",source).group(1)
def call(path, payload=None, extra=None):
    data=None if payload is None else json.dumps(payload).encode()
    headers={"Origin":origin,"Accept":"application/json"}
    if data is not None: headers["Content-Type"]="application/json"
    headers.update(extra or {})
    req=urllib.request.Request(base+path,data=data,headers=headers)
    with urllib.request.urlopen(req,timeout=60) as r:
        return r.read(),r.headers
raw,_=call('/rest/v1/rpc/presupuesto_config_publica',{},{"apikey":key})
cfg=json.loads(raw)['config']
assert cfg['course']['enrollment_days']==60
p=cfg['pricing']
assert [p['rate1'],p['rate2'],p['rate3'],p['rate4']]==[10,8,6,5]
print('OK configuración comercial real (RPC anónima)')
raw,_=call('/functions/v1/presupuesto-catalogo-corporativo')
catalog=json.loads(raw)
assert catalog.get('ok') is True
print('Catálogo Moodle:',len(catalog.get('courses',[])),'registros; fallback:',bool(catalog.get('fallback')))
raw,_=call('/functions/v1/presupuesto-propuesta-corporativa-segura')
readiness=json.loads(raw)
assert readiness.get('ok') is True
print('Disponibilidad Apps Script:',readiness.get('ready') is True)
raw,headers=call('/functions/v1/empresa-propuesta-mixta',{'lines':[{'name':'Ergonomía','participants':100},{'name':'LOTO','participants':25}]})
assert raw.startswith(b'%PDF-') and 'application/pdf' in headers.get('Content-Type','')
pdf=Path('/tmp/empresa-estimacion-verificada.pdf');pdf.write_bytes(raw)
text=' '.join(page.extract_text() or '' for page in PdfReader(pdf).pages)
assert '941.00' in text and '719.00' in text and '222.00' in text
assert 'Ergonomía' in text and 'LOTO' in text
print('OK PDF mixto real, 100 + 25 plazas-curso, USD 941.00; no correo ni registro comercial.')
try:
    call('/functions/v1/empresa-propuesta-mixta',{'lines':[{'name':'Inválida','participants':1}]})
    raise AssertionError('Se aceptó cantidad fuera de límites')
except urllib.error.HTTPError as e:
    assert e.code==400
print('OK rechazo de cantidad inválida')
try:
    call('/functions/v1/tablero-empresa',{'action':'dashboard','empresa_id':'00000000-0000-0000-0000-000000000000'},{"Origin":"https://tablero.movidasst.com"})
    raise AssertionError('Se aceptó consulta sin autenticación')
except urllib.error.HTTPError as e:
    assert e.code in (401,403)
print('OK tablero rechaza petición sin sesión')
