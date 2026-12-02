// Pricing preview only: no API calls, payment collection or persistent contract.
const subscriptionOptions = {
  test: { name: "Teste de uma solução", price: "R$ 19,90 · pagamento único", startup: "R$ 11,91", platform: "R$ 7,99" },
  monthly: { name: "Continuidade do serviço", price: "R$ 34,90 por mês", startup: "R$ 26,17", platform: "R$ 8,73" },
};
let subscriptionPreview = null;
function showSubscriptionPreview(plan) {
  if (!Object.hasOwn(subscriptionOptions, plan)) return;
  subscriptionPreview = plan;
  const option = subscriptionOptions[plan], monthly = plan === "monthly";
  $("subscription-preview-form").reset();
  $("subscription-preview-form").hidden = false;
  $("subscription-result").hidden = true;
  $("subscription-dialog-title").textContent = "Confira sua escolha";
  $("subscription-summary-name").textContent = option.name;
  $("subscription-summary-price").textContent = option.price;
  $("subscription-summary-startup").textContent = option.startup;
  $("subscription-summary-platform").textContent = option.platform;
  $("subscription-duration-field").hidden = monthly;
  $("subscription-duration").disabled = monthly;
  $("subscription-monthly-note").hidden = !monthly;
  $("subscription-consent-text").textContent = monthly
    ? "Entendi que, em uma contratação real, a continuidade de R$ 34,90 por mês exige minha aprovação após o teste. Esta é apenas uma simulação."
    : "Entendi que o teste custa R$ 19,90 uma única vez e não vira assinatura automaticamente. Esta é apenas uma simulação.";
  showDialog($("subscription-dialog"));
}
document.querySelectorAll("[data-subscription-plan]").forEach((button) => {
  button.addEventListener("click", () => showSubscriptionPreview(button.dataset.subscriptionPlan));
});
$("subscription-preview-form").addEventListener("submit", (event) => {
  event.preventDefault();
  if (!subscriptionPreview || !$("subscription-consent").checked) return;
  const monthly = subscriptionPreview === "monthly";
  $("subscription-result-text").textContent = monthly
    ? "Você simulou a continuidade do serviço por R$ 34,90 por mês, após aprovação do teste."
    : `Você simulou um teste de ${$("subscription-duration").value} dias por R$ 19,90, em pagamento único.`;
  $("subscription-preview-form").hidden = true;
  $("subscription-result").hidden = false;
  $("subscription-dialog-title").textContent = "Simulação concluída";
  $("subscription-result").querySelector("button").focus();
});
$("subscription-dialog").addEventListener("close", () => {
  subscriptionPreview = null;
  $("subscription-preview-form").reset();
});
