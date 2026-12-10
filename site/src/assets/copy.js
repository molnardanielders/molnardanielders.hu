document.addEventListener('click',function(e){
  var b=e.target.closest('[data-copy]');if(!b)return;
  var el=document.getElementById(b.getAttribute('data-copy'));if(!el)return;
  var t=el.textContent,label=b.textContent;
  function done(){b.textContent=b.getAttribute('data-ok');b.classList.add('ok');setTimeout(function(){b.textContent=label;b.classList.remove('ok')},2500)}
  function fallback(){var a=document.createElement('textarea');a.value=t;a.setAttribute('readonly','');a.style.position='fixed';a.style.opacity='0';document.body.appendChild(a);a.select();var ok=false;try{ok=document.execCommand('copy')}catch(x){}document.body.removeChild(a);if(ok)done();else{b.textContent=b.getAttribute('data-fail');var r=document.createRange();r.selectNodeContents(el);var s=getSelection();s.removeAllRanges();s.addRange(r)}}
  if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(t).then(done,fallback)}else fallback();
});
// Régi hivatkozások (/levelezes/#t01–#t08): az 1. írás a témaoldalon #p1-t01… azonosítóval szerepel.
(function(){var h=location.hash;if(/^#t0[1-8]$/.test(h)&&{'/levelezes/':1,'/en/correspondence/':1}[location.pathname])location.replace(location.pathname+'#p1-'+h.slice(1))})();
