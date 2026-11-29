// Offline assembled-shell regression test. No backend or production requests.
const assert = require('node:assert/strict');
const {JSDOM} = require('jsdom');
const html = require('node:fs').readFileSync(0, 'utf8');
const w = new JSDOM(html, {url:'http://localhost/app/no',runScripts:'outside-only',pretendToBeVisual:true}).window;
w.matchMedia = () => ({matches:false,addEventListener(){}});
w.fetch = async () => { throw new Error('Network forbidden in category runtime test'); };
w.setTimeout = () => 0;
w.setInterval = () => 0;
w.HTMLElement.prototype.scrollIntoView = function(){};
w.HTMLDialogElement.prototype.showModal = function(){ this.open=true; };
for (const script of w.document.querySelectorAll('script:not([src])')) {
  let code = script.textContent;
  const begin = code.indexOf('(async function init() {');
  if (begin >= 0) {
    const end = code.indexOf('\n})();',begin) + '\n})();'.length;
    code = code.slice(0,begin) + code.slice(end);
  }
  w.eval(code);
}
w.stopAllSpeech = () => {};
w._categoryOriginalLoadTeacher = async () => {};
w.toast = () => {};
let calls = [];
w.teacherSend = (message,label,mode) => calls.push({message,label,mode,screen:w.document.querySelector('.screen.active')?.id});
const realLoadQuiz=w.loadQuiz;
const realStartQuiz=w.startQuiz;
let quizCalls=[];
w.loadQuiz=async (url,strictScope)=>{quizCalls.push({url,strictScope});};
const availability={topics:Object.fromEntries(w.categoryLearningCards.map(x=>[x.area,3])),categories:{'Road Rules':4}};
w.api=async (method,url)=>{assert.equal(method,'GET');assert.equal(url,'/api/questions/topics');return availability;};
function panelButton(label){
  const panel=w.document.getElementById('categoryTopicPanel');
  assert.ok(panel,'topic panel exists');
  const button=Array.from(panel.querySelectorAll('button')).find(x=>x.textContent===label);
  assert.ok(button,'button exists: '+label);
  return button;
}
const originals = [
  {id:'all', dbName:''}, {id:'right_of_way', dbName:'Right of Way'},
  {id:'traffic_rules', dbName:'Road Rules'}, {id:'driving_conditions', dbName:'Driving Conditions'},
  {id:'situations', dbName:'Situations'}
].map(x=>({...x,title:{no:x.id,th:'ไทย',en:x.id},icon:'file-text',color:'#00F5FF',glow:'rgba(0,245,255,.45)'}));
async function run() {
  w.appLang='no'; w.renderCarousel(originals);
  const ringItems=w.document.querySelectorAll('.carousel-3d-item');
  const wrap=w.document.getElementById('carouselWrap');
  w.updateCarousel(0,false);
  assert.equal(ringItems[7].style.display,'flex','last card is visible beside first');
  assert.ok(ringItems[7].style.transform.includes('rotateY(-'),'last card is left of first');
  w.carouselClick(7);
  assert.equal(w._carouselActive,7,'click wraps backwards');
  assert.equal(ringItems[0].style.display,'flex','first card is visible beside last');
  w.carouselClick(0);
  assert.equal(w._carouselActive,0,'click wraps forwards');
  for (let i=0;i<24;i++) w.updateCarousel(w._carouselActive+1,false);
  assert.equal(w._carouselActive,0,'three complete forward rotations');
  for (let i=0;i<24;i++) w.updateCarousel(w._carouselActive-1,false);
  assert.equal(w._carouselActive,0,'three complete reverse rotations');
  wrap.dispatchEvent(new w.MouseEvent('mousedown',{clientX:100,bubbles:true}));
  wrap.dispatchEvent(new w.MouseEvent('mousemove',{clientX:190,bubbles:true}));
  wrap.dispatchEvent(new w.MouseEvent('mouseup',{bubbles:true}));
  assert.equal(w._carouselActive,7,'mouse drag wraps from first to last');
  function touch(type,x) {
    const event=new w.Event(type,{bubbles:true,cancelable:true});
    Object.defineProperty(event,'touches',{value:[{clientX:x}]});
    wrap.dispatchEvent(event);
  }
  touch('touchstart',190);touch('touchmove',100);touch('touchend',100);
  assert.equal(w._carouselActive,0,'touch swipe wraps from last to first');
  assert.ok(w.document.querySelectorAll('.carousel-3d-dot')[7].classList.contains('adjacent'));
  for (const language of ['no','th','en']) {
    w.appLang = language;
    w.applyUILang();
    assert.equal(w.document.querySelector('#screenCats [data-key="cats"]').textContent,w.UI.cats[language],'category heading follows language after server rendering');
    w.renderCarousel(originals);
    assert.equal(w._carouselCats.length,8);
    assert.equal(w.document.querySelectorAll('.category-image-card').length,8);
    assert.equal(w.document.querySelectorAll('.category-teacher-badge').length,8);
    w.renderCarousel(w._carouselCats);
    assert.equal(w._carouselCats.length,8,'re-render must not duplicate learning items');
    assert.equal(w.document.getElementById('carouselWrap')._categoryDragBound,true);
    w.closeCategoryTopicPanel();
    w.updateCarousel(0,false);w.carouselClick(1);
    assert.equal(w._carouselActive,1);
    assert.equal(w.document.getElementById('categoryTopicPanel'),null,'side card only rotates');
    for(let i=0;i<8;i++) {
      const area=w.categoryLearningCards[i].area;
      w.updateCarousel(i,false);
      await w.carouselClick(i);
      assert.equal(w.document.getElementById('categoryTopicTitle').textContent,w.t('tsp_'+area));
      const practice=panelButton(w.t('cat_practice'));
      assert.equal(practice.hidden,area==='safety','safety never offers unrelated questions');
      assert.ok(panelButton(w.t(area==='safety'?'cat_safety_start':'tsp_title')));
      assert.equal(calls.length,0,'opening panel does not send teacher request');
      if(area!=='safety') {
        quizCalls=[];practice.click();
        assert.equal(quizCalls.length,1);
        const query=new URL(quizCalls[0].url,'http://localhost').searchParams;
        assert.equal(quizCalls[0].strictScope,true);
        if(area==='rules') {
          assert.equal(query.get('category'),w.catKey('Road Rules'));
          assert.equal(query.get('strict_category'),'true');
          assert.equal(query.get('topic'),null);
        } else {
          assert.equal(query.get('topic'),area);
          assert.equal(query.get('category'),null);
        }
      }
      await w.openCategoryTopicPanel(area);
      quizCalls=[];panelButton(w.catName('Situations')).click();
      assert.equal(quizCalls.length,1,'Situations is available on every panel');
      assert.equal(new URL(quizCalls[0].url,'http://localhost').searchParams.get('category'),w.catKey('Situations'));
      assert.equal(quizCalls[0].strictScope,true);
      await w.openCategoryTopicPanel(area);
      const legacy={right_of_way:'Right of Way',positioning_lane:'Situations',road_conditions:'Driving Conditions'}[area];
      if(legacy) {
        quizCalls=[];panelButton(w.catName(legacy)).click();
        assert.equal(quizCalls.length,1);
        const query=new URL(quizCalls[0].url,'http://localhost').searchParams;
        assert.equal(query.get('category'),w.catKey(legacy));
        assert.equal(query.get('strict_category'),'true');
        assert.equal(quizCalls[0].strictScope,true);
      }
      await w.openCategoryTopicPanel(area);
      const all=[];w.startQuiz=id=>all.push(id);
      panelButton(w.t('cat_all')).click();
      assert.deepEqual(all,['']);
      w.startQuiz=realStartQuiz;
    }
    for (let i=0;i<7;i++) {
      calls=[];
      w._categoryOriginalShowScreen('screenCats');
      const area=w.categoryLearningCards[i].area;
      await w.openCategoryTopicPanel(area);
      panelButton(w.t('tsp_title')).click();
      for(let tick=0;tick<20 && w._categoryOpening;tick++) await Promise.resolve();
      assert.equal(w.document.getElementById('categoryTopicPanel'),null,'lesson choice closes the panel');
      assert.equal(calls.length,1);
      assert.equal(calls[0].screen,'screenTeacher');
      assert.ok(calls[0].label.endsWith(w.t('tsp_'+area)));
      assert.equal(calls[0].mode,i===6?null:'learning_area_'+area);
      assert.ok(calls[0].message.length>10);
    }
    calls=[];
  }
  let safety=0;
  w.updateCarousel(3,false);
  const selectedId=w._carouselCats[w._carouselActive].id;
  w.appLang='no';w.renderCarousel(originals);
  assert.equal(w._carouselCats[w._carouselActive].id,selectedId,'language rerender preserves selection');
  w.appLang='th';
  const savedLabel=w.UI.tsp_right_of_way.th;
  w.UI.tsp_right_of_way.th='';
  w.renderCarousel(originals);
  assert.equal(w._carouselCats.length,7,'missing translation hides only its learning card');
  w.UI.tsp_right_of_way.th=savedLabel;
  w.appLang='en';
  w.renderCarousel(originals);
  w.openSafetyCheck=()=>{safety++;};
  await w.openCategoryTopicPanel('safety');
  panelButton(w.t('cat_safety_start')).click();
  assert.equal(safety,1);
  // Availability stays fail-closed until the same panel/language receives data.
  let availableReady;
  w.api=()=>new Promise(resolve=>{availableReady=resolve;});
  let pendingAvailability=w.openCategoryTopicPanel('interaction');
  assert.equal(panelButton(w.t('cat_practice')).hidden,true);
  availableReady(availability);await pendingAvailability;
  assert.equal(panelButton(w.t('cat_practice')).hidden,false);
  pendingAvailability=w.openCategoryTopicPanel('interaction');
  const oldPanel=w.document.getElementById('categoryTopicPanel');
  w.showScreen('screenHome');availableReady(availability);await pendingAvailability;
  assert.equal(oldPanel.isConnected,false,'navigation closes panel and invalidates availability');
  pendingAvailability=w.openCategoryTopicPanel('interaction');
  const oldPractice=panelButton(w.t('cat_practice'));
  w.appLang='no';availableReady(availability);await pendingAvailability;
  assert.equal(oldPractice.hidden,true,'language change does not expose stale practice action');
  w.api=async()=>{throw new Error('availability failure');};
  await w.openCategoryTopicPanel('rules');
  assert.equal(panelButton(w.t('cat_practice')).hidden,true,'failed availability keeps practice hidden');
  w.api=async()=>({topics:{},categories:{}});
  await w.openCategoryTopicPanel('right_of_way');
  assert.equal(panelButton(w.t('cat_practice')).hidden,true,'missing topic keeps practice hidden');
  w.closeCategoryTopicPanel();
  // Exercise the shipped loader: strict category never falls back to mixed questions.
  w.loadAccessStatus=async()=>{};
  w.loadQuiz=realLoadQuiz;
  w.isExamMode=false;w.isMistakeMode=false;
  const requests=[];
  w.api=async(method,url)=>{requests.push(url);return [];};
  await w.startCategoryTopicQuiz('rules','Road Rules');
  assert.equal(requests.length,1,'strict category makes no mixed fallback request');
  assert.ok(requests[0].includes('strict_category=true'));
  assert.equal(w.questions.length,0);
  assert.ok(w.document.querySelector('#qCard .empty-state'),'empty exact category displays an empty state');
  requests.length=0;
  await w.startCategoryTopicQuiz('interaction');
  assert.equal(requests.length,1,'empty exact topic makes no mixed fallback request');
  requests.length=0;
  await realStartQuiz('Road Rules');
  assert.equal(requests.length,2,'old broad startQuiz fallback remains unchanged');
  w.loadQuiz=async(url,strictScope)=>{quizCalls.push({url,strictScope});};
  calls=[];
  let ready;
  w._categoryOriginalLoadTeacher = ()=>new Promise(resolve=>{ready=resolve;});
  const pending=w.openCategoryLearningCard('right_of_way');
  await w.openCategoryLearningCard('right_of_way');
  assert.equal(calls.length,0,'wait for teacher readiness');
  ready(); await pending;
  assert.equal(calls.length,1,'double activation sends once');
  calls=[];
  const left=w.openCategoryLearningCard('interaction');
  w.showScreen('screenCats');
  ready(); await left;
  assert.equal(calls.length,0,'navigation cancels delayed action');
  const changed=w.openCategoryLearningCard('interaction');
  w.appLang='th'; ready(); await changed;
  assert.equal(calls.length,0,'language switch cancels delayed action');
  w._teacherTyping=true;
  await w.openCategoryLearningCard('rules');
  assert.equal(calls.length,0,'existing busy guard retained');
  w._teacherTyping=false;
  w._categoryOriginalLoadTeacher=()=>Promise.reject(new Error('test readiness failure'));
  await w.openCategoryLearningCard('rules');
  assert.equal(w._categoryOpening,false);
  assert.equal(calls.length,0);
  console.log('PASS: 8 cards, NO/TH/EN modal and teacher actions, 6 strict topics + rules, legacy routes, fail-closed availability, no mixed fallback, readiness/cancellation guards');
  w.close();
}
run().catch(error=>{console.error(error);w.close();process.exitCode=1;});
