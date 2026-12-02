---
document_id: "DOC-PI-05-STARUP-7642AA431C1B"
title: "Validação complementar e plano de fechamento — 02/12/2026"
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
source_scope: "Verificações reais de baseline, comparação GitHub e procedimentos pendentes"
---

# Validação complementar — StarUP 2.0 | 02/12/2026

[← Relatório de testes de 01/12](../relatorio-de-execucao-dos-testes.md) · [Entrega](../../README.md) · [Matriz da rubrica](../../docs-as-code/matriz-da-rubrica.md)

## Resultados desta rodada

Mantemos os 302 testes locais aprovados de 01/12/2026 (257 backend + 45 frontend) e as 37 evidências históricas. As verificações abaixo são novas, em escopo diferente; não são somadas àquela suíte como uma execução única.

| ID | Verificação | Resultado observado | Registro |
| --- | --- | --- | --- |
| VC-01 | Node 22.16.0; frontend histórico, commit 14855eb5719f78cb9c4e37f1fb28173b7f841e01 | 30/30 testes aprovados | [TAP original](frontend.tap) |
| VC-02 | Python 3.13.5; extração AST e execução isolada das duas funções puras originais de matchmaking | 8/8 verificações aprovadas; setor, avaliações, entregas, limites, selo, monotonicidade e desempate | [Log](score.log) · [Script](verificar_baseline.py) |
| VC-03 | GitHub: comparação das branches main com commits de referência | Backend idêntico; frontend 2 commits à frente; permissão de leitura | [Comparação](comparacao-github.json) |
| VC-04 | 10 GET públicos em URLs do frontend e API | 10 bloqueados por conectividade; não recebemos status HTTP. Não concluímos indisponibilidade do serviço. | [JSON](publicacao.json) · [Script](verificar_publicacao.py) |
| VC-05 | Coleta pytest e navegador Chromium local | Coleta bloqueada por ausência de Django; navegador bloqueado pela política do ambiente. Nenhum teste integrado novo concluído. | [Backend](backend-coleta.log) · [Navegador](navegador.log) |

## Achados de arquitetura verificáveis

