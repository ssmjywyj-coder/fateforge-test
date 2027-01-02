// FATE FORGE: 로비에서 아무 창도 없을 때만 다른 게임을 알려요
(()=>{const C=window.Capacitor;if(!C||!C.isNativePlatform||!C.isNativePlatform())return;const AL=C.registerPlugin('AppLauncher'),$=i=>document.getElementById(i);
PROMO.host({me:'ff',list:'https://ssmjywyj-coder.github.io/fateforge-test/promo.json',ios:C.getPlatform()==='ios',
 lobby:()=>{const h=$('homeScreen'),o=$('overlay'),s=$('cSheet');return!!(h&&h.checkVisibility&&h.checkVisibility()&&(!o||o.hidden)&&(!s||s.hidden)&&!document.querySelector('dialog[open]')&&!document.documentElement.classList.contains('ffBoot'))},
 lang:()=>{try{return ffLanguage}catch(e){return 'ko'}},kid:()=>false,can:async u=>(await AL.canOpenUrl({url:u})).value,go:u=>window.open(u,'_blank')})})();
