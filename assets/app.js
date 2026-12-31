/* KAIST 창업원 최명재 교수 · 미국 변호사시험 Torts 6강 — 강의 포털 앱
   재생: 강의별 10분 통짜 오디오(audio/lec{N}-full.mp3) 단일 트랙 연속 재생.
   audio.currentTime(강의 전체 타임라인) 하나로 슬라이드·자막·사이드바·시간 표시를 동기화한다.
   추가: 슬라이드 바로가기 칩(1~12) · 강의 내 슬라이드 검색 · 홈 전체 검색 · 강의별 슬라이드 PDF(#/pdf). */
(function () {
  'use strict';
  var C = window.COURSE;
  var app = document.getElementById('app');
  var STORE_KEY = 'kubt6_progress_v1';
  var THUMB_IDX = { 1: 5, 2: 2, 3: 7, 4: 4, 5: 6, 6: 4 }; // 대표 슬라이드(0-based)
  var LEC_TAGS = {
    1: ['Torts vs Contract vs Criminal', '4대 영역 지도', 'Intent: Purpose · Substantial Certainty', 'Transferred Intent', 'Battery · Vosburg v. Putney', 'Assault · False Imprisonment', 'IIED · Bystander', 'MBE 함정 비교표'],
    2: ['Trespass to Land', 'Chattels vs Conversion', 'Consent 범위 초과', 'Self-Defense 비례 원칙', 'Defense of Property · Katko', 'Necessity 공적 vs 사적', "Shopkeeper's Privilege", 'Discipline · Arrest'],
    3: ['Negligence 4요건', 'Reasonable Person', '아동·전문가 기준', 'Palsgraf', 'Affirmative Duty', 'Landowner 3유형', 'Learned Hand Formula', 'Negligence Per Se', 'Res Ipsa Loquitur'],
    4: ['Actual Cause · But-For', 'Alternative Liability · Summers', 'Proximate Cause', 'Eggshell Skull', 'Damages · Collateral Source', 'NIED', 'Contributory · Last Clear Chance', 'Comparative · Assumption of Risk'],
    5: ['Wild vs Domestic Animals', 'One-Bite Rule', 'Abnormally Dangerous 6요소', '제조물 3대 청구원인', 'Commercial Supplier', 'Manufacturing Defect', 'Design Defect', 'Failure to Warn', 'Defenses'],
    6: ['Defamation 4요건', 'Slander Per Se 4종', 'Actual Malice · NYT v. Sullivan', 'Gertz · Private Figure', 'Privacy 4유형', 'Nuisance', 'Respondeat Superior', 'Joint & Several', '3초 오답 소거 루틴', '전 범위 치트시트'],
  };


  /* ---------- store ---------- */
  function loadStore() {
    try {
      var s = JSON.parse(localStorage.getItem(STORE_KEY) || '{}');
      if (!s.done) s.done = {};
      return s;
    } catch (e) { return { done: {}, last: null }; }
  }
  function saveStore() { try { localStorage.setItem(STORE_KEY, JSON.stringify(store)); } catch (e) {} }
  var store = loadStore();

  function doneCount(no) {
    var d = store.done[String(no)] || {};
    return Object.keys(d).filter(function (k) { return d[k]; }).length;
  }
  function markDone(no, sid) {
    var k = String(no);
    if (!store.done[k]) store.done[k] = {};
    if (!store.done[k][sid]) { store.done[k][sid] = true; saveStore(); }
  }

  /* ---------- helpers ---------- */
  function fmt(sec) {
    sec = Math.max(0, Number(sec) || 0);
    var m = Math.floor(sec / 60), s = Math.floor(sec % 60);
    return m + ':' + (s < 10 ? '0' : '') + s;
  }
  function fmtKo(sec) {
    sec = Number(sec) || 0; var m = Math.floor(sec / 60); var s = sec - m * 60;
    return m + '분 ' + (s < 10 ? '0' : '') + s.toFixed(1) + '초';
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]; }); }
  function lecOf(no) { return C.lectures[no - 1]; }

  /* ---------- single-track timeline helpers ---------- */
  function fullDur(L) {
    if (!L) return 0;
    var d = (L.fullDurationSec != null) ? L.fullDurationSec : L.durationSec;
    return Math.max(0, Number(d) || 0);
  }
  function lecDurText(L) { return fmtKo(fullDur(L)); }
  function slideStart(sl) { return Math.max(0, Number(sl && sl.startSec) || 0); }
  function slideAt(L, t) {
    var sls = L.slides, idx = 0;
    // MP3 프레임(약 26ms) 단위 스냅으로 경계 직전에 떨어질 수 있어 0.08초 여유를 둔다
    var tt = t + 0.08;
    for (var k = 0; k < sls.length; k++) {
      if (tt >= slideStart(sls[k])) idx = k; else break;
    }
    if (t >= fullDur(L)) idx = sls.length - 1;
    return idx;
  }

  /* ---------- audio ---------- */
  var audio = document.getElementById('narration-audio') || new Audio();
  audio.preload = 'auto';
  var state = {
    view: 'home', lec: 0, slide: 0, slideRendered: -1, playing: false, speed: 1.0,
    cueIdx: -1, dragging: false, cc: store.cc !== false,
    loadedLec: 0, pendingSeek: null, lastPosSent: -1, lastPosAt: 0, msBound: false
  };
  var fs = { active: false, mode: null };

  audio.addEventListener('play', function () { state.playing = true; syncPlayUI(); onMediaState(); });
  audio.addEventListener('pause', function () { state.playing = false; syncPlayUI(); onMediaState(); });
  audio.addEventListener('timeupdate', onTime);
  audio.addEventListener('seeked', onTime);
  audio.addEventListener('ended', onEnded);
  audio.addEventListener('loadedmetadata', onLoadedMeta);
  audio.addEventListener('durationchange', onLoadedMeta);

  function currentSlide() {
    if (state.view !== 'viewer') return null;
    return lecOf(state.lec).slides[state.slide];
  }

  /* 강의별 통짜 트랙 한 개만 로드한다 (강의가 바뀔 때만 src 교체). */
  function ensureTrack(L) {
    if (!L || !L.fullAudio) return;
    var absolute = new URL(L.fullAudio, location.href).href;
    if (state.loadedLec === L.no && audio.src === absolute) return;
    state.loadedLec = L.no;
    state.pendingSeek = null;
    state.lastPosSent = -1;
    audio.src = absolute;
    audio.load();
    audio.playbackRate = state.speed;
  }

  function onLoadedMeta() {
    if (state.view !== 'viewer') return;
    var L = lecOf(state.lec); if (!L) return;
    var durEl = document.getElementById('sl-dur');
    if (durEl) durEl.textContent = fmt(fullDur(L));
    var seek = document.getElementById('slide-seek');
    if (seek && audio.readyState >= 1) seek.max = fullDur(L);
    if (audio.readyState >= 1) audio.playbackRate = state.speed;
    if (state.pendingSeek != null && audio.readyState >= 1) {
      var t = state.pendingSeek; state.pendingSeek = null;
      try { audio.currentTime = t; } catch (e) {}
      syncAt(t, { forceSlide: true, persist: true });
    }
  }

  function onTime() {
    if (state.view !== 'viewer') return;
    if (state.dragging) return;
    if (state.pendingSeek != null) return;
    var cur = audio.currentTime || 0;
    syncAt(cur);
  }

  function setCue(cue) {
    var el = document.getElementById('cue');
    if (!el || !cue) return;
    if (el.textContent === cue.text) return;
    el.classList.add('fade');
    el.textContent = cue.text;
    requestAnimationFrame(function () { el.classList.remove('fade'); });
  }

  /* 강의 전체 타임라인 t(초) 하나로 슬라이드 이미지·자막·사이드바·시간·시크바를 동기화 */
  function syncAt(t, opts) {
    opts = opts || {};
    if (state.view !== 'viewer') return;
    var L = lecOf(state.lec); if (!L) return;
    var dur = fullDur(L);
    t = Math.max(0, Math.min(dur, Number(t) || 0));
    var i = slideAt(L, t);
    var sl = L.slides[i];
    var changed = (i !== state.slide) || (state.slideRendered !== i);
    if (changed || opts.forceSlide) renderSlideUI(i, sl, opts);
    if (!opts.preview) {
      if (changed || opts.persist || opts.forceSlide) persistPosition(i);
      markPassed(i);
    }
    // 자막: cue.t는 슬라이드 내부 상대 시간 → rel = 전체 시간 - 슬라이드 시작
    var rel = Math.max(0, t - slideStart(sl));
    var cues = sl.cues || [], ci = 0;
    for (var k = 0; k < cues.length; k++) { if (rel >= cues[k].t) ci = k; else break; }
    if (ci !== state.cueIdx || opts.forceSlide) { state.cueIdx = ci; setCue(cues[ci]); }
    // 시간 표시 (강의 전체 기준) + 진행 막대
    var curEl = document.getElementById('sl-cur'); if (curEl) curEl.textContent = fmt(t);
    var durEl = document.getElementById('sl-dur'); if (durEl) durEl.textContent = fmt(dur);
    var seek = document.getElementById('slide-seek');
    if (seek) {
      if (Number(seek.max) !== dur) seek.max = dur;
      seek.value = t;
      paintSeek(seek, t, dur);
    }
    paintTicks(i);
    mediaPosition(t, dur, opts.preview);
  }

  function renderSlideUI(i, sl, opts) {
    opts = opts || {};
    var L = lecOf(state.lec);
    var prev = state.slideRendered;
    state.slide = i; state.slideRendered = i; state.cueIdx = -1;
    var img = document.getElementById('stage-img');
    if (img) {
      if (img.getAttribute('src') !== sl.src) img.src = sl.src;
      img.alt = '제' + L.no + '강 ' + (i + 1) + '장 — ' + sl.nav;
    }
    var sc = document.getElementById('stage-count'); if (sc) sc.textContent = (i + 1) + ' / ' + L.slides.length;
    var fsc = document.getElementById('fs-count'); if (fsc) fsc.textContent = (i + 1) + ' / ' + L.slides.length;
    var bp = document.getElementById('btn-prev'); if (bp) bp.disabled = i === 0;
    var bn = document.getElementById('btn-next'); if (bn) bn.disabled = i === L.slides.length - 1;
    var nn = document.getElementById('now-now'); if (nn) nn.innerHTML = '지금 · <b>' + esc(sl.nav) + '</b>';
    var nx = L.slides[i + 1];
    var nxt = document.getElementById('now-next');
    if (nxt) nxt.textContent = nx ? ('다음 · ' + nx.nav) : '마지막 장입니다';
    if (nx) { var im = new Image(); im.src = nx.src; }
    var items = document.querySelectorAll('#side-list .sl-item');
    for (var k = 0; k < items.length; k++) items[k].classList.toggle('active', k === i);
    var chips = document.querySelectorAll('#jump-chips .jchip');
    for (var c = 0; c < chips.length; c++) chips[c].classList.toggle('active', c === i);
    if (prev !== i) {
      var active = document.querySelector('#side-list .sl-item.active');
      if (active && active.scrollIntoView) try { active.scrollIntoView({ block: 'nearest' }); } catch (e) {}
    }
    if (!opts.preview) hideDone();
  }

  function persistPosition(i) {
    if (!store.last || store.last.lec !== state.lec || store.last.slide !== i) {
      store.last = { lec: state.lec, slide: i }; saveStore();
    }
    var want = '#/lec' + state.lec + '/' + (i + 1);
    if (location.hash !== want) { try { history.replaceState(null, '', want); } catch (e) {} }
  }

  /* 지나온 슬라이드 완료 ✓ */
  function markPassed(i) {
    var L = lecOf(state.lec);
    var d = store.done[String(state.lec)] || {};
    var changed = false;
    for (var k = 0; k < i; k++) {
      var sid = L.slides[k].id;
      if (!d[sid]) { markDone(state.lec, sid); changed = true; }
    }
    if (changed) refreshSideState();
  }

  function paintSeek(seek, t, dur) {
    var p = dur > 0 ? Math.max(0, Math.min(100, t / dur * 100)) : 0;
    var pct = p.toFixed(2) + '%';
    seek.style.background = 'linear-gradient(90deg, var(--seek-fill,#2f7fe0) 0%, var(--seek-fill,#2f7fe0) ' + pct +
      ', var(--seek-track,#EBF2FB) ' + pct + ', var(--seek-track,#EBF2FB) 100%)';
  }

  function paintTicks(i) {
    var box = document.getElementById('seek-ticks'); if (!box) return;
    var ch = box.children;
    for (var k = 0; k < ch.length; k++) ch[k].classList.toggle('on', i > k);
  }

  function hideDone() {
    var b = document.getElementById('done-banner'); if (b) b.classList.remove('show');
    var fdone = document.getElementById('fs-done'); if (fdone) fdone.classList.remove('show');
  }

  function onEnded() {
    if (state.view !== 'viewer') return;
    var L = lecOf(state.lec);
    for (var di = 0; di < L.slides.length; di++) markDone(state.lec, L.slides[di].id);
    refreshSideState();
    state.playing = false; syncPlayUI();
    syncAt(fullDur(L), { persist: true });
    var next = C.lectures[state.lec];
    var b = document.getElementById('done-banner');
    if (b) {
      var nxtBtn = document.getElementById('done-next');
      if (next) { nxtBtn.style.display = ''; nxtBtn.href = '#/lec' + (state.lec + 1) + '/1'; nxtBtn.textContent = '제' + (state.lec + 1) + '강 보기 →'; }
      else { nxtBtn.style.display = 'none'; }
      b.classList.add('show');
    }
    var fb = document.getElementById('fs-done');
    if (fb) {
      var fNxt = document.getElementById('fs-done-next');
      if (fNxt) {
        if (next) { fNxt.style.display = ''; fNxt.href = '#/lec' + (state.lec + 1) + '/1'; fNxt.textContent = '제' + (state.lec + 1) + '강 보기 →'; }
        else { fNxt.style.display = 'none'; }
      }
      fb.classList.add('show');
    }
  }

  function playAudio() {
    var p = audio.play();
    if (p && p.catch) p.catch(function () { state.playing = false; syncPlayUI(); });
  }
  function togglePlay() {
    var L = lecOf(state.lec); if (!L || state.view !== 'viewer') return;
    if (audio.paused) {
      // 끝까지 들은 뒤 다시 누르면 0:00부터
      if (audio.ended || ((audio.currentTime || 0) >= fullDur(L) - 0.25)) {
        hideDone(); state.cueIdx = -1;
        if (audio.readyState >= 1) { try { audio.currentTime = 0; } catch (e) {} } else state.pendingSeek = 0;
        state.slideRendered = -1;
        syncAt(0, { forceSlide: true, persist: true });
      }
      playAudio();
    } else { audio.pause(); }
  }
  function syncPlayUI() {
    var btn = document.getElementById('btn-play');
    if (btn) btn.innerHTML = state.playing ? '<span aria-hidden="true">❚❚</span> 일시정지' : '<span aria-hidden="true">▶</span> 재생';
    var st = document.getElementById('stage');
    if (st) st.classList.toggle('is-paused', !state.playing);
  }
  function setSpeed(v) {
    state.speed = v;
    try { audio.playbackRate = v; } catch (e) {}
    try { audio.preservesPitch = true; } catch (e) {}
    try { audio.mozPreservesPitch = true; } catch (e) {}
    try { audio.webkitPreservesPitch = true; } catch (e) {}
    var btns = document.querySelectorAll('.ctl.speed');
    for (var i = 0; i < btns.length; i++) btns[i].classList.toggle('on', parseFloat(btns[i].dataset.speed) === v);
  }

  /* ---------- 타임라인 이동 ---------- */
  function seekTo(t) {
    var L = lecOf(state.lec); if (!L) return;
    var dur = fullDur(L);
    t = Math.max(0, Math.min(dur, Number(t) || 0));
    state.cueIdx = -1;
    if (audio.readyState >= 1) { try { audio.currentTime = t; } catch (e) {} }
    else state.pendingSeek = t;
    state.lastPosSent = -1;
    syncAt(t, { forceSlide: true, persist: true });
  }

  /* 사이드바·◀/▶·←/→: 슬라이드 시작 지점으로 즉시 점프 (재생 중이면 그대로 계속 재생) */
  function goSlide(i) {
    var L = lecOf(state.lec); if (!L || state.view !== 'viewer') return;
    i = Math.max(0, Math.min(L.slides.length - 1, i));
    var wasPlaying = !audio.paused && !audio.ended;
    hideDone();
    seekTo(slideStart(L.slides[i]));
    if (wasPlaying) playAudio();
  }

  function restartLecture() {
    var L = lecOf(state.lec); if (!L || state.view !== 'viewer') return;
    hideDone(); state.cueIdx = -1;
    if (audio.readyState >= 1) { try { audio.currentTime = 0; } catch (e) {} } else state.pendingSeek = 0;
    state.slideRendered = -1; state.lastPosSent = -1;
    syncAt(0, { forceSlide: true, persist: true });
    playAudio();
  }

  /* ---------- media session (모바일 잠금 화면 · 이어폰 제어) ---------- */
  function setupMediaSession(L) {
    if (!('mediaSession' in navigator)) return;
    try {
      var art = new URL(L.slides[THUMB_IDX[L.no] || 0].src, location.href).href;
      navigator.mediaSession.metadata = new window.MediaMetadata({
        title: '제' + L.no + '강 · ' + L.title,
        artist: C.presenter || 'KAIST 최명재 교수',
        album: C.course || '미국 변호사시험 Torts 6강',
        artwork: [{ src: art, sizes: '1280x720', type: 'image/png' }]
      });
    } catch (e) {}
    if (state.msBound) return;
    state.msBound = true;
    var ms = navigator.mediaSession;
    function set(action, fn) { try { ms.setActionHandler(action, fn); } catch (e) {} }
    set('play', function () { playAudio(); });
    set('pause', function () { audio.pause(); });
    set('previoustrack', function () { goSlide(state.slide - 1); });
    set('nexttrack', function () { goSlide(state.slide + 1); });
    set('seekto', function (d) { if (d && typeof d.seekTime === 'number') seekTo(d.seekTime); });
    set('seekbackward', function (d) { seekTo((audio.currentTime || 0) - ((d && d.seekOffset) || 10)); });
    set('seekforward', function (d) { seekTo((audio.currentTime || 0) + ((d && d.seekOffset) || 10)); });
  }
  function onMediaState() {
    if (!('mediaSession' in navigator)) return;
    try { navigator.mediaSession.playbackState = state.playing ? 'playing' : 'paused'; } catch (e) {}
  }
  function mediaPosition(t, dur, preview) {
    if (preview || state.view !== 'viewer') return;
    if (!('mediaSession' in navigator) || !navigator.mediaSession.setPositionState) return;
    var now = Date.now();
    if (state.lastPosSent >= 0 && Math.abs(t - state.lastPosSent) < 0.9 && (now - state.lastPosAt) < 900) return;
    state.lastPosSent = t; state.lastPosAt = now;
    try {
      navigator.mediaSession.setPositionState({
        duration: Math.max(0.1, dur),
        playbackRate: audio.playbackRate || 1,
        position: Math.max(0, Math.min(dur - 0.01, t))
      });
    } catch (e) {}
  }

  /* ---------- subtitles toggle ---------- */
  function applyCcUI() {
    var cap = document.getElementById('caption');
    if (cap) cap.classList.toggle('cc-off', !state.cc);
    var btns = document.querySelectorAll('.ctl.cc');
    for (var i = 0; i < btns.length; i++) {
      btns[i].classList.toggle('on', state.cc);
      btns[i].setAttribute('aria-pressed', state.cc ? 'true' : 'false');
      btns[i].setAttribute('title', state.cc ? '자막 끄기' : '자막 켜기');
    }
  }
  function toggleCc() {
    state.cc = !state.cc; store.cc = state.cc; saveStore(); applyCcUI();
  }

  /* ---------- fullscreen lecture mode (native Fullscreen API + CSS fixed fallback) ---------- */
  var FS_ICON_ON = '<svg class="ic-fs" viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg>';
  var FS_ICON_OFF = '<svg class="ic-fs" viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 4v5H4M15 4v5h5M9 20v-5H4M15 20v-5h5"/></svg>';

  function fsContainer() { return document.getElementById('fs-container'); }
  function nativeFsEl() { return document.fullscreenElement || document.webkitFullscreenElement || null; }

  function updateFsUI() {
    var on = fs.active, el = fsContainer(), body = document.body;
    if (el) el.classList.toggle('is-fs', on);
    body.classList.toggle('fs-active', on);
    body.classList.toggle('is-fs-fallback', on && fs.mode !== 'native');
    var b = document.getElementById('btn-fs');
    if (b) {
      b.innerHTML = (on ? FS_ICON_OFF : FS_ICON_ON) + '<span>' + (on ? '전체 화면 종료' : '전체 화면') + '</span>';
      b.setAttribute('aria-label', on ? '전체 화면 종료' : '전체 화면');
      b.setAttribute('title', on ? '전체 화면 종료 (Esc)' : '전체 화면 (F)');
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
      b.classList.toggle('is-on', on);
    }
    var c = document.getElementById('btn-fs-corner');
    if (c) {
      c.setAttribute('aria-label', on ? '전체 화면 종료' : '전체 화면');
      c.setAttribute('title', on ? '전체 화면 종료 (Esc)' : '전체 화면 (F)');
    }
  }

  function enterFullscreen() {
    if (fs.active) return;
    var el = fsContainer(); if (!el) return;
    var req = el.requestFullscreen || el.webkitRequestFullscreen;
    if (req && document.fullscreenEnabled !== false) {
      fs.active = true; fs.mode = 'native';
      updateFsUI();
      var ret;
      try { ret = req.call(el); } catch (e) { fs.mode = 'fallback'; updateFsUI(); return; }
      if (ret && typeof ret.then === 'function') {
        ret.then(function () {
          // 요청이 성공으로 끝났어도 실제 전체 화면 요소가 아니면 CSS 고정 폴백으로 전환
          if (fs.active && fs.mode === 'native' && nativeFsEl() !== fsContainer()) { fs.mode = 'fallback'; updateFsUI(); }
        }).catch(function () {
          if (fs.active && nativeFsEl() !== fsContainer()) { fs.mode = 'fallback'; updateFsUI(); }
        });
      }
    } else {
      fs.active = true; fs.mode = 'fallback';
      updateFsUI();
    }
  }

  function exitFullscreen() {
    if (!fs.active) return;
    var wasNative = fs.mode === 'native';
    fs.active = false; fs.mode = null;
    updateFsUI();
    if (wasNative) {
      try {
        if (document.fullscreenElement && document.exitFullscreen) {
          var p = document.exitFullscreen(); if (p && p.catch) p.catch(function () {});
        } else if (document.webkitFullscreenElement && document.webkitExitFullscreen) {
          document.webkitExitFullscreen();
        }
      } catch (e) {}
    }
  }

  function toggleFullscreen() { if (fs.active) exitFullscreen(); else enterFullscreen(); }

  function onFsChange() {
    if (!fs.active || fs.mode !== 'native') return;
    var el = fsContainer();
    if (el && nativeFsEl() === el) return;            // 네이티브 전체 화면 진입 완료
    if (!nativeFsEl()) {                              // 브라우저가 직접 종료(Esc·시스템 버튼)
      fs.active = false; fs.mode = null;
      updateFsUI();
    }
  }
  document.addEventListener('fullscreenchange', onFsChange);
  document.addEventListener('webkitfullscreenchange', onFsChange);

  /* ---------- routing ---------- */
  function parseHash() {
    var h = (location.hash || '').replace(/^#\/?/, '');
    if (h === 'pdf' || h === 'pdf/') return { view: 'pdf' };
    var m = h.match(/^lec(\d+)(?:\/(\d+))?/);
    if (m) { var ln = parseInt(m[1], 10); if (ln >= 1 && ln <= 10) return { view: 'viewer', lec: ln, slide: Math.max(0, Math.min(11, (parseInt(m[2] || '1', 10) - 1))) }; }
    return { view: 'home' };
  }
  function route() {
    var r = parseHash();
    audio.pause();
    state.pendingSeek = null;
    if (fs.active) exitFullscreen();
    if (r.view === 'viewer') renderViewer(r.lec, r.slide);
    else if (r.view === 'pdf') renderPdf();
    else renderHome();
    window.scrollTo(0, 0);
  }
  window.addEventListener('hashchange', route);

  /* ---------- HOME ---------- */
  function totalDur() {
    return C.lectures.reduce(function (a, L) { return a + fullDur(L); }, 0);
  }

  function renderHome() {
    state.view = 'home';
    state.slideRendered = -1;
    document.title = '미국 변호사시험 Torts 6강 — KAIST 창업원 최명재 교수 특강';
    var last = store.last;
    var resumeHref = last ? ('#/lec' + last.lec + '/' + (last.slide + 1)) : '#/lec1/1';
    var resumeLabel = last ? ('이어서 듣기 — 제' + last.lec + '강 ' + (last.slide + 1) + '장') : '제1강부터 듣기';
    var cards = C.lectures.map(function (L) {
      var done = doneCount(L.no); var pct = Math.round(done / L.slides.length * 100);
      var tags = (LEC_TAGS[L.no] || []).map(function (t) { return '<span class="tagx">' + esc(t) + '</span>'; }).join('');
      return '' +
        '<a class="lec-card" href="#/lec' + L.no + '/1" data-lec="' + L.no + '">' +
          '<div class="lec-thumb"><img src="' + L.slides[THUMB_IDX[L.no] || 0].src + '" alt="제' + L.no + '강 ' + esc(L.title) + '" loading="lazy">' +
            '<span class="num">제' + L.no + '강</span><span class="dur">' + esc(fmtKo(fullDur(L))) + ' · 12장</span></div>' +
          '<div class="lec-body">' +
            '<h3><small>LECTURE 0' + L.no + '</small>' + esc(L.title) + '</h3>' +
            '<p class="sub">' + esc(L.subtitle) + '</p>' +
            '<div class="lec-tags">' + tags + '</div>' +
            '<div class="lec-prog"><div class="bar"><i style="width:' + pct + '%"></i></div>' +
              '<div class="lbl"><span>' + (done > 0 ? '진도 ' + done + ' / 12장' : '아직 듣지 않음') + '</span><span>' + pct + '%</span></div></div>' +
            '<div class="lec-cta"><span aria-hidden="true">▶</span> 10분 통째로 한 번에 듣기</div>' +
          '</div>' +
        '</a>';
    }).join('');
    var pdfCards = C.lectures.map(function (L) {
      return '' +
        '<div class="mat">' +
          '<div class="ico" aria-hidden="true">📄</div>' +
          '<div><h3>제' + L.no + '강 슬라이드 PDF</h3><p>' + esc(L.title) + ' · 12장 · 벡터 텍스트</p></div>' +
          '<a class="btn btn-primary" href="' + L.pdf + '" download="미국변호사시험-Torts-제' + L.no + '강.pdf">⬇ 내려받기</a>' +
        '</div>';
    }).join('');

    app.innerHTML = '' +
      '<section class="hero">' +
        '<div class="hero-copy">' +
          '<div class="hero-kicker">KAIST 창업원 · 6강 × 약 10분 통짜 연속 재생</div>' +
          '<h1>미국 변호사시험<br><em>Torts 6강</em></h1>' +
          '<p class="hero-lead">불법행위법 Torts를 여섯 강으로 — <b>고의 불법행위</b>에서 <b>과실(Duty·Breach·인과·배상)</b>, <b>엄격책임·제조물책임</b>, <b>명예훼손·사생활·사용자 책임</b>, 그리고 <b>MBE 실전 전략</b>까지 10분 × 6강으로 따라 하는 실전 강의.</p>' +
          '<div class="hero-meta">' +
            '<span class="pill">총 6강 · 72장 슬라이드</span>' +
            '<span class="pill white">총 ' + fmtKo(totalDur()) + '</span>' +
            '<span class="pill">▶ 재생 한 번으로 10분 전체 연속 재생 · 자막 자동 싱크</span>' +
          '</div>' +
          '<div class="hero-actions">' +
            '<a class="btn btn-primary btn-lg" id="btn-resume" href="' + resumeHref + '"><span aria-hidden="true">▶</span> ' + esc(resumeLabel) + '</a>' +
            '<a class="btn btn-ghost btn-lg" id="hero-pdf" href="#/pdf"><span class="ic-dl" aria-hidden="true">⬇</span> 강의 슬라이드 PDF 6종</a>' +
          '</div>' +
          '<div class="hero-presenter"><b>KAIST 창업원 최명재 교수</b> — “Torts는 요건에서 출발하고, 예외에서 갈립니다.”</div>' +
        '</div>' +
        '<div class="hero-visual">' +
          '<div class="shot"><img src="slides/lec1/s06.png" alt="Battery — Vosburg v. Putney 슬라이드"></div>' +
          '<span class="tag">제1강 · Battery — Vosburg v. Putney</span>' +
        '</div>' +
      '</section>' +

      '<section class="home-search" id="home-search">' +
        '<h3>🔎 강의 검색 — 72장 슬라이드에서 바로 찾기</h3>' +
        '<div class="hs-row"><input id="home-q" type="search" placeholder="예) Battery · Palsgraf · Hand Formula · Res Ipsa · Actual Malice" aria-label="강의 검색" autocomplete="off"></div>' +
        '<div class="hs-hits" id="home-results"></div>' +
      '</section>' +

      '<div class="sec-head"><div><h2>6강 커리큘럼</h2><p>순서대로 들으면 고의 → 과실 → 엄격책임·제조물 → 명예훼손·사생활 → MBE 전략까지 Torts의 한 바퀴가 완성됩니다.</p></div><span class="hint">제1강 ~ 제6강 = 각 12장, 강의당 10분 통째로 연속 재생</span></div>' +
      '<section class="cards" id="lec-cards">' + cards + '</section>' +

      '<div class="sec-head"><div><h2>함께 보는 자료</h2><p>강의별 슬라이드 PDF 6종 + 전 범위 치트시트 1종 — 강의 화면을 그대로 내려받아 복습·공유에 쓰세요.</p></div></div>' +
      '<section class="mats pdfm">' +
        pdfCards +
        '<div class="mat">' +
          '<div class="ico" aria-hidden="true">🧾</div>' +
          '<div><h3>전 범위 치트시트 PDF</h3><p>Torts 6강 핵심 법리 · MBE 함정 한 장 요약 · A4 4쪽</p></div>' +
          '<a class="btn btn-primary" href="pdf/torts-cheatsheet.pdf" download="미국변호사시험-Torts-치트시트.pdf">⬇ 내려받기</a>' +
        '</div>' +
        '<div class="mat dark">' +
          '<div class="ico" aria-hidden="true">🎓</div>' +
          '<div><h3>10분 전체 한 번에 연속 재생</h3><p>재생 버튼을 한 번 누르면 강의 전체(약 10분)가 끊김 없이 이어서 재생됩니다. 12장 슬라이드와 자막은 오디오에 맞춰 자동으로 넘어가고, 배속 1.0x / 1.25x / 1.5x, 자막, 진행 막대 드래그 이동을 지원합니다.</p></div>' +
        '</div>' +
      '</section>';
    bindHomeSearch();
  }

  /* ---------- HOME SEARCH (36 slides) ---------- */
  function bindHomeSearch() {
    var inp = document.getElementById('home-q'); if (!inp) return;
    var box = document.getElementById('home-results'); if (!box) return;
    function run() {
      var q = inp.value.trim().toLowerCase();
      if (!q) { box.innerHTML = '<div class="hs-hint">강의 제목·슬라이드 제목·나레이션 문장으로 72장 슬라이드를 찾아 바로 이동합니다.</div>'; return; }
      var hits = [];
      C.lectures.forEach(function (L) {
        L.slides.forEach(function (s, i) {
          var hay = (L.title + ' ' + s.nav + ' ' + s.narration).toLowerCase();
          if (hay.indexOf(q) >= 0) hits.push({ L: L, s: s, i: i });
        });
      });
      if (!hits.length) { box.innerHTML = '<div class="hs-hint">검색 결과가 없습니다. 다른 단어로 찾아보세요.</div>'; return; }
      box.innerHTML = hits.slice(0, 12).map(function (h) {
        var txt = h.s.narration, idx = txt.toLowerCase().indexOf(q);
        var excerpt = idx >= 0 ? ('…' + esc(txt.slice(Math.max(0, idx - 22), idx + 42)) + '…') : esc(h.s.nav);
        return '<a class="hs-hit" href="#/lec' + h.L.no + '/' + (h.i + 1) + '"><span class="hs-lec">제' + h.L.no + '강 · ' + (h.i + 1) + '장</span><b>' + esc(h.s.nav) + '</b><span>' + excerpt + '</span></a>';
      }).join('') + (hits.length > 12 ? '<div class="hs-hint">외 ' + (hits.length - 12) + '건 — 검색어를 더 구체적으로 입력해 보세요.</div>' : '');
    }
    inp.addEventListener('input', run);
    run();
  }

  /* ---------- PDF VIEWER (#/pdf) ---------- */
  function renderPdf() {
    state.view = 'pdf';
    state.slideRendered = -1;
    document.title = '강의 슬라이드 PDF — 미국 변호사시험 Torts 6강';
    var list = C.lectures.map(function (L) {
      return '' +
        '<div class="pdfcard">' +
          '<div class="pdfthumb"><img src="' + L.slides[THUMB_IDX[L.no] || 0].src + '" alt="제' + L.no + '강 슬라이드" loading="lazy"></div>' +
          '<div class="pdfbody">' +
            '<div class="k">제' + L.no + '강 · 슬라이드 ' + L.slides.length + '장 · ' + esc(fmtKo(fullDur(L))) + '</div>' +
            '<h3>' + esc(L.title) + '</h3>' +
            '<p>' + esc(L.subtitle) + '</p>' +
            '<a class="btn btn-primary btn-lg" href="' + L.pdf + '" download="미국변호사시험-Torts-제' + L.no + '강.pdf"><span class="ic-dl" aria-hidden="true">⬇</span> 제' + L.no + '강 슬라이드 PDF 내려받기</a>' +
          '</div>' +
        '</div>';
    }).join('');
    app.innerHTML = '' +
      '<div class="viewer-head">' +
        '<div class="left">' +
          '<a class="back-btn" href="#/home">← 강의 목록</a>' +
          '<div class="viewer-title"><div class="k">LECTURE SLIDES PDF</div><h1>강의 슬라이드 PDF 6종 + 치트시트</h1></div>' +
        '</div>' +
        '<div class="viewer-meta"><span class="pill">6강 × 12장 = 72장</span><span class="pill white">1280×720 · 벡터 텍스트</span></div>' +
      '</div>' +
      '<section class="pdfgrid">' + list +
        '<div class="pdfcard">' +
          '<div class="pdfthumb"><img src="slides/lec6/s10.png" alt="전 범위 치트시트" loading="lazy"></div>' +
          '<div class="pdfbody">' +
            '<div class="k">BONUS · 전 범위 치트시트 · A4 4쪽</div>' +
            '<h3>전 범위 치트시트 — Torts 6강 한 장 요약</h3>' +
            '<p>6강의 핵심 법리와 MBE 함정을 A4 4쪽으로 압축했습니다. 시험 전날 복습용으로 쓰세요.</p>' +
            '<a class="btn btn-primary btn-lg" href="pdf/torts-cheatsheet.pdf" download="미국변호사시험-Torts-치트시트.pdf"><span class="ic-dl" aria-hidden="true">⬇</span> 치트시트 PDF 내려받기</a>' +
          '</div>' +
        '</div>' +
      '</section>' +
      '<div class="callout tip" style="margin-top:18px; padding:14px 18px; border-radius:14px; background:var(--b1); border:1.5px solid var(--b2); border-left:5px solid var(--b6); font-size:14.5px; color:var(--b9);">슬라이드 PDF는 강의 화면과 같은 16:9(1280×720) 12쪽입니다. 인쇄하거나 태블릿에 넣어 강의와 함께 보세요.</div>';
    window.scrollTo(0, 0);
  }

  /* ---------- VIEWER ---------- */
  function tickHtml(L) {
    var dur = fullDur(L) || 1;
    return L.slides.slice(1).map(function (s) {
      var pct = Math.max(0, Math.min(100, slideStart(s) / dur * 100));
      return '<i style="left:' + pct.toFixed(2) + '%"></i>';
    }).join('');
  }

  function viewerShell(L) {
    var list = L.slides.map(function (s, i) {
      return '<li><button class="sl-item" data-i="' + i + '" type="button" title="' + fmt(slideStart(s)) + ' 시작 · ' + fmt(s.duration) + ' 길이">' +
        '<span class="n">' + (i + 1) + '</span><span class="tx">' + esc(s.nav) + '</span>' +
        '<span class="dur">' + fmt(s.duration) + '</span></button></li>';
    }).join('');
    var dur = fullDur(L);
    var start0 = slideStart(L.slides[0]);
    return '' +
      '<div class="viewer-head">' +
        '<div class="left">' +
          '<a class="back-btn" href="#/home">← 강의 목록</a>' +
          '<div class="viewer-title"><div class="k">제' + L.no + '강 · LECTURE 0' + L.no + '</div><h1>' + esc(L.title) + '</h1></div>' +
        '</div>' +
        '<div class="viewer-meta">' +
          '<span class="pill">12장</span><span class="pill white">▶ ' + esc(fmtKo(dur)) + ' · 한 번에 연속 재생</span>' +
          '<a class="pill white" href="' + L.pdf + '" download="미국변호사시험-Torts-제' + L.no + '강.pdf">⬇ 제' + L.no + '강 슬라이드 PDF</a>' +
        '</div>' +
      '</div>' +
      '<div class="vgrid">' +
        '<div class="col-main">' +
          '<div class="stagecard">' +
            '<div class="viewer-stage-wrap" id="fs-container">' +
              '<div class="stage-box">' +
                '<div class="stage is-paused" id="stage" role="button" tabindex="0" aria-label="슬라이드 재생/일시정지">' +
                  '<img id="stage-img" src="' + L.slides[0].src + '" alt="">' +
                  '<span class="stage-count" id="stage-count">1 / 12</span>' +
                  '<div class="stage-play"><span aria-hidden="true">▶</span></div>' +
                  '<div class="stage-paused"><span aria-hidden="true">▶</span></div>' +
                '</div>' +
                '<button class="stage-fs-btn" id="btn-fs-corner" type="button" aria-label="전체 화면" title="전체 화면 (F)">' + FS_ICON_ON + '</button>' +
                '<div class="caption" id="caption"><div class="cue" id="cue"></div></div>' +
                '<div class="fs-done" id="fs-done" role="status"><span>🎉 제' + L.no + '강을 모두 들었습니다!</span><span class="fs-done-actions"><a class="btn" id="fs-done-next" href="#/lec' + Math.min(10, L.no + 1) + '/1">제' + Math.min(10, L.no + 1) + '강 보기 →</a><a class="btn ghost" href="#/home">강의 목록</a></span></div>' +
              '</div>' +
              '<div class="controls" id="controls">' +
                '<div class="progress-row">' +
                  '<span class="t" id="sl-cur">' + fmt(start0) + '</span>' +
                  '<div class="seek-wrap" id="seek-wrap">' +
                    '<div class="seek-ticks" id="seek-ticks" aria-hidden="true">' + tickHtml(L) + '</div>' +
                    '<input class="seek lec" id="slide-seek" type="range" min="0" max="' + dur + '" step="0.05" value="' + start0 + '" aria-label="강의 전체 재생 위치 (12장 경계 눈금)">' +
                  '</div>' +
                  '<span class="t" id="sl-dur">' + fmt(dur) + '</span>' +
                  '<span class="fs-count" id="fs-count" aria-label="슬라이드 번호">1 / 12</span>' +
                '</div>' +
                '<div class="ctl-row">' +
                  '<button class="ctl ic" id="btn-prev" type="button" aria-label="이전 슬라이드">◀</button>' +
                  '<button class="ctl play" id="btn-play" type="button"><span aria-hidden="true">▶</span> 재생</button>' +
                  '<button class="ctl ic" id="btn-next" type="button" aria-label="다음 슬라이드">▶</button>' +
                  '<span class="ctl-spacer"></span>' +
                  '<button class="ctl again" id="btn-again" type="button">↺ 처음부터</button>' +
                  '<button class="ctl cc on" id="btn-cc" type="button" aria-pressed="true" aria-label="자막 표시" title="자막 끄기"><span class="cc-dot" aria-hidden="true"></span>자막</button>' +
                  '<div class="speed-group" role="group" aria-label="재생 속도">' +
                    '<span class="lbl">속도</span>' +
                    '<button class="ctl speed on" data-speed="1" type="button">1.0x</button>' +
                    '<button class="ctl speed" data-speed="1.25" type="button">1.25x</button>' +
                    '<button class="ctl speed" data-speed="1.5" type="button">1.5x</button>' +
                  '</div>' +
                  '<button class="ctl fs" id="btn-fs" type="button" aria-label="전체 화면" aria-pressed="false" title="전체 화면 (F)">' + FS_ICON_ON + '<span>전체 화면</span></button>' +
                '</div>' +
              '</div>' +
            '</div>' +
            '<div class="nownext"><span id="now-now">지금 · <b></b></span><span class="nxt" id="now-next"></span></div>' +
            '<div class="jump-chips" id="jump-chips" role="group" aria-label="슬라이드 바로가기">' + L.slides.map(function (s2, i) {
              return '<button type="button" class="jchip" data-i="' + i + '" title="' + (i + 1) + '장 · ' + esc(s2.nav) + '">' + (i + 1) + '</button>';
            }).join('') + '</div>' +
          '</div>' +
          '<div class="done-banner" id="done-banner"><span>🎉 제' + L.no + '강을 모두 들었습니다!</span><span style="display:flex;gap:8px;flex-wrap:wrap;"><a class="btn" id="done-next" href="#/lec' + Math.min(10, L.no + 1) + '/1">다음 강의 보기 →</a><a class="btn" href="#/home" style="background:#fff;color:#0d7a4b;border-color:#a9dfc2;">강의 목록</a></span></div>' +
        '</div>' +
        '<aside class="side">' +
          '<div class="side-head"><b>슬라이드 목록</b><span class="cnt" id="side-cnt">12장</span></div>' +
          '<div class="side-search"><input id="side-q" type="search" placeholder="슬라이드 검색 — 제목·자막" aria-label="이 강의 슬라이드 검색" autocomplete="off"><span class="scnt" id="side-q-cnt"></span></div>' +
          '<ol class="side-list" id="side-list">' + list + '</ol>' +
          '<div class="side-foot"><span>진도 <b id="side-done">0</b> / 12</span><span class="bar"><i id="side-bar" style="width:0%"></i></span><a href="#/home">목록으로</a></div>' +
        '</aside>' +
      '</div>';
  }

  function renderViewer(lecNo, slideIdx) {
    state.view = 'viewer'; state.lec = lecNo;
    var L = lecOf(lecNo);
    state.slide = slideIdx; state.slideRendered = -1; state.cueIdx = -1; state.dragging = false; state.lastPosSent = -1;
    document.title = '제' + L.no + '강 ' + L.title + ' — 미국 변호사시험 Torts 6강';
    app.innerHTML = viewerShell(L);
    attachViewerEvents(L);
    refreshSideState();
    ensureTrack(L);
    var t = slideStart(L.slides[slideIdx]);
    if (state.loadedLec === L.no && audio.readyState >= 1) {
      state.pendingSeek = null;
      try { audio.currentTime = t; } catch (e) {}
    } else {
      state.pendingSeek = t;
    }
    setSpeed(state.speed);
    setupMediaSession(L);
    syncAt(t, { forceSlide: true, persist: true });
    syncPlayUI();
    applyCcUI();
    updateFsUI();
  }

  function attachViewerEvents(L) {
    var stage = document.getElementById('stage');
    stage.addEventListener('click', togglePlay);
    stage.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); togglePlay(); } });
    document.getElementById('btn-play').addEventListener('click', togglePlay);
    document.getElementById('btn-prev').addEventListener('click', function () { if (state.slide > 0) goSlide(state.slide - 1); });
    document.getElementById('btn-next').addEventListener('click', function () { if (state.slide < L.slides.length - 1) goSlide(state.slide + 1); });
    document.getElementById('btn-again').addEventListener('click', restartLecture);
    document.getElementById('btn-fs').addEventListener('click', toggleFullscreen);
    document.getElementById('btn-fs-corner').addEventListener('click', function (e) { e.stopPropagation(); enterFullscreen(); });
    document.getElementById('btn-cc').addEventListener('click', toggleCc);
    var speeds = document.querySelectorAll('.ctl.speed');
    for (var i = 0; i < speeds.length; i++) {
      speeds[i].addEventListener('click', function () { setSpeed(parseFloat(this.dataset.speed)); });
    }
    var seek = document.getElementById('slide-seek');
    seek.addEventListener('input', function () {
      state.dragging = true;
      syncAt(parseFloat(seek.value), { preview: true });
    });
    seek.addEventListener('change', function () {
      state.dragging = false;
      seekTo(parseFloat(seek.value));
    });
    var listEl = document.getElementById('side-list');
    listEl.addEventListener('click', function (e) {
      var btn = e.target.closest('.sl-item'); if (!btn) return;
      var idx = parseInt(btn.dataset.i, 10);
      if (idx === state.slide) { togglePlay(); return; }
      goSlide(idx);
    });
    var chipsEl = document.getElementById('jump-chips');
    if (chipsEl) chipsEl.addEventListener('click', function (e) {
      var chip = e.target.closest('.jchip'); if (!chip) return;
      goSlide(parseInt(chip.dataset.i, 10));
    });
    var sq = document.getElementById('side-q');
    if (sq) {
      sq.addEventListener('input', function () { filterSide(sq.value); });
      sq.addEventListener('keydown', function (e) {
        if (e.key !== 'Enter') return;
        e.preventDefault();
        var first = document.querySelector('#side-list li:not([style*="display: none"]) .sl-item');
        if (first) goSlide(parseInt(first.dataset.i, 10));
      });
    }
  }

  function filterSide(q) {
    var L = lecOf(state.lec); if (!L) return;
    q = (q || '').trim().toLowerCase();
    var items = document.querySelectorAll('#side-list .sl-item');
    var shown = 0;
    for (var k = 0; k < items.length; k++) {
      var s = L.slides[k];
      var ok = !q || (s.nav + ' ' + s.narration + ' ' + s.id).toLowerCase().indexOf(q) >= 0;
      items[k].parentElement.style.display = ok ? '' : 'none';
      if (ok) shown++;
    }
    var cnt = document.getElementById('side-q-cnt'); if (cnt) cnt.textContent = q ? (shown + '장') : '';
    var sc = document.getElementById('side-cnt'); if (sc) sc.textContent = q ? (shown + ' / ' + L.slides.length + '장') : (L.slides.length + '장');
  }

  function refreshSideState() {
    var L = lecOf(state.lec); var d = store.done[String(state.lec)] || {};
    var items = document.querySelectorAll('#side-list .sl-item');
    for (var k = 0; k < items.length; k++) {
      var sid = L.slides[k].id;
      items[k].classList.toggle('done', !!d[sid]);
      var old = items[k].querySelector('.ok');
      if (d[sid] && !old) { var sp = document.createElement('span'); sp.className = 'ok'; sp.textContent = '✓'; items[k].insertBefore(sp, items[k].querySelector('.dur')); }
      if (!d[sid] && old) old.remove();
    }
    var chips = document.querySelectorAll('#jump-chips .jchip');
    for (var c2 = 0; c2 < chips.length; c2++) chips[c2].classList.toggle('done', !!d[L.slides[c2].id]);
    var n = doneCount(state.lec);
    var sd = document.getElementById('side-done'); if (sd) sd.textContent = n;
    var sb = document.getElementById('side-bar'); if (sb) sb.style.width = Math.round(n / L.slides.length * 100) + '%';
  }

  /* ---------- keyboard ---------- */
  document.addEventListener('keydown', function (e) {
    // Esc: 전체 화면 종료 (네이티브 전체 화면은 브라우저가 먼저 처리할 수도 있음)
    if (e.key === 'Escape' && fs.active) { e.preventDefault(); exitFullscreen(); return; }
    if (state.view !== 'viewer') return;
    var t = (e.target && e.target.tagName) || '';
    if (t === 'INPUT' || t === 'TEXTAREA' || t === 'SELECT') return;
    if ((e.key === 'f' || e.key === 'F') && !e.ctrlKey && !e.metaKey && !e.altKey) {
      e.preventDefault(); toggleFullscreen(); return;
    }
    if (e.key === ' ' || e.code === 'Space') {
      if (t === 'BUTTON' || t === 'A') return; // let buttons handle their own space
      e.preventDefault(); togglePlay();
    } else if (e.key === 'ArrowRight') {
      var L = lecOf(state.lec); if (state.slide < L.slides.length - 1) goSlide(state.slide + 1);
    } else if (e.key === 'ArrowLeft') {
      if (state.slide > 0) goSlide(state.slide - 1);
    }
  });

  /* ---------- boot ---------- */
  route();
})();
