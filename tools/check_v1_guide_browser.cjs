/* Verify the offline reading artifact in a fresh, headless Edge session. */
const {chromium}=require('C:/Users/kyle/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const root=path.resolve(__dirname,'../docs/site/model-explained');
const digest=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
(async()=>{
 const browser=await chromium.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',headless:true});
 try{
  const page=await browser.newPage({viewport:{width:1480,height:1080}}),errors=[],external=[];
  page.on('pageerror',e=>errors.push(e.message));page.on('request',r=>{if(/^https?:/.test(r.url()))external.push(r.url())});
  await page.goto('file:///'+path.join(root,'v1.html').replaceAll('\\','/'));
  await page.addStyleTag({content:'html{scroll-behavior:auto!important}'});
  const data=JSON.parse(await page.locator('#v1-data').textContent());
  assert.equal(await page.locator('.module').count(),10);assert.equal(await page.locator('.chapter').count(),9);assert.equal(await page.locator('#parameter-table tbody tr').count(),78);
  assert.equal(data.total_windows,60);assert.equal(data.common_windows,55);assert.equal(data.failed_m4.length,5);assert.deepEqual(data.source_drift_from_test,[]);
  assert.equal(data.registry.parameters.filter(x=>x.calibrated).length,0);
  const broken=await page.evaluate(()=>[...document.querySelectorAll('a[href^="#"]')].map(a=>a.getAttribute('href')).filter(h=>h.length>1&&!document.getElementById(h.slice(1))));assert.deepEqual(broken,[]);
  const links=await page.locator('a[href^="data/"]').evaluateAll(as=>as.map(a=>a.getAttribute('href')));for(const link of links)assert.ok(fs.existsSync(path.resolve(root,link)),link);
  for(const source of data.source_files){assert.equal(digest(path.join(root,source.frozen)),source.sha256);assert.equal(digest(path.resolve(root,'../../..',source.source)),source.sha256);assert.ok(fs.existsSync(path.join(root,source.view)))}
  for(const m of ['temperature_c','relative_humidity_pct','co2_ppm'])for(const h of ['15min','30min','60min','120min']){
   await page.locator('#result-metric').selectOption(m);await page.locator('#result-horizon').selectOption(h);
   const values=await page.locator('#result-chart .bar-row b').allTextContents();const precision=m==='co2_ppm'?2:3;
   assert.ok(values[0].startsWith(data.baseline[h][m].toFixed(precision)));assert.ok(values[1].startsWith(data.persistence[h][m].toFixed(precision)));
  }
  assert.ok(data.baseline['120min'].relative_humidity_pct>data.persistence['120min'].relative_humidity_pct);
  assert.ok(data.baseline['120min'].co2_ppm>data.persistence['120min'].co2_ppm);
  await page.locator('#parameter-search').fill('不存在的参数测试');assert.equal(await page.locator('#parameter-table tbody tr:not([hidden])').count(),0);assert.equal(await page.locator('#parameter-empty').isVisible(),true);
  await page.locator('#parameter-search').fill('thermal_capacity_j_m2_k');assert.equal(await page.locator('#parameter-table tbody tr:not([hidden])').count(),1);
  await page.evaluate(()=>window.dispatchEvent(new Event('beforeprint')));assert.equal(await page.locator('#parameter-table tbody tr:not([hidden])').count(),78);
  await page.evaluate(()=>window.dispatchEvent(new Event('afterprint')));assert.equal(await page.locator('#parameter-table tbody tr:not([hidden])').count(),1);
  await page.locator('#parameter-search').fill('');
  assert.equal(await page.locator('#lab-par').textContent(),'336.5');assert.equal(await page.locator('#lab-heat').textContent(),'101.5');assert.equal(await page.locator('#lab-ledheat').textContent(),'35.0');
  await page.locator('#lab-led').fill('100');assert.equal(await page.locator('#lab-ledheat').textContent(),'70.0');
  await page.locator('#lab-sun').fill('0');assert.equal(await page.locator('#lab-par').textContent(),'180.0');assert.equal(await page.locator('#lab-heat').textContent(),'0.0');
  await page.locator('#lab-sun').fill('400');await page.locator('#lab-led').fill('50');
  fs.mkdirSync(path.join(root,'previews'),{recursive:true});
  await page.evaluate(()=>{document.activeElement.blur();window.scrollTo(0,0)});await page.screenshot({path:path.join(root,'previews/v1-desktop.png')});
  await page.evaluate(()=>document.getElementById('results').scrollIntoView({block:'start'}));await page.screenshot({path:path.join(root,'previews/v1-results.png')});
  await page.evaluate(()=>document.getElementById('light').scrollIntoView({block:'start'}));await page.screenshot({path:path.join(root,'previews/v1-formulas.png')});
  const widths=[];
  for(const width of [390,320]){
   await page.setViewportSize({width,height:844});
   for(const id of ['#top','#structure','#heat','#light','#results','#variation','#parameters','#sources']){
    if(id==='#top')await page.evaluate(()=>window.scrollTo(0,0));else await page.locator(id).scrollIntoViewIfNeeded();const sizes=await page.evaluate(()=>({viewport:innerWidth,scroll:document.documentElement.scrollWidth}));assert.ok(sizes.scroll<=sizes.viewport+1,JSON.stringify({width,id,...sizes}));
   }widths.push(width);
  }
  await page.setViewportSize({width:390,height:844});await page.evaluate(()=>window.scrollTo(0,0));await page.screenshot({path:path.join(root,'previews/v1-mobile.png')});
  await page.locator('#menu-button').click();assert.equal(await page.locator('#menu-button').getAttribute('aria-expanded'),'true');await page.locator('#reader-nav a[href="#results"]').click();assert.equal(await page.locator('#menu-button').getAttribute('aria-expanded'),'false');
  const evidence=data.source_files.find(x=>x.source==='greenhouse_digital_twin/climate/physics.py');await page.goto('file:///'+path.join(root,evidence.view).replaceAll('\\','/'));assert.ok((await page.locator('h1').textContent()).includes('physics.py'));
  const nojs=await browser.newContext({javaScriptEnabled:false,viewport:{width:1280,height:900}}),staticPage=await nojs.newPage();await staticPage.goto('file:///'+path.join(root,'v1.html').replaceAll('\\','/'));assert.equal(await staticPage.locator('.module').count(),10);assert.equal(await staticPage.locator('#parameter-table tbody tr').count(),78);assert.ok((await staticPage.locator('#results').textContent()).includes('171.50'));await nojs.close();
  assert.deepEqual(errors,[]);assert.deepEqual(external,[]);
  const report={passed:true,checked_at_utc:new Date().toISOString(),method:'fresh headless Edge, direct file URL, no external requests; JS disabled fallback checked',html_sha256:digest(path.join(root,'v1.html')),chapters:9,modules:10,parameters:78,formula_blocks:await (async()=>{const html=fs.readFileSync(path.join(root,'v1.html'),'utf8');return (html.match(/class="equation"/g)||[]).length})(),metric_horizon_combinations:12,source_files:data.source_files.length,all_local_links_resolve:true,source_hashes_match:true,widths,failed_windows_preserved:5,errors,external_requests:external};
  fs.writeFileSync(path.join(root,'v1-validation.json'),JSON.stringify(report,null,2));console.log(JSON.stringify(report));
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
