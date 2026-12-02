// Isolated execution of the public app.js excerpt, DOM doubles only.
// Source: starup-pi/starup-frontend@69bcf9498230057f317dd6ae0dd93ed4d704fed5
// app.js lines 508-553, retrieved 2026-12-02; no real browser/API/gateway.
const test = require('node:test');
const assert = require('node:assert/strict');
const {readFileSync} = require('node:fs');
const {join} = require('node:path');
const vm = require('node:vm');
const source = readFileSync(join(__dirname, 'assinaturas-trecho-publicado.js'), 'utf8');
function fixture() {
  const nodes = new Map();
  let dialogCount=0, focusCount=0, networkCount=0, resetCount=0;
  const $ = id => {
    if(!nodes.has(id)) nodes.set(id,{hidden:false,disabled:false,checked:false,value:'30',textContent:'',events:{},addEventListener(k,fn){this.events[k]=fn;},reset(){resetCount++;$('subscription-consent').checked=false;$('subscription-duration').value='30';},querySelector(){return {focus(){focusCount++;}}}});
    return nodes.get(id);
  };
  const buttons=['test','monthly'].map(subscriptionPlan=>({dataset:{subscriptionPlan},addEventListener(k,fn){this[k]=fn;}}));
  const net=()=>{networkCount++;throw Error('network not allowed in isolated test');};
  const ctx=vm.createContext({$,document:{querySelectorAll:()=>buttons},showDialog:()=>{dialogCount++;},fetch:net,api:net});
  vm.runInContext(source,ctx);
  const click=plan=>buttons[plan==='test'?0:1].click();
  const submit=()=>{let prevented=false;$('subscription-preview-form').events.submit({preventDefault(){prevented=true;}});assert.equal(prevented,true);};
  const close=()=>$('subscription-dialog').events.close();
  return {$,ctx,click,submit,close,counts:()=>({dialogCount,focusCount,networkCount,resetCount})};
}
test('Teste: preço, comissão, repasse e duração',()=>{const f=fixture();f.click('test');assert.equal(f.$('subscription-summary-price').textContent,'R$ 19,90 · pagamento único');assert.equal(f.$('subscription-summary-startup').textContent,'R$ 11,91');assert.equal(f.$('subscription-summary-platform').textContent,'R$ 7,99');assert.equal(f.$('subscription-duration-field').hidden,false);assert.equal(f.$('subscription-duration').disabled,false);assert.equal(f.$('subscription-monthly-note').hidden,true);assert.match(f.$('subscription-consent-text').textContent,/não vira assinatura automaticamente/);});
test('Mensal: preço e divisão, sem duração de piloto',()=>{const f=fixture();f.click('monthly');assert.equal(f.$('subscription-summary-price').textContent,'R$ 34,90 por mês');assert.equal(f.$('subscription-summary-startup').textContent,'R$ 26,17');assert.equal(f.$('subscription-summary-platform').textContent,'R$ 8,73');assert.equal(f.$('subscription-duration-field').hidden,true);assert.equal(f.$('subscription-duration').disabled,true);assert.equal(f.$('subscription-monthly-note').hidden,false);assert.match(f.$('subscription-consent-text').textContent,/exige minha aprovação/);});
test('Plano inválido não abre modal',()=>{const f=fixture();vm.runInContext('showSubscriptionPreview("invalid")',f.ctx);assert.equal(f.counts().dialogCount,0);assert.equal(vm.runInContext('subscriptionPreview',f.ctx),null);});
test('Sem consentimento não conclui',()=>{const f=fixture();f.click('test');f.submit();assert.equal(f.$('subscription-result').hidden,true);assert.equal(f.$('subscription-preview-form').hidden,false);assert.equal(f.counts().focusCount,0);});
for(const days of ['30','45']) test(`Simulação piloto de ${days} dias`,()=>{const f=fixture();f.click('test');f.$('subscription-duration').value=days;f.$('subscription-consent').checked=true;f.submit();assert.equal(f.$('subscription-result-text').textContent,`Você simulou um teste de ${days} dias por R$ 19,90, em pagamento único.`);assert.equal(f.$('subscription-preview-form').hidden,true);assert.equal(f.$('subscription-result').hidden,false);assert.equal(f.counts().focusCount,1);assert.equal(f.counts().networkCount,0);});
test('Simulação mensal explícita sem API',()=>{const f=fixture();f.click('monthly');f.$('subscription-consent').checked=true;f.submit();assert.match(f.$('subscription-result-text').textContent,/R\$ 34,90 por mês, após aprovação do teste/);assert.equal(f.$('subscription-dialog-title').textContent,'Simulação concluída');assert.equal(f.counts().networkCount,0);});
test('Fechar limpa escolha e consentimento',()=>{const f=fixture();f.click('test');f.$('subscription-consent').checked=true;f.close();assert.equal(vm.runInContext('subscriptionPreview',f.ctx),null);assert.equal(f.$('subscription-consent').checked,false);f.submit();assert.equal(f.$('subscription-result').hidden,true);});
test('Reabrir outro plano exige novo consentimento',()=>{const f=fixture();f.click('test');f.$('subscription-consent').checked=true;f.submit();f.click('monthly');assert.equal(f.$('subscription-consent').checked,false);assert.equal(f.$('subscription-result').hidden,true);f.submit();assert.equal(f.$('subscription-result').hidden,true);assert.equal(f.counts().networkCount,0);});
test('Divisão monetária conserva centavos',()=>{const f=fixture();const cents=s=>Number(s.match(/\d+,\d{2}/)[0].replace(',',''));for(const [plan,total] of [['test',1990],['monthly',3490]]){f.click(plan);assert.equal(cents(f.$('subscription-summary-startup').textContent)+cents(f.$('subscription-summary-platform').textContent),total);}});
