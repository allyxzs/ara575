
"""Interface-objeto: tela de transmissão com chat ao lado e botão AO VIVO."""

PAGINA = """<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<title>ARA 575 · Streaming &amp; Lives</title><style>
body{margin:0;background:#0b0b10;font-family:Verdana,sans-serif;color:#f0f0f5}
main{max-width:1020px;margin:24px auto;padding:0 16px;display:grid;grid-template-columns:1.9fr 1fr;gap:16px}
.tela{background:#171722;border-radius:10px;overflow:hidden;box-shadow:0 14px 34px rgba(0,0,0,.6)}
.video{aspect-ratio:16/9;background:radial-gradient(circle at 50% 42%,#3a2a5a,#171722 72%);display:flex;flex-direction:column;align-items:center;justify-content:center;position:relative;text-align:center;padding:16px}
.aovivo{position:absolute;top:14px;left:14px;background:#e63946;color:#fff;font-weight:bold;padding:4px 12px;border-radius:4px;letter-spacing:2px;animation:pulsa 1.4s infinite}
@keyframes pulsa{50%{opacity:.45}}
.espectadores{position:absolute;top:14px;right:14px;background:rgba(0,0,0,.55);padding:4px 10px;border-radius:4px;font-size:13px}
.video h1{margin:0;font-size:27px}.video p{color:#c9c4dd}
button{background:#e63946;color:#fff;border:0;border-radius:6px;padding:12px 20px;font-size:16px;font-weight:bold;cursor:pointer}
.embaixo{padding:16px 20px;line-height:1.6;font-size:15px}
.chat{background:#12121a;border:1px solid #2a2a3a;border-radius:10px;display:flex;flex-direction:column;overflow:hidden}
.chat h2{font-size:14px;letter-spacing:2px;margin:0;padding:13px 16px;border-bottom:1px solid #2a2a3a;color:#a79fd0}
.mensagens{padding:12px 16px;font-size:14px;line-height:1.9;flex:1}
.mensagens b{color:#8fd0ff}.mensagens .mod{color:#ffb3ba}
small{color:#8a86a0}
@media(max-width:800px){main{grid-template-columns:1fr}}
</style></head><body><main>
<section class="tela"><div class="video">
<span class="aovivo">● AO VIVO</span><span class="espectadores" id="esp">— assistindo</span>
<h1>ARA 575 · Streaming &amp; Lives</h1>
<p>Lives, chat, clipes e crescimento do canal — registrados por você, sem plataforma no meio.</p>
<button id="rodar">▶ Entrar na demo</button></div>
<div class="embaixo" id="resumo"><small>Local e privado (127.0.0.1:5750). Clique para carregar o resumo da demo.</small></div>
</section>
<aside class="chat"><h2>CHAT DA LIVE</h2><div class="mensagens" id="chat">
<div><b>mod_lua:</b> bem-vindos à demo!</div>
<div><b>pedro_joga:</b> esse canal só cresce</div>
<div><span class="mod"><b>mod_lua:</b></span> clipe novo no ar</div>
</div></aside>
</main><script>
document.getElementById("rodar").onclick=async()=>{
 const r=await (await fetch("/api/demo")).json();
 esp.textContent=r.pico.toLocaleString("pt-BR")+" de pico";
 resumo.innerHTML="<b>"+r.canal+"</b> · "+r.total_lives+" lives · "+String(r.horas_ao_vivo).replace(".",",")+"h ao vivo<br>"+
 "Pico <b>"+r.pico.toLocaleString("pt-BR")+"</b> · média ponderada <b>"+r.media_ponderada.toLocaleString("pt-BR")+"</b> · retenção "+Math.round(r.retencao_pico_media*100)+"%<br>"+
 "Seguidores "+r.seguidores_inicio.toLocaleString("pt-BR")+" → <b>"+r.seguidores_fim.toLocaleString("pt-BR")+"</b> (+"+String(r.crescimento_pct).replace(".",",")+"%)<br>"+
 "Clipes: "+r.clipes.map(c=>c.titulo+" ("+c.visualizacoes.toLocaleString("pt-BR")+")").join(" · ");
 chat.innerHTML+=r.lives.map(l=>"<div><b>registro:</b> "+l.data+" — "+l.titulo+" (pico "+l.pico.toLocaleString("pt-BR")+")</div>").join("");
};
</script></body></html>"""