A branch main do backend é idêntica ao commit histórico `e2093451db2893da1ceda861584b6fdc2cd0f3b3` consultado via GitHub. No arquivo [profiles/models.py](https://github.com/starup-pi/starup-backend/blob/e2093451db2893da1ceda861584b6fdc2cd0f3b3/src/starup_backend/profiles/models.py), StartupProfile contém user, name, description, website e category; InvestorProfile contém user e alias. Não há campos explícitos de tese, faixa de investimento, localização ou estágio nesses modelos. O arquivo [matchmaking.py](https://github.com/starup-pi/starup-backend/blob/e2093451db2893da1ceda861584b6fdc2cd0f3b3/src/starup_backend/matchmaking.py) calcula pontuação por setor (25%), avaliação (35%), entregas (25%) e maturidade (15%); a vitrine do investidor usa setor constante. Isso é ranking explicável por regras, não demonstra treinamento de ML. A conexão bilateral e os eventos financeiros não estão demonstrados no contrato de referência de 32 operações.

A equipe informou implementação de ML e integração de pagamentos na versão mais recente. Não recebemos o código correspondente nem comprovantes de deploy/execução; mantemos a distinção entre relato de implementação e verificação independente. A comparação GitHub não comprova qual commit está publicado em Vercel/Render. As mudanças locais relatadas em 01/12 não foram encontradas como novos commits na main do backend; o frontend possui dois commits posteriores e a suite de 30 casos executada nesta rodada corresponde à cópia histórica, não à main atual.

## Fechamento dos 29 requisitos não plenamente comprovados

A [matriz de complementação](matriz-29-complementos.csv) contém todos os 21 requisitos parciais e 8 sem comprovação suficiente, com critérios e responsáveis sugeridos. Os resultados observados de aceite e respectivos anexos devem ser preenchidos somente após execução. VC-02 comprova o cálculo isolado, não o fluxo investidor–startup, ML treinado ou o aceite total de RUB-05-08. Não alteramos indevidamente as classificações anteriores nem a contagem histórica de 37 evidências.

### Prioridade máxima: matchmaking bilateral (25%)

Em ambiente isolado, cadastrar duas startups e dois investidores de teste com dados contrastantes; verificar campos persistidos (segmento, estágio, localização, capital, tese, faixa e interesses). Testar filtros individualmente e combinados. Confirmar score e ranking comparando perfis; manifestar interesse, testar duplicidade e autorização, aceitar/recusar conforme regra implementada, criar match e consultar os estados após nova sessão. Se os recursos não estiverem no código atual, implementar modelo, migrações, validações, API, UI, testes e revisão da equipe antes de homologar. Não confundir propostas do cliente com interesse do investidor. Preservar a identidade privada e consentimento dos investidores. Proposta de complementação técnica: campos de investimento, entidade de interesse única por par e direção, entidade de conexão com histórico e transações, consultas autorizadas e testes de concorrência; os nomes e contratos definitivos dependem de aprovação da equipe.

### Dashboard, governança e pagamentos

Comparar contadores de startups, investidores, interesses e matches com consultas de base isolada; validar filtros, gráficos, perfil administrativo e negação para papel comum. Confirmar consentimento, registro de versão de política, direitos, retenção e trilha de auditoria; revisar base legal por finalidade, não considerar conformidade certificada. Para pagamentos, usar exclusivamente sandbox autorizado: transação de R$ 19,90, comissão de R$ 7,99, recorrência de R$ 34,90, comissão mensal de R$ 8,73, confirmação, falha, duplicidade, estorno e conciliação; não efetuar cobranças reais. Para ML, registrar versão do modelo, entradas, conjunto de validação, separação de treino/teste, métricas adequadas e comparação com baseline de regras. Testar Web Push com navegador/dispositivo autorizado e backup/restauração em base descartável, nunca na base de produção.

### Usabilidade e aceite externo

Recrutar voluntários reais, explicar finalidade e consentimento, executar roteiro de cadastro/perfil/busca/recomendação/interesse/conexão, medir conclusão, tempo, erros e satisfação; coletar relatos próprios dos participantes sem nomes, e-mails ou documentos. Registrar navegador/dispositivo, versão do deploy, falhas e correções. Verificar navegação por teclado, foco, contraste e leitura assistiva. Não registrar entrevistas como testes sem que tenham executado tarefas. Cronometrar demonstração conforme limite do professor.

## Execução segura no computador da equipe

A sondagem pública pode ser executada sem login, no Windows com Python 3.10+:

```powershell
python .\entrega-parte-2\qualidade\validacao-complementar\verificar_publicacao.py --out "$HOME\Downloads\StarUP_resultados_publicacao.json"
```

O script realiza GETs somente leitura, não cadastra usuários, não envia pagamentos e não grava corpos HTTP, cookies ou tokens. Conferir resultados antes de anexar. A saída 0 só ocorre se todos os checks atenderem às expectativas do contrato de referência. Diante de 404/500 ou conteúdo inesperado, registrar divergência; erros de rede são bloqueios, não falhas comprovadas do serviço. Para nova regressão do backend, executar o procedimento aprovado no repositório atualizado da equipe, com PostgreSQL de teste isolado, variáveis de ambiente próprias e sem credenciais de produção; salvar XML/JSON originais. O frontend deve ser executado no clone atualizado e registrar o commit antes de `node --test tests/*.test.cjs`.

**Parecer:** concluímos as verificações possíveis nesta sessão. O aceite dos 29 requisitos restantes não está encerrado; depende de execução real, acesso e, se necessário, implementação da equipe. Não atribuímos aprovação fictícia. Os 60 itens continuam mapeados e o histórico documental permanece preservado.

## Revisão de código 02/12

A [inspeção da main](../../tecnica/inspecao-github.md) acrescenta evidência estática do PR de assinaturas, da ausência de gateway e do algoritmo por regras. Não muda classificações de homologação. [Registro JSON](inspecao-main-02-12.json).


## VC-06 — contratação simulada: execução complementar de 02/12/2026

Executamos 10 testes isolados em Node.js 22.16.0 sobre o trecho de `app.js` (linhas 508–553) recuperado do commit [`69bcf9498230057f317dd6ae0dd93ed4d704fed5`](https://github.com/starup-pi/starup-frontend/blob/69bcf9498230057f317dd6ae0dd93ed4d704fed5/app.js#L508-L553), com DOM substituído por objetos de teste. Resultado: **10/10 aprovados**, sem falhas. Validamos os preços de piloto e continuidade, soma dos repasses, seleção inválida, bloqueio sem consentimento, duração de 30 e 45 dias, confirmação mensal, fechamento e exigência de novo consentimento ao trocar de plano.

- [Trecho recuperado](assinaturas-trecho-publicado.js) — SHA-256 `7c2a68c9a1ddee607c540f07324355b3b2308bebc220d76dd324295f660bbfe0` (do trecho, não do arquivo completo).
- [Testes reproduzíveis](testar-assinaturas.cjs).
- [Saída TAP real](assinaturas.tap).

Execução: `node --test entrega-parte-2/qualidade/validacao-complementar/testar-assinaturas.cjs`.

A aprovação é do comportamento isolado da simulação, não do navegador completo, do contrato persistido, de um gateway, do ambiente de produção ou da homologação dos 29 requisitos remanescentes. Os 302 testes de 01/12 continuam registrados separadamente; os novos 10 casos não são acrescentados àquela contagem. Não houve alteração do código dos repositórios de aplicação.
