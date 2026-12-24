/* GINGPAI: restaura a descrição original (o filtro da vitrine remove vídeo, script e layout). */
(function(){
  if(window.__gpDesc)return;window.__gpDesc=1;
  var BASE='https://raw.githubusercontent.com/JotaJunior10/gingpai-imagens/main/_gp/desc/';
  function txt(el){var c=el.cloneNode(true);var x=c.querySelectorAll('script,style');for(var i=0;i<x.length;i++)x[i].parentNode.removeChild(x[i]);return (c.textContent||'').toLowerCase().replace(/[^a-z0-9à-ú]/g,'');}
  function go(){
    var R=document.getElementById('gp-landing');if(!R||R.getAttribute('data-gp-ok'))return;
    var pid=window.LS&&LS.product&&LS.product.id;if(!pid)return;
    var box=R.closest('.js-product-description,.product-description,.user-content')||R.parentNode;
    fetch(BASE+pid+'.html',{cache:'no-cache'}).then(function(r){return r.ok?r.text():null}).then(function(h){
      if(!h)return;
      var t=document.createElement('div');t.innerHTML=h;
      if(txt(t)!==txt(box)){console.warn('[gp] descrição da loja difere da guardada; mantida a da loja');return;}
      box.innerHTML=h;
      var s=box.querySelectorAll('script');
      for(var i=0;i<s.length;i++){var n=document.createElement('script');if(s[i].type)n.type=s[i].type;n.text=s[i].text;s[i].parentNode.replaceChild(n,s[i]);}
      var R2=document.getElementById('gp-landing');if(R2)R2.setAttribute('data-gp-ok','1');
    }).catch(function(e){console.warn('[gp]',e);});
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();
