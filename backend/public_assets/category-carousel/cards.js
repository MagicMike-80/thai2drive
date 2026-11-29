// Eight topic cards replace the old visual cards; legacy quizzes remain reachable.
Object.assign(UI, {
  cat_practice:{no:'Øv på spørsmål',th:'ฝึกทำข้อสอบ',en:'Practise questions'},
  cat_all:{no:'Alle spørsmål',th:'ข้อสอบทุกหมวด',en:'All questions'},
  cat_more:{no:'Flere spørsmål',th:'ข้อสอบเพิ่มเติม',en:'More questions'},
  cat_safety_start:{no:'Start sikkerhetskontroll',th:'เริ่มการตรวจความปลอดภัยของรถ',en:'Start safety check'}
});
var categoryLearningCards = [
  {area:'right_of_way', image:'right-of-way'},
  {area:'positioning_lane', image:'positioning-lane'},
  {area:'interaction', image:'interaction'},
  {area:'speed_distance', image:'speed-distance'},
  {area:'road_conditions', image:'road-conditions'},
  {area:'signs_markings', image:'signs-markings'},
  {area:'rules', image:'/api/assets/home-carousel/stopplengde.webp'},
  {area:'safety', image:'/api/assets/home-carousel/sikkerhetskontroll.webp'}
];
var _categoryTeacherReady = Promise.resolve();
var _categoryNavigationEpoch = 0;
var _categoryOpening = false;
var _categoryOriginalLoadTeacher = loadTeacher;
loadTeacher = function() {
  _categoryTeacherReady = Promise.resolve(_categoryOriginalLoadTeacher.apply(this, arguments));
  return _categoryTeacherReady;
};
var _categoryOriginalShowScreen = showScreen;
showScreen = function() {
  closeCategoryTopicPanel();
  _categoryNavigationEpoch++;
  return _categoryOriginalShowScreen.apply(this, arguments);
};
async function openCategoryLearningCard(area) {
  if (_categoryOpening || _teacherTyping) return;
  if (!categoryLearningCards.some(function(card) { return card.area === area; })) return;
  _categoryOpening = true;
  try {
    if (area === 'safety') { openSafetyCheck(); return; }
    var language = appLang;
    showTab('teacher');
    var epoch = _categoryNavigationEpoch;
    await _categoryTeacherReady;
    var teacher = document.getElementById('screenTeacher');
    if (epoch !== _categoryNavigationEpoch || appLang !== language || !teacher || !teacher.classList.contains('active') || _teacherTyping) return;
    if (area === 'rules') teacherSidebarAction('rules');
    else selectLearningArea(area);
  } catch (error) {
    toast(t('teacher_error'));
  } finally {
    _categoryOpening = false;
  }
}
var _categoryOriginalRender = renderCarousel;
renderCarousel = function(categories) {
  var previous = _carouselCats[_carouselActive];
  var previousId = previous && previous.id;
  closeCategoryTopicPanel();
  var combined = [];
  categoryLearningCards.forEach(function(card) {
    var entry = UI['tsp_' + card.area] || {};
    var label = typeof entry[appLang] === 'string' ? entry[appLang].trim() : '';
    if (!label) return; // Never substitute a different language or expose a key.
    var title = {}; title[appLang] = label;
    combined.push({id:'learn_' + card.area, title:title, icon:'file-text',
      learningArea:card.area, image:card.image.indexOf('/') === 0 ? card.image : '/api/assets/category-carousel/' + card.image + '.webp',
      color:'#37efaf', glow:'rgba(55,239,175,.45)'});
  });
  _categoryOriginalRender(combined);
  var stage = document.getElementById('carouselStage');
  stage.querySelectorAll('.carousel-3d-item').forEach(function(element, index) {
    var card = combined[index];
    element.setAttribute('role', 'button');
    element.tabIndex = 0;
    element.setAttribute('aria-label', card.title[appLang] || '');
    element.onkeydown = function(event) {
      if (event.key === 'Enter' || event.key === ' ') { event.preventDefault(); carouselClick(index); }
    };
    if (!card.image) return;
    element.classList.add('category-image-card');
    var learningLabel = (UI.tsp_title || {})[appLang] || '';
    element.setAttribute('aria-label', (card.title[appLang] || '') + (learningLabel ? ' — ' + learningLabel : ''));
    var badge = document.createElement('img');
    badge.src = '/api/assets/home-carousel/michael-ai-256.png';
    badge.alt = learningLabel;
    badge.title = learningLabel;
    badge.className = 'category-teacher-badge';
    badge.draggable = false;
    element.appendChild(badge);
    var picture = document.createElement('img');
    picture.src = card.image;
    picture.alt = '';
    picture.draggable = false;
    picture.decoding = 'async';
    picture.className = 'category-card-image';
    var icon = element.querySelector('.carousel-3d-icon');
    if (icon) icon.replaceWith(picture);
  });
  var previousIndex = combined.findIndex(function(card) { return card.id === previousId; });
  if (previousIndex >= 0) updateCarousel(previousIndex, false);
};
var _categoryOriginalClick = carouselClick;
carouselClick = function(index) {
  var card = _carouselCats[index];
  if (index === _carouselActive && card && card.learningArea) {
    return openCategoryTopicPanel(card.learningArea);
  }
  return _categoryOriginalClick(index);
};
var _categoryPanelEpoch = 0;
var _categoryPanelTrigger = null;
function closeCategoryTopicPanel() {
  _categoryPanelEpoch++;
  var panel = document.getElementById('categoryTopicPanel');
  if (panel) panel.remove();
  if (_categoryPanelTrigger && _categoryPanelTrigger.isConnected) _categoryPanelTrigger.focus();
  _categoryPanelTrigger = null;
}
async function startCategoryTopicQuiz(area, legacyCategory) {
  closeCategoryTopicPanel();
  isMistakeMode = false;
  isExamMode = false;
  examAnswers = {};
  _examErrors = [];
  var key = legacyCategory ? catKey(legacyCategory) : '';
  currentCat = key ? {id:key,key:key} : null;
  var url = '/api/questions/random?count=' + QUIZ_SESSION_SIZE + '&has_image=true';
  url += key ? '&category=' + encodeURIComponent(key) + '&strict_category=true' : '&topic=' + encodeURIComponent(area);
  return loadQuiz(url, true);
}
async function openCategoryTopicPanel(area) {
  if (!categoryLearningCards.some(function(card) { return card.area === area; })) return;
  closeCategoryTopicPanel();
  var language = appLang;
  var epoch = _categoryPanelEpoch;
  _categoryPanelTrigger = document.activeElement;
  var panel = document.createElement('dialog');
  panel.id = 'categoryTopicPanel';
  panel.className = 'category-topic-panel';
  panel.setAttribute('aria-labelledby','categoryTopicTitle');
  var title = document.createElement('h2');
  title.id = 'categoryTopicTitle';
  title.textContent = t('tsp_' + area);
  panel.appendChild(title);
  function button(label, action, secondary) {
    var b = document.createElement('button');
    b.type = 'button'; b.textContent = label;
    b.className = secondary ? 'category-topic-secondary' : 'category-topic-action';
    b.onclick = action; panel.appendChild(b); return b;
  }
  var practice = button(t('cat_practice'), function() { startCategoryTopicQuiz(area, area === 'rules' ? 'Road Rules' : null); });
  practice.hidden = true;
  button(t(area === 'safety' ? 'cat_safety_start' : 'tsp_title'), function() { closeCategoryTopicPanel(); openCategoryLearningCard(area); });
  // Keep every former quiz accessible with its real broad category label.
  var more = document.createElement('h3');
  more.textContent = t('cat_more'); panel.appendChild(more);
  var legacy = {right_of_way:'Right of Way',road_conditions:'Driving Conditions'}[area];
  if (legacy) button(catName(legacy), function() { startCategoryTopicQuiz(area,legacy); },true);
  button(catName('Situations'), function() { startCategoryTopicQuiz(area,'Situations'); },true);
  button(t('cat_all'), function() { closeCategoryTopicPanel(); startQuiz(''); },true);
  button(t('close'), closeCategoryTopicPanel,true);
  panel.addEventListener('cancel',function(event) { event.preventDefault(); closeCategoryTopicPanel(); });
  panel.addEventListener('click',function(event) { if (event.target === panel) closeCategoryTopicPanel(); });
  document.body.appendChild(panel);
  panel.showModal();
  try {
    var available = await api('GET','/api/questions/topics');
    if (epoch !== _categoryPanelEpoch || language !== appLang || !panel.isConnected) return;
    var count = area === 'rules' ? (available.categories || {})['Road Rules'] : (available.topics || {})[area];
    practice.hidden = area === 'safety' || !(count > 0);
  } catch (error) { /* A failed availability request must not offer an unrelated quiz. */ }
}
var _categoryOriginalBindDrag = bindCarouselDrag;
bindCarouselDrag = function() {
  var wrap = document.getElementById('carouselWrap');
  if (!wrap || wrap._categoryDragBound) return;
  wrap._categoryDragBound = true;
  return _categoryOriginalBindDrag();
};
