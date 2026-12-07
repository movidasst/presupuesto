from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
config = (ROOT / 'presupuesto-config.js').read_text(encoding='utf-8')
index = (ROOT / 'index.html').read_text(encoding='utf-8') + (ROOT / 'assets/empresas.js').read_text(encoding='utf-8') + (ROOT / 'assets/empresas.css').read_text(encoding='utf-8')
admin = (ROOT / 'admin.html').read_text(encoding='utf-8')
leads = (ROOT / 'presupuesto-leads.js').read_text(encoding='utf-8')


def grab(name):
    m = re.search(rf'\b{name}:\s*([0-9]+(?:\.[0-9]+)?)', config)
    assert m, f'No se encontró {name} en DEFAULT_CONFIG'
    return float(m.group(1))


t1, t2, t3 = int(grab('tier1_max')), int(grab('tier2_max')), int(grab('tier3_max'))
r1, r2, r3, r4 = grab('rate1'), grab('rate2'), grab('rate3'), grab('rate4')


def price(n):
    q1 = min(n, t1)
    q2 = max(0, min(n, t2) - t1)
    q3 = max(0, min(n, t3) - t2)
    q4 = max(0, n - t3)
    return q1*r1 + q2*r2 + q3*r3 + q4*r4


expected = {3:30, 11:110, 12:118, 49:414, 50:420, 99:714, 100:719, 200:1219, 1000:5219}
for n, total in expected.items():
    assert abs(price(n) - total) < 1e-9, f'Precio incorrecto para {n}: {price(n)} != {total}'

for n in range(1, 2000):
    assert price(n + 1) >= price(n), f'El precio acumulado disminuye en {n}->{n+1}'

assert abs((price(12)-price(11))-r2) < 1e-9
assert abs((price(50)-price(49))-r3) < 1e-9
assert abs((price(100)-price(99))-r4) < 1e-9

for section in ['inicio','planes','cursos','metodologia','contratar','empresa']:
    assert f'id="{section}"' in index, f'Falta sección: {section}'
for page in ['inicio','planes','cursos','metodologia','contratar','empresa']:
    assert f'data-page="{page}"' in index
assert '[data-page][hidden]{display:none!important}' in index
assert 'panel.hidden=panel.dataset.page!==page' in index
assert 'history.pushState' in index and 'event.preventDefault();navigate(route)' in index
assert 'location.hash="contratar"' not in index
assert 'request_type:"quote"' in index
assert 'presupuesto-propuesta-corporativa-segura' in index
assert '/assets/logo-horizontal-oficial.webp' in index
assert 'demo corporativo' not in index.lower() and 'demo gratuita' not in index.lower() and 'request_type:"demo"' not in index, 'La experiencia pública no debe ofrecer demo'
assert 'Cada medio de pago debe tener como máximo 150 caracteres' in admin, 'Admin no protege longitud de pagos'
assert 'paymentLineMax>150' in admin, 'Indicador PDF no controla líneas de pago'

for marker in [
    '0102-0236-1500-0033-6732',
    '0412-6372223',
    '176067584',
    'paypal.com/paypalme/movidasst'
]:
    assert marker in config, f'Falta medio de pago en fallback: {marker}'

assert 'request_id' in index and 'form_started_ms' in index and 'website' in index, 'Faltan controles básicos anti-duplicado/anti-bot'
assert (ROOT / 'integrations/apps-script-corporate-quote.gs').exists(), 'Falta módulo Apps Script versionado'
assert not (ROOT / '.github/scripts/connect_presupuesto_config.py').exists(), 'Quedó script temporal de parcheo'
assert not (ROOT / '.github/workflows/connect-presupuesto-config.yml').exists(), 'Quedó workflow temporal de parcheo'

print('OK: pricing, mobile, pagos, leads e integridad del proyecto validados.')

assert 'cursos online asincrónicos' in index
assert 'Coordinar curso sincrónico' in index
assert 'previa coordinación' in index

assert 'máximo de 15 días' in index
assert 'La Academia no ofrece formación presencial' in index

import json
master = (ROOT / 'catalogo-tematicas.js').read_text(encoding='utf-8').split('window.MOVIDA_CATALOG=',1)[1].strip().rstrip(';')
items = json.loads(master)
assert len(items) == 76
assert len({x['code'] for x in items}) == 76
assert len({x['familyCode'] for x in items}) == 7
assert all(x['ref'] and x['id'] is None for x in items)
assert 'familyFilter' in index and 'PAGE_SIZE=12' in index

assert all(x['objective'] and x['content'] and x['audience'] for x in items)
for page in ['planes','cursos','metodologia','rutas','contratar','empresa']:
    assert (ROOT / page / 'index.html').exists()
assert (ROOT / 'robots.txt').exists() and (ROOT / 'sitemap.xml').exists()

assert (ROOT / 'assets/og-empresas.png').exists() and (ROOT / 'assets/dossier-empresas.pdf').exists()
