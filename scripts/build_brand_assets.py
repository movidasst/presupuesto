from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
import textwrap
ROOT=Path(__file__).resolve().parents[1]
A=ROOT/'assets'
A.mkdir(exist_ok=True)
logo=Image.open(A/'logo-horizontal-oficial.webp').convert('RGBA')
NAVY='#00205b'; TEAL='#007b85'; GREEN='#70ad47'; GOLD='#ffb600'; INK='#162438'; MUTED='#526477'; BG='#f8fafc'
def font(n,bold=False):
    p='/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if bold else '')+'.ttf'
    return ImageFont.truetype(p,n)
im=Image.new('RGB',(1200,630),NAVY); d=ImageDraw.Draw(im)
d.rectangle((0,0,1200,132),fill='white')
l=logo.copy(); l.thumbnail((345,100)); im.paste(l,(56,16+(100-l.height)//2),l)
d.text((430,53),'EMPRESAS',font=font(29,True),fill=NAVY)
d.rectangle((56,157,151,163),fill=GOLD)
for y,line in [(188,'Formación empresarial'),(249,'en SST basada en riesgos')]:
    d.text((56,y),line,font=font(41,True),fill='white')
d.text((58,325),'Requisitos legales · IPERC · DNF',font=font(22),fill='#b4e5e4')
d.rounded_rectangle((840,180,1144,406),radius=22,fill='#f8fafc')
d.rounded_rectangle((858,199,1126,386),radius=12,fill='#e7f1f2')
d.text((880,217),'SEGUIMIENTO',font=font(19,True),fill=NAVY)
for i,(label,n) in enumerate([('Avance',75),('Evaluación',92),('Formación',65)]):
    yy=260+i*39;d.text((881,yy),label,font=font(13),fill=INK)
    d.rounded_rectangle((986,yy+4,1108,yy+16),radius=5,fill='#d5e2e7')
    d.rounded_rectangle((986,yy+4,986+int(122*n/100),yy+16),radius=5,fill=TEAL)
d.rectangle((951,406,1034,427),fill='#dce6eb');d.rounded_rectangle((907,428,1078,437),radius=5,fill='#dce6eb')
d.line((56,460,1144,460),fill='#5e789e',width=1)
for x,v,label in [(58,'76','temáticas'),(320,'15 días','preparación máxima*'),(640,'60 días','acceso asincrónico'),(932,'100%','online')]:
    d.text((x,480),v,font=font(34,True),fill='#a4e9e6');d.text((x,526),label,font=font(15),fill='white')
d.text((58,586),'empresas.movidasst.com',font=font(20,True),fill='white')
d.text((555,592),'*Desde alcance confirmado e información recibida.',font=font(13),fill='#dce6eb')
im.save(A/'og-empresas.png',optimize=True)
# Dossier breve: diseño propio, cifras comerciales vigentes y límites del servicio.
c=canvas.Canvas(str(A/'dossier-empresas.pdf'),pagesize=A4)
W,H=A4
c.setTitle('Movida SST+ Empresas | Dossier corporativo')
c.setAuthor('La Movida de SST+')
def txt(x,y,s,size=11,bold=False,color=INK):
    c.setFillColor(HexColor(color));c.setFont('Helvetica-Bold' if bold else 'Helvetica',size);c.drawString(x,y,s)
def wrap(x,y,s,width=84,size=11,color=INK):
    for line in textwrap.wrap(s,width):
        txt(x,y,line,size,False,color);y-=16
    return y
def header(page):
    c.setFillColor(HexColor(BG));c.rect(0,0,W,H,fill=1,stroke=0)
    c.setFillColor(HexColor('#ffffff'));c.rect(0,H-99,W,99,fill=1,stroke=0)
    ratio=logo.width/logo.height
    ww=min(210,66*ratio);hh=ww/ratio
    c.drawImage(ImageReader(logo),40,H-82,ww,hh,mask='auto')
    txt(300,H-57,'EMPRESAS',18,True,NAVY)
    c.setFillColor(HexColor(TEAL));c.rect(0,H-103,W,4,fill=1,stroke=0)
    txt(40,30,'empresas.movidasst.com  |  info@movidasst.com',9,False,MUTED)
    txt(W-64,30,str(page),9,True,MUTED)
def title(y,s):txt(40,y,s,20,True,NAVY)
header(1)
title(705,'Formación empresarial basada en riesgos')
y=wrap(40,680,'Capacitación online en Seguridad y Salud en el Trabajo, alineada con las necesidades de cada empresa, la IPERC y los requisitos legales aplicables.',81,11)
for i,(v,label) in enumerate([('76','temáticas'),('15 días','preparación máxima'),('60 días','acceso asincrónico')]):
    x=40+i*174;c.setFillColor(HexColor('#ffffff'));c.roundRect(x,574,163,66,10,fill=1,stroke=0);txt(x+12,608,v,21,True,TEAL);txt(x+12,587,label,10,False,MUTED)
title(540,'Qué incluye nuestra formación')
y=515
for line in ['Aprendizaje activo: contenidos, casos, actividades y recursos.','Evaluaciones aprobatorias y certificados para quienes aprueben.','Seguimiento del avance y resultados en un tablero empresarial.','Adecuación de contenidos según DNF, IPERC y competencias.','Oferta exclusivamente online; clases en vivo previa coordinación.']:
    txt(40,y,'•',12,True,TEAL);y=wrap(56,y,line,77);y-=6
title(y-6,'Familias formativas')
y-=32
for name in ['Formación transversal y normativa','Seguridad operacional','Higiene ocupacional','Ergonomía','Factores psicosociales y promoción de la salud','Emergencias y gestión de riesgos','Gestión especializada en SST']:
    txt(42,y,'• '+name,11,False,INK);y-=19
c.showPage()
header(2);title(705,'Planes y condiciones comerciales')
y=677
for line in ['Esencial: 3–11 participantes, USD 10 por plaza del tramo y curso.','Profesional: 12–49, USD 8 por plaza adicional.','Corporativo: 50–99, USD 6 por plaza adicional.','Enterprise: 100+, USD 5 por plaza adicional.']:
    y=wrap(40,y,line,83);y-=5
y=wrap(40,y-8,'Tarifas acumulativas, no planas. Ejemplo: 100 participantes en un curso = USD 719. Valores referenciales; la propuesta formal define impuestos, alcance y condiciones.',81,10)
title(y-18,'Proceso de contratación');y-=45
for n,line in enumerate(['Validación inicial de necesidades y selección de temáticas.','Confirmación comercial y pago.','DNF y adecuación en máximo 15 días desde alcance confirmado e información recibida.','Activación: 60 días de acceso a los cursos asincrónicos.','Evaluación (80% referencial), certificación y seguimiento empresarial.'],1):
    txt(40,y,str(n).zfill(2),11,True,TEAL);y=wrap(65,y,line,76,10);y-=8
title(y-12,'Alcance técnico');y-=38
y=wrap(40,y,'La formación online no sustituye prácticas, inducciones específicas ni verificaciones de competencia que correspondan a la empresa. Los cursos sincrónicos se coordinan y cotizan por separado. No ofrecemos formación presencial.',82,10)
txt(40,y-23,'De la Reacción a la Prevención',12,True,TEAL)
c.showPage();c.save()
print('Generados og-empresas.png y dossier-empresas.pdf')
