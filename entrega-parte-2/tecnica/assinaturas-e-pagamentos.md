---
document_id: "DOC-PI-05-STARUP-8F4DA51F488F"
title: "Assinaturas, monetização e integração financeira"
version: "2.0.0"
status: "Em revisão"
created_at: "2026-12-02"
updated_at: "2026-12-02"
authors:
  - name: "João Pedro"
    role: "CTO / Líder Técnico"
  - name: "Luís Augusto"
    role: "Desenvolvedor Backend"
  - name: "Victor Torres"
    role: "Desenvolvedor Frontend"
  - name: "Marlio Ramos"
    role: "Líder de Documentação"
  - name: "Guilherme Ramos"
    role: "Líder de UX/UI e Desenvolvedor Backend"
  - name: "Giseli Felix"
    role: "Apresentação, Apoio Geral, Figma e Documentação"
domain: "Matchmaking e validação comercial de startups"
tech_stack: ["HTML", "CSS", "JavaScript", "PWA", "Python", "Django", "Django REST Framework", "PostgreSQL", "Redis (conforme configuração)", "Git", "GitHub", "pytest", "Node.js", "Vercel", "Render", "Matchmaking por regras", "Simulação de contratação"]
compliance_standards: ["IEEE 830", "ISO/IEC 25010", "RESTful OpenAPI 3.0"]
project_id: "PI-05-STARUP"
product_version: "2.0"
document_type: "ENTREGA"
source_scope: "Consolidação documental; evidências e limites no conteúdo"
---

# Assinaturas, monetização e integração financeira

[Modelo de negócio](../negocio/modelo-de-monetizacao.md) · [Inspeção do GitHub](inspecao-github.md)

## Implementado na main

O [PR #2](https://github.com/starup-pi/starup-frontend/pull/2) acrescenta a rota `#assinaturas` e prévia de contratação. O [código](https://github.com/starup-pi/starup-frontend/blob/69bcf9498230057f317dd6ae0dd93ed4d704fed5/app.js#L508-L551) indica explicitamente: não há chamada de API, cobrança nem contrato persistido. O formulário exige confirmação e apresenta resultado de simulação. Não é checkout real.

| Modalidade | Valor | Repasse StarUP | Repasse startup |
|---|---:|---:|---:|
| Acesso básico | R$ 0,00 | — | — |
| Piloto de 30–45 dias | R$ 19,90 | R$ 7,99 | R$ 11,91 |
| Continuidade opcional | R$ 34,90/mês | R$ 8,73 | R$ 26,17 |

Comissão mensal: 25%, arredondada para centavos; saldo residual. Valores comerciais brutos, não transações observadas. Continuidade só após consentimento expresso. Aporte 50/50 é hipótese sujeita a acordo e avaliação jurídica, fora da projeção-base; não representa participação societária.

## Contrato futuro proposto — não criar rotas fictícias no OpenAPI publicado

| Controle | Critério de aceite |
|---|---|
| Gateway sandbox | Identificar fornecedor e versão; não usar cartão ou cobrança real |
| Pedido e autorização | Identificador único, titular, preço e consentimento versionado persistidos |
| Confirmação | Webhook autenticado, idempotência, estados pendente/pago/falhou/estornado |
| Recorrência | Opt-in após aprovação do piloto; cancelamento e falha de renovação |
| Split e conciliação | Valores em centavos, taxas explícitas, logs sem segredos e conciliação com extrato sandbox |
| Estorno | Registrar autorização e estado final; impedir duplicidade de repasse |
| Segurança | Não armazenar dados de cartão; privilégios mínimos, proteção de credenciais e revisão LGPD |

A integração foi informada pela equipe; não encontramos gateway, credenciais, modelos financeiros nem endpoints correspondentes na main do backend. Nenhum pagamento real foi executado nesta revisão. O aceite exige evidências de sandbox vinculadas a versão do código, caso de teste e resultado.
