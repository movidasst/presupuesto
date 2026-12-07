import { chromium } from 'playwright';
import assert from 'node:assert/strict';
const browser=await chromium.launch({headless:true});
try {
  for(const width of [390,1366]){
    const page=await browser.newPage({viewport:{width,height:844}});
    const errors=[];page.on('pageerror',e=>errors.push(e.message));
    await page.route('**/*',async route=>{
      const url=new URL(route.request().url());
      if(url.hostname==='127.0.0.1')return route.continue();
      if(url.hostname.endsWith('supabase.co')){
        let result={ok:true,ready:true};
        if(url.pathname.includes('presupuesto_config_publica'))result={config:{pricing:{min_participants:3,tier1_max:11,tier2_max:49,tier3_max:99,rate1:10,rate2:8,rate3:6,rate4:5,tier1_name:'Esencial',tier2_name:'Profesional',tier3_name:'Corporativo',tier4_name:'Enterprise'},course:{hours:4,enrollment_days:60,approval_percent:80,substitution_days:7},benefits:{base:[],standard:[],scale:[],mass:[]},commercial:{quote_validity_days:15}}};
        if(url.pathname.includes('presupuesto-catalogo'))result={ok:true,courses:[]};
        if(route.request().method()==='POST'&&url.pathname.includes('propuesta'))throw Error('No se permite una solicitud real en esta prueba');
        return route.fulfill({status:200,headers:{'access-control-allow-origin':'*','content-type':'application/json','access-control-allow-headers':'*','access-control-allow-methods':'GET,POST,OPTIONS'},body:JSON.stringify(result)});
      }
      return route.abort();
    });
    await page.goto('http://127.0.0.1:8000/cursos/');
    await page.waitForFunction(()=>document.querySelectorAll('#catalog article').length===12);
    await page.locator('#familyFilter').selectOption('SEG');
    await page.locator('#search').fill('LOTO');
    await page.waitForFunction(()=>document.querySelectorAll('#catalog article').length===1);
    await page.locator('#catalog article button').click();
    await page.locator('#catalogQuote').click();
    assert.equal(new URL(page.url()).pathname,'/contratar/');
    assert.equal(await page.locator('[data-page]:visible').count(),2);
    await page.locator('#participants').fill('100');
    await page.locator('#courses').fill('1');
    assert.equal(await page.locator('#total').innerText(),'$719.00');
    await page.locator('details').filter({has:page.locator('#mixedRows')}).locator('summary').click();
    await page.locator('#mixedRows input').first().fill('Ergonomía');
    await page.locator('#mixedRows input').nth(1).fill('100');
    await page.locator('#mixedAdd').click();
    await page.locator('#mixedRows input').nth(2).fill('LOTO');
    await page.locator('#mixedRows input').nth(3).fill('25');
    assert.equal(await page.locator('#mixedTotal').innerText(),'$941.00');
    await page.goto('http://127.0.0.1:8000/#rutas');
    await page.waitForFunction(()=>location.pathname==='/rutas/'&&document.querySelectorAll('#routesGrid article').length===5);
    await page.locator('#routesGrid article button').first().click();
    assert.equal(await page.locator('#courses').inputValue(),'4');
    assert.equal(await page.locator('#selected button').count(),4);
    await page.goto('http://127.0.0.1:8000/planes/');
    await page.waitForFunction(()=>document.querySelectorAll('#plans article').length===4);
    assert.equal(await page.locator('[data-page]:visible').count(),1);
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),true,'Desbordamiento horizontal');
    assert.deepEqual(errors,[]);
    console.log('OK viewport',width);
    await page.close();
  }
}finally{await browser.close()}
