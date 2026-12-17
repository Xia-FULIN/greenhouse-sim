/* Headless integration checks of our generated HTML, using a fresh test profile. */
const {chromium}=require('C:/Users/kyle/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const fs=require('node:fs');const path=require('node:path');const crypto=require('node:crypto');const assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..'),out=path.join(root,'docs/site/model-explained');
const base='http://127.0.0.1:8767',files=['index.html','part-1-overview.html','part-2-models.html','part-3-results.html'];
(async()=>{
 const browser=await chromium.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',headless:true});
 const report={checked_at_utc:new Date().toISOString(),method:'headless Edge, fresh isolated test profile, localhost',html_sha256:crypto.createHash('sha256').update(fs.readFileSync(path.join(out,'index.html'))).digest('hex'),pages:[],errors:[],checks:[]};
 try{
  const page=await browser.newPage({viewport:{width:1440,height:1000}});
  page.on('pageerror',e=>report.errors.push(String(e)));
  for(const file of files){
   await page.goto(base+'/'+file,{waitUntil:'load'});
   await page.waitForSelector('#build-date:not(:empty)');
   const counts=await page.evaluate(()=>({sections:document.querySelectorAll('section').length,principles:document.querySelectorAll('.module-card[id^="module-"]').length,results:document.querySelectorAll('[data-result-module]').length,broken:[...document.querySelectorAll('a[href^="#"]')].map(a=>a.getAttribute('href')).filter(h=>h.length>1&&!document.getElementById(h.slice(1)))}));
   assert.equal(counts.sections,[18,6,9,3][files.indexOf(file)]);assert.deepEqual(counts.broken,[]);
   report.pages.push({file,...counts,sha256:crypto.createHash('sha256').update(fs.readFileSync(path.join(out,file))).digest('hex')});
   if(file==='index.html'){
    assert.equal(counts.principles,32);assert.equal(counts.results,32);
    assert.match(await page.locator('#result-lab').innerText(),/T5后续/);
    assert.match(await page.locator('#result-lab').innerText(),/导出结构待核对/);
    assert.equal(await page.locator('#latest-evidence .chart-frame').count(),8);
    await page.locator('#current-update').scrollIntoViewIfNeeded();
    await page.screenshot({path:path.join(out,'previews/update-20261020-overview.png')});
   }
   if(file==='part-1-overview.html'){
    assert.equal(counts.principles,6);assert.match(await page.locator('#current-update').innerText(),/127/);
   }
   if(file==='part-2-models.html'){
    assert.equal(counts.principles,25);assert.match(await page.locator('#parameter-count').innerText(),/2506/);
    await page.locator('#parameter-module').selectOption('condensation');
    await page.locator('#parameter-search').fill('pipe_surface_water');
    assert.ok(await page.locator('#parameter-table tbody tr').count()>0);
    await page.goto(base+'/'+file+'#module-root');await page.waitForSelector('#module-root[open]');
    assert.match(await page.locator('#module-root').innerText(),/空气—根区热交换/);
    await page.locator('#module-root').getByRole('link',{name:'去第三册查看这个模块的结果与证据 →',exact:true}).click();
    await page.waitForSelector('#result-root[open]');
   }
   if(file==='part-3-results.html'){
    assert.equal(counts.results,32);assert.equal(counts.principles,1);
    await page.getByRole('button',{name:'当前合成过程',exact:true}).click();
    await page.locator('#syn-variable').selectOption('edges');assert.ok(await page.locator('#flux-flow svg').count()>0);
    await page.getByRole('button',{name:'历史回放与实测',exact:true}).click();
    await page.locator('#historical-variable').selectOption('co2');assert.match(await page.locator('#historical-plots').innerText(),/ppm/);
    await page.getByRole('button',{name:'自由运行与基线',exact:true}).click();
    await page.locator('#prediction-variable').selectOption('co2_ppm');assert.match(await page.locator('#prediction-plots').innerText(),/基线/);
    await page.getByRole('button',{name:'作物历史与修正',exact:true}).click();assert.match(await page.locator('#result-lab').innerText(),/历史/);
    await page.getByRole('button',{name:'全部模块结果入口',exact:true}).click();
    await page.locator('a[href="#result-validation"]').click();await page.waitForSelector('#module-validation[open]');
    await page.locator('#compare-search').fill('控制');assert.equal(await page.locator('#compare-table tbody tr').count(),1);
    await page.getByRole('button',{name:'本次更新 · T1–T5',exact:true}).click();
    await page.getByText('T5后续 · 工作似然与残差依赖审计',{exact:true}).scrollIntoViewIfNeeded();
    await page.screenshot({path:path.join(out,'previews/update-20261020-results.png')});
   }
  }
  await page.goto(base+'/part-1-overview.html');await page.waitForSelector('#build-date:not(:empty)');
  await page.setViewportSize({width:390,height:844});
  const widths=await page.evaluate(()=>({viewport:innerWidth,document:document.documentElement.scrollWidth}));assert.ok(widths.document<=widths.viewport+1);
  await page.screenshot({path:path.join(out,'previews/update-20261020-mobile.png')});
  report.mobile=widths;report.checks=['four pages render without missing chapters or local anchors','all 32 principles/results preserved','latest loss, working likelihood, residual ACF and failure panels render','candidate parameter filtering and cross-volume module navigation work','historical, synthetic, prediction and crop-history views work','comparison filter works','390px overview has no page overflow'];
  assert.deepEqual(report.errors,[]);report.passed=true;
  fs.writeFileSync(path.join(out,'browser_validation_20261020.json'),JSON.stringify(report,null,2));console.log(JSON.stringify(report,null,2));
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
