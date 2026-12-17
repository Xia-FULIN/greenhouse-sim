/* Isolated headless checks for the non-specialist progress/results edition. */
const {chromium}=require('C:/Users/kyle/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs=require('node:fs'),path=require('node:path'),http=require('node:http'),assert=require('node:assert/strict'),crypto=require('node:crypto');
(async()=>{
 const root=path.resolve(__dirname,'../docs/site/model-explained'),html=fs.readFileSync(path.join(root,'progress.html'));
 const server=http.createServer((req,res)=>{let name=decodeURIComponent(new URL(req.url,'http://localhost').pathname).slice(1),file=path.resolve(root,name||'progress.html');if(!file.startsWith(root+path.sep)||!fs.existsSync(file)||!fs.statSync(file).isFile()){res.writeHead(404);res.end();return}res.writeHead(200,{'Content-Type':file.endsWith('.html')?'text/html; charset=utf-8':'text/plain; charset=utf-8'});res.end(fs.readFileSync(file))});
 await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
 const browser=await chromium.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',headless:true});
 try{
  const page=await browser.newPage({viewport:{width:1440,height:1000}}),errors=[];page.on('pageerror',e=>errors.push(e.message));
  await page.goto('http://127.0.0.1:'+server.address().port+'/progress.html');
  assert.equal(await page.locator('.module-group').count(),12);assert.equal(await page.locator('.stage-row > div').count(),48);
  const data=JSON.parse(await page.locator('#progress-data').textContent());assert.equal(new Set(data.module_coverage).size,32);
  assert.equal(data.comparison.completed.M4,55);assert.equal(data.comparison.all_windows,60);assert.equal(data.gate.ready,false);
  for(const source of data.source_files){const bytes=fs.readFileSync(path.join(root,source.frozen));assert.equal(crypto.createHash('sha256').update(bytes).digest('hex'),source.sha256)}
  const broken=await page.evaluate(()=>[...document.querySelectorAll('a[href^="#"]')].map(a=>a.getAttribute('href')).filter(x=>x.length>1&&!document.getElementById(x.slice(1))));assert.deepEqual(broken,[]);
  const links=await page.locator('a[href^="data/"]').evaluateAll(as=>as.map(a=>a.getAttribute('href')));for(const href of links)assert.ok(fs.existsSync(path.join(root,href)));
  for(const metric of ['temperature_c','relative_humidity_pct','co2_ppm'])for(const horizon of ['15min','30min','60min','120min']){
   await page.locator('#compare-metric').selectOption(metric);await page.locator('#compare-horizon').selectOption(horizon);
   const rows=await page.locator('#comparison-chart .bar-row strong').allTextContents();assert.equal(rows.length,5);
   Object.keys(data.comparison.labels).forEach((m,i)=>assert.ok(rows[i].startsWith(data.comparison.metrics[m][horizon][metric].toFixed(metric==='co2_ppm'?2:3))));
  }
  await page.locator('#part-search').fill('雾化');assert.equal(await page.locator('.module-group:not([hidden])').count(),1);
  await page.locator('#reader-nav a[href="#part-light"]').click();assert.equal(await page.locator('.module-group:not([hidden])').count(),12);assert.equal(await page.locator('#part-search').inputValue(),'');
  await page.locator('#part-search').fill('灯');assert.ok(await page.locator('.module-group:not([hidden])').count()>0);
  await page.locator('#part-search').fill('不存在的测试词');assert.equal(await page.locator('.module-group:not([hidden])').count(),0);
  await page.locator('#part-search').fill('');await page.goto('http://127.0.0.1:'+server.address().port+'/progress.html');
  await page.screenshot({path:path.join(root,'previews/progress-desktop.png')});
  await page.locator('#part-ventilation').scrollIntoViewIfNeeded();await page.screenshot({path:path.join(root,'previews/progress-ventilation.png')});
  const widths=[];for(const width of [390,320]){
   await page.setViewportSize({width,height:844});for(const target of ['#top','#comparison','#part-heating','#part-root']){
    await page.locator(target).scrollIntoViewIfNeeded();const size=await page.evaluate(()=>({viewport:innerWidth,width:document.documentElement.scrollWidth}));assert.ok(size.width<=size.viewport+1,JSON.stringify(size));
   }widths.push({width,passed:true});
  }
  await page.setViewportSize({width:390,height:844});await page.locator('#top').scrollIntoViewIfNeeded();await page.screenshot({path:path.join(root,'previews/progress-mobile.png')});
  await page.locator('#menu-button').click();assert.equal(await page.locator('#menu-button').getAttribute('aria-expanded'),'true');await page.locator('#reader-nav a[href="#part-root"]').click();assert.equal(await page.locator('#menu-button').getAttribute('aria-expanded'),'false');
  assert.deepEqual(errors,[]);
  const report={passed:true,checked_at_utc:new Date().toISOString(),html_sha256:crypto.createHash('sha256').update(html).digest('hex'),groups:12,module_coverage:32,state_fields:48,chart_metric_horizon_combinations:12,source_files:data.source_files.length,source_links_resolve:true,failed_windows_preserved:5,widths,errors,method:'fresh headless Edge profile, isolated localhost'};
  assert.deepEqual(fs.readFileSync(path.join(root,'simple.html')),html);fs.writeFileSync(path.join(root,'progress-validation.json'),JSON.stringify(report,null,2));console.log(JSON.stringify(report));
 }finally{await browser.close();server.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
