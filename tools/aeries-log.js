/* Aeries roll logger (Chris 2026-12-10, LOCKED).
   Runs INSIDE the Aeries Class Attendance tab (santamariajuhsd.aeries.net/teacher/TeacherAttendance.aspx)
   on Mr. Silva's MacBook Air Chrome. Claude loads it with one call:
     fetch('https://www.creativesilva.com/tools/aeries-log.js').then(r=>r.text()).then(eval)
   Data comes from the AERIES-DATA line of the Equipment Manager "Aeries Handoff" markdown:
     {"date":"12/10/2026","p":{"01":[["377300","A"],["377794","T"]],"02":[]},"draft":[]}
   Per period:  silvaAeries.go(date, period)  -> 'ready' or 'loading' (page posts back; call again after load)
                silvaAeries.apply(list)       -> ticks each [studentId, code]; empty list = submit all present
                (reload) silvaAeries.check(list) -> confirms marks stuck + Aeries "missing" banner
   Codes: A = Absent, T = Tardy under 30 min, L = Late 30+ min. Never unticks. Matches by student ID only. */
(function(){
  var RPT='ctl00_MainContent_attendanceBySchool_ctl00_subTeacherAttendaceBySchool_';
  function sel(end){ return [].slice.call(document.querySelectorAll('select')).filter(function(s){ return s.id.slice(-end.length)===end; })[0]; }
  function rows(){ return [].slice.call(document.querySelectorAll('tr')).filter(function(r){ return !r.querySelector('tr') && r.querySelector('span.AttendanceSection'); }); }
  function rowFor(sid){ return rows().filter(function(r){ var c=r.children; for(var i=0;i<4&&i<c.length;i++){ if(c[i].textContent.trim()===String(sid)) return true; } return false; })[0]; }
  function marksOf(r){ return [].slice.call(r.querySelectorAll('span.AttendanceSection input')).filter(function(i){ return i.checked; }).map(function(i){ return i.parentElement.getAttribute('data-cd'); }); }
  function banner(){ var m=(document.body.innerText.match(/Attendance is missing[^\n]*/)||[''])[0]; return m||'none'; }
  function pnum(p){ return String(parseInt(p,10)); }
  function wait(ms){ return new Promise(function(r){ setTimeout(r,ms); }); }
  function status(){
    var d=sel('ddlDate'), p=sel('PeriodList');
    return { date: d?d.options[d.selectedIndex].text:'?', period: p?p.options[p.selectedIndex].text.split(' ')[0]:'?',
             section: (document.body.innerText.match(/(CTE [^\n]*?|Digital Arts[^\n]*?)\(\d+\)/)||[''])[0], students: rows().length, missing: banner() };
  }
  function go(date, period){
    var d=sel('ddlDate'), p=sel('PeriodList');
    if(!d||!p) return 'not-on-attendance-page';
    if(d.options[d.selectedIndex].text!==date){
      var di=[].slice.call(d.options).findIndex(function(o){ return o.text===date; }); if(di<0) return 'date-not-found';
      d.selectedIndex=di; d.dispatchEvent(new Event('change',{bubbles:true})); return 'loading-date';
    }
    var want=pnum(period), cur=p.options[p.selectedIndex].text.split(' ')[0];
    if(cur===want) return 'ready';
    var pi=[].slice.call(p.options).findIndex(function(o){ return o.text.split(' ')[0]===want; }); if(pi<0) return 'period-not-found';
    p.selectedIndex=pi; p.dispatchEvent(new Event('change',{bubbles:true})); return 'loading';
  }
  async function apply(list){
    var out=[], s=status();
    if(!s.students) return {result:'NOT ON A CLASS ROSTER (logged out?)', status:s};
    if(!list||!list.length){
      var b=[].slice.call(document.querySelectorAll('input,button,a,span,div')).filter(function(e){ return e.offsetParent!==null && e.children.length===0 && /Unmarked Students Are Present/i.test(e.value||e.textContent); })[0];
      if(!b) return {period:s.period, result:'no-exceptions: submit button not visible (already submitted?)', missing:s.missing};
      b.click(); return {period:s.period, result:'clicked Submit Attendance/Unmarked Students Are Present'};
    }
    for(var k=0;k<list.length;k++){
      var sid=list[k][0], cd=list[k][1], r=rowFor(sid);
      if(!r){ out.push(sid+' NOT FOUND'); continue; }
      var name=(r.textContent.match(/[A-Z][^\d\n]*,\s*[^\d\n]+?(?=\s{2,}|\s\d)/)||[''])[0].trim();
      var box=r.querySelector('span.AttendanceSection[data-cd="'+cd+'"] input');
      if(!box){ out.push(sid+' '+name+' NO BOX '+cd); continue; }
      if(box.checked){ out.push(sid+' '+name+' '+cd+' (already)'); continue; }
      box.click(); await wait(900);
      out.push(sid+' '+name+' '+cd+(box.checked?'':' (CLICK DID NOT STICK)'));
    }
    return {period:s.period, date:s.date, section:s.section, marked:out};
  }
  function check(list){
    var s=status(), want={}, bad=[], extra=[];
    (list||[]).forEach(function(x){ want[x[0]]=x[1]; });
    rows().forEach(function(r){
      var sid=''; for(var i=0;i<4;i++){ var t=(r.children[i]||{}).textContent; if(t&&/^\d{6}$/.test(t.trim())){ sid=t.trim(); break; } }
      var m=marksOf(r).join('');
      if(want[sid]){ if(m.indexOf(want[sid])<0) bad.push(sid+' wants '+want[sid]+' has '+(m||'none')); }
      else if(m) extra.push(sid+' has '+m);
    });
    return {period:s.period, date:s.date, ok:(s.students>0 && !bad.length), students:s.students, wrong:bad, otherMarks:extra, missing:s.missing};
  }
  window.silvaAeries={status:status, go:go, apply:apply, check:check};
  return 'silvaAeries ready';
})();
