---
document_id: "DOC-PI-05-STARUP-E9C852882EA0"
title: "Plano e relatório de execução dos testes — 01/12/2026"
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

# Plano e relatório de execução dos testes — 01/12/2026

[← Entrega Parte 2](../README.md)

> StarUP 2.0 • Consolidação documental: 02/12/2026. Documento de origem: `StarUP_Relatorio_de_Execucao_dos_Testes_2.0_Organizado.docx`. Os resultados de testes mantêm a data de execução original.

> Versão pública textual: preserva as seções, tabelas e referências a todas as 37 evidências. Os anexos integrais com dados identificáveis ficam no arquivo acadêmico de acesso restrito; os recortes abaixo mostram os resultados locais sem caminhos pessoais.

## StarUP | Plano e relatório de execução dos testes

Projeto Integrador • Faculdade Senac Pernambuco • ADS • 5º período • Turma 39 • 2026.2

| Identificação | Registro |
| --- | --- |
| Projeto | StarUP: Vitrine de Testes Reais para Startups (PWA) |
| Versão oficial | 2.0 – revisão de 01/12/2026 |
| Histórico | Criação: 09/10/2026; relatório anterior v1.3: 25/11/2026 |
| Elaboração | Equipe StarUP: João Pedro, Victor Torres, Luís Augusto, Marlio Ramos, Guilherme Ramos e Giseli Felix |
| Aprovação | Regressão local concluída; aceite formal não registrado |

### 1. Introdução e objetivos

Desenvolvemos a StarUP para conectar startups em validação, contratantes CPF/CNPJ e investidores. O contratante publica demandas, escolhe propostas, acompanha a execução e avalia a entrega de 1 a 5. A startup apresenta propostas e executa soluções; o investidor consulta perfis e históricos públicos sem expor seu perfil publicamente.

Nosso objetivo é verificar o fluxo funcional, as permissões, a integridade dos dados, a integração REST, a PWA, a experiência de uso e a qualidade técnica, identificando falhas e registrando resultados por ambiente.

### Síntese da rodada final local — 01/12/2026

| Backend | Frontend | Total |
| --- | --- | --- |
| 257/257 aprovados | 45/45 aprovados | 302/302 aprovados |
| 17,36 s | 465,3193 ms | 100% da suíte executada |
| 0 falhas | 0 falhas; 0 ignorados | 0 falhas nas duas suítes |

Parecer técnico: a regressão automatizada local foi aprovada. O relatório histórico v1.3 registra aprovação do fluxo principal em produção e falha no recebimento de Web Push. Não houve nova homologação externa comprovada. Os 302 casos não representam cobertura de código ou aprovação de todos os requisitos.

## 2. Escopo dos testes

Delimitação da rodada local e dos resultados históricos

### 2.1 Itens no escopo

Cadastro, autenticação, sessão, exclusão de conta descartável, visibilidade e perfis públicos; demanda, proposta, aceite, execução, entrega e avaliação; vitrine, busca, filtros, ranking e recomendações; integração REST, OpenAPI, validação de CPF/CNPJ; PWA, cache, instalação, leitura offline e Web Push; verificações de qualidade e segurança de dependências. Acessibilidade e desempenho são registrados no alcance dos cenários históricos executados.

### 2.2 Fora do escopo ou sem homologação

Migração de dados legados, carga superior a 50 mil usuários simultâneos, navegadores obsoletos, chat, pagamentos, auditoria independente, editais, eventos, convites privados, equipes, anexos de documentos e recuperação de senha, conforme delimitação do plano v1.3. A integração de pagamentos foi informada pela equipe em 01/12/2026. Cobrança de pilotos, recorrência, split e investimento não foram homologados nesta rodada; não há comprovação específica de transações neste relatório.

### 2.3 Machine Learning e documentos de negócio

A equipe informou em 01/12/2026 que o Machine Learning foi implementado. Atualizamos o status de produto no Lean Canvas e no BMC. A evidência local comprova testes de matchmaking e recomendações; não comprova isoladamente o treinamento, a precisão, as métricas do modelo ou sua implantação em produção. A validação específica de ML deve registrar versão, dados de teste, métricas e resultados.

### 3. Abordagem e tipos de teste

| Modalidade | Método e evidência |
| --- | --- |
| Funcional | Jornada histórica em PROD e HTTP em DEV; regressão local de fluxos, permissões, estados e persistência. |
| API / integração | PostgreSQL isolado, sessões separadas, códigos HTTP e contrato OpenAPI. |
| Regressão | pytest e Node.js; componentes backend, frontend e service worker. |
| Usabilidade / UI | Navegação, busca, filtro, menu móvel, foco, contraste amostral e movimento reduzido em cenários históricos. |
| Não funcional | PWA/offline, privacidade, notificações locais, latência exploratória histórica e qualidade estática. |

## 4. Ambientes e ferramentas

Separação de versões, condições de execução e rastreabilidade

| Ambiente | Configuração e alcance |
| --- | --- |
| DEV atual (01/12) | Windows, VS Code/PowerShell, Python 3.12.15 via UV, Django 5.2.18, pytest 9.1.1, PostgreSQL 17.12, Node.js 26.14.0. Base exclusiva de teste starup_local; credenciais não publicadas. |
| DEV histórico | Python 3.12, PostgreSQL 16.2 isolado (v1.3), Node.js 24.22.3. Dados fictícios, cache/e-mail em memória; sessões separadas. |
| STG | Homologação separada não disponibilizada ou comprovada. |
| PROD | Frontend Vercel e backend Render; testes históricos em Chrome e celular. Reteste da versão atual e commit implantado não comprovados. |

### 4.1 Ferramentas de verificação

Utilizamos pytest, Node.js, cliente HTTP, drf-spectacular/OpenAPI, Ruff, Black e pip-audit. O Git e o GitHub registram a publicação documental; não substituem a comprovação de execução da integração contínua. O frontend automatizado utiliza DOM/API simulados; o backend utiliza PostgreSQL real em ambiente local de testes.

### 5. Critérios de aceitação

| Critério | Situação em 01/12/2026 |
| --- | --- |
| Entrada | Conexão PostgreSQL, migrações e verificações Django superadas na rodada local; entrada formal em STG não registrada. |
| 100% dos casos de alta prioridade | Suítes locais integralmente aprovadas; classificação e reteste externo de todos os casos não comprovados. |
| Aprovação geral ≥ 95% | 100% dos 302 casos automatizados executados; não equivale à taxa geral de homologação. |
| Sem defeito alto/bloqueante em aberto | Nenhuma falha na execução final local; BUG-CT09-01 histórico permanece sem reteste externo. |
| Assinatura da liderança | Aceite formal não registrado. |

Critério de decisão: liberamos o registro da regressão local como aprovado. A homologação externa e o aceite institucional continuam separados e dependem das evidências correspondentes.

## 6. Gestão de defeitos e correções

Ocorrências tratadas na regressão local e defeito histórico

| Severidade | Descrição e ação |
| --- | --- |
| Bloqueante | Impede fluxo principal ou paralisa teste; correção imediata. |
| Alta | Falha grave sem alternativa; corrigir antes da implantação. |
| Média | Problema relevante em fluxo secundário; corrigir e retestar. |
| Baixa | Ajuste visual ou textual; priorizar conforme impacto. |

### 6.1 Registro da rodada de 01/12/2026

| Ocorrência | Tratamento e resultado observado |
| --- | --- |
| Ambiente Windows | Ajustes no script PowerShell e UV_LINK_MODE=copy; conclusão integral observada. |
| Ordenação de demandas | Primeira execução: 256 aprovados e uma falha. Preparação temporal ajustada. |
| Histórico de propostas | Falha de ordenação em nova rodada; fornecido ajuste de desempate determinístico. Suíte final: 257 aprovados. Diff final do código não recebido. |
| Qualidade estática | Ruff de 91 ocorrências para zero; Black: 118 arquivos sem necessidade de reformatação ao final. |
| Dependências | Oito alertas em três pacotes na auditoria inicial. Black 26.10.0 → 26.10.1; certifi 2026.7.22 → 2026.10.18; DRF 3.16.1 → 3.18.2. Etapa final superada; JSON bruto não recebido. |

### 6.2 BUG-CT09-01 — Web Push não recebido

Severidade média preliminar; status externo: aberto/aguardando reteste. Em PROD, Android exibiu o pedido de permissão, porém nenhum aviso foi recebido após dois aceites. As figuras 30–31 registram a permissão, não a entrega. A autenticação no Render foi rejeitada na tentativa histórica; faltaram registros de inscrição, fila e envio.

Os testes automatizados locais de push foram aprovados na suíte final. Para encerrar o defeito, é necessário retestar a PWA publicada em dispositivo real, verificar inscrição, fila, envio e recebimento com evidência e data. Não declaramos a falha de produção resolvida apenas com o resultado local.

## 7. Cronograma e execução

Histórico preservado e atualização de 01/12/2026

| Atividade | Período / situação |
| --- | --- |
| Mapeamento dos casos | 09–16/10/2026, conforme plano original. |
| Preparação de dados e ambientes | 16–23/10/2026; DEV utilizado em 23/10. |
| Execução funcional ciclo 1 | 23–30/10/2026; rodada principal histórica. |
| Reteste e regressão | 30/10–06/11/2026; Web Push pendente no histórico. |
| Verificações locais de novembro | 17/11/2026: 255 backend, 30 frontend; 94 verificações HTTP e restauração sintética histórica. |
| Relatório v1.3 / retestes PROD | Revisão em 25/11/2026; figuras 1–33; aprovação formal não registrada. |
| Regressão final local | 01/12/2026: 257 backend + 45 frontend; qualidade e dependências verificadas. |
| Publicação documental | 01/12/2026: 46 arquivos integrados via PR nº 1; main local sincronizada. |
| Homologação e aceite | Sem nova homologação externa comprovada; assinatura não registrada. |

### 8. Indicadores e resultados quantitativos

| Indicador | Histórico (novembro) | Atual (01/12) |
| --- | --- | --- |
| Backend aprovado | 255/255 | 257/257 |
| Frontend aprovado | 30/30 | 45/45 |
| Total por rodada | 285 | 302 |
| Verificações HTTP | 94 (histórico) | Não repetir como total atual |
| CPF/CNPJ | 20 exemplos isolados | Suíte backend aprovada |
| Restauração | 27 tabelas e 1 imagem sintéticas | Nova restauração não comprovada |

Taxa de aprovação local = (257 + 45) ÷ (257 + 45) × 100 = 100%. A diferença entre as suítes é de 17 casos aprovados em relação aos números históricos (2 backend e 15 frontend). Não somamos rodadas diferentes nem exemplos complementares aos 302 casos.

## 9. Entregáveis e matriz de execução

Casos CT e evidências EV preservados; distinção DEV / PROD

| Caso / prioridade | Resultado documentado e situação |
| --- | --- |
| CT-PUB-01 a 09 / Média | PROD histórico: vitrine, ranking, busca, filtro, detalhe, foco Esc, perfil público e privacidade. Fig. 1–9. |
| CT-01 / Alta | Cadastro, sessão e saída em DEV histórico; PROD login/saída dos três perfis, reteste do cliente sem repetir mensagem anterior. EV-UI-02 a 05; suíte local aprovada. |
| CT-02 / Alta | DEV e PROD históricos: demanda, proposta, aceite, execução, entrega e avaliação 3/5 persistida (QA-CT02 fictício). Fig. 10, 12–17. |
| CT-03 / Alta | DEV: unicidade, concorrência, aceite e avaliação com PostgreSQL. Suíte local aprovada. |
| CT-04 / Alta | PROD histórico: visibilidade e exclusão; startup manteve proposta aceita, consulta direta privada comprovada via API DEV. Fig. 18–20 e 32. |
| CT-05 / Alta | DEV/PROD históricos: recomendação removida após proposta; ranking por demanda. Fig. 11. Matching automatizado atual aprovado; métricas específicas de ML não comprovadas. |
| CT-06 / Alta | DEV: CPF/CNPJ, API e OpenAPI. Etapa OpenAPI e suíte backend atuais aprovadas. |
| CT-07 | PROD histórico: menu móvel, teclado, filtro, contraste e movimento reduzido. Fig. 21–22 e 33. |
| CT-08 | PROD histórico: instalação, modo avião, aviso offline, vitrine salva com 11 conteúdos e nota 3/5. Fig. 23–29. |
| CT-09 | PROD histórico: push não recebido; Fig. 30–31. Testes locais atuais aprovados, reteste real pendente. |
| CT-10 | DEV histórico: carga exploratória, sem homologação STG. Ver seção 10. |
| CT-AUTO-01 / Alta | Frontend: 45/45 aprovados em 01/12; EV-35. |
| CT-AUTO-02 / Alta | Backend: 257/257 aprovados em 01/12; EV-34. |

## 10. Resultados complementares

Acessibilidade, desempenho e verificação de qualidade

### 10.1 Acessibilidade histórica (PROD)

No Chrome, Tab focou “Pular para o conteúdo” e Enter moveu o foco à área principal. Enter ativou filtro/detalhe; Esc fechou o diálogo e restaurou o foco. Movimento reduzido foi aprovado no navegador observado (Figura 33).

| Elemento medido | Contraste |
| --- | --- |
| Título da vitrine | 14,94:1 |
| Texto da busca | 9,20:1 |
| Atualizar / Publicar demanda | 8,73:1 / 15,71:1 |
| Título / botão do cartão | 16,18:1 / 9,29:1 |

Os pares medidos superaram 4,5:1. Isso não representa auditoria integral WCAG nem teste com leitor de tela.

### 10.2 Desempenho exploratório histórico (DEV)

| Rota | p95 em 60 | p95 em 300 | 429 / 100 |
| --- | --- | --- | --- |
| / | 30,4 ms | 32,6 ms | 0 |
| /api/v1/feed/ | 37,6 ms | 45,1 ms | 41 |
| /api/v1/matchmaking/traction-showcase/ | 34,2 ms | 40,1 ms | 41 |

Rodada complementar: 60 requisições, até 10 simultâneas, zero erros; p95 inicial 28,7 ms, vitrine 42,1 ms e ranking 39,6 ms. A rajada de 300 retornou 82 respostas 429 (27,3%), compatíveis com o limite registrado de 120 requisições anônimas/minuto. Os p95 incluem respostas limitadas. Não extrapolamos para produção.

### 10.3 Integração HTTP histórica (DEV)

EV-LOCAL-01: HTML, JS, manifesto e service worker retornaram 200. Cadastro 202; sessão anônima 403; login/perfil 200; exclusão 204; perfil/login após exclusão 403. O cenário com e-mail reutilizado foi repetido com contas distintas e aprovado. CT-05: recomendação saiu da lista após proposta (200). Os 20 exemplos isolados de CPF/CNPJ e quatro testes locais de push passaram no histórico v1.3; não os somamos ao total atual.

### 10.4 Qualidade na rodada atual

Django check, migrações, geração/validação OpenAPI, Ruff, Black e auditoria de dependências foram superados no script final. Ruff: All checks passed; Black: 118 arquivos inalterados. A conclusão registrada foi “Verificacoes locais concluidas. Homologacao externa permanece separada.” O relatório bruto final da auditoria e os XML/JSON de execução não foram fornecidos.

## 11. Publicação e encerramento

Rastreabilidade documental e decisão de aceite

| Registro | Evidência / referência |
| --- | --- |
| Repositório documental | github.com/starup-pi/starup-documentation • branch main |
| Pull Request nº 1 | PR nº 1 integrado (01/12/2026) |
| Commit de merge documental | 513d4ea167b25f38c78b895365fdea0b77ff3dde |
| Integridade | 45 arquivos catalogados validados por SHA-256; 46 arquivos integrados no PR; formatação Git conferida. |
| Backend – origem histórica | e2093451db2893da1ceda861584b6fdc2cd0f3b3 |
| Frontend – origem histórica | 14855eb5719f78cb9c4e37f1fb28173b7f841e01 |
| Resultados vigentes | evidencias-publicas/README.md e resultados-locais.json |

A publicação da documentação não comprova push das correções locais do código, implantação da versão atual em PROD ou execução de CI remoto. Os commits de origem são históricos; não atribuímos um novo commit ao código local sem evidência.

### 11.1 Parecer de fechamento

| Portão | Situação |
| --- | --- |
| Regressão local | Aprovada — 302/302. |
| Qualidade estática / dependências | Etapas superadas; auditoria bruta não recebida. |
| Homologação externa / Web Push | Reteste real e nova homologação não comprovados. |
| Backup / restauração | Registro histórico; nova restauração não comprovada. |
| ML | Implementação informada pela equipe; validação específica ainda não comprovada. |
| Aceite acadêmico / liderança | Não registrado; decisão dos responsáveis. |

### 12. Anexos de evidências

Anexo A: capturas de 01/12/2026 (EV-34 a EV-37). Anexo B: 33 figuras originais do relatório v1.3, mantidas nas oito páginas de evidências históricas. As capturas históricas não comprovam nova execução; preservamos seu conteúdo e identificação.

## Anexo A | Evidências atuais

01/12/2026 — execução automatizada local, capturas fornecidas pela equipe

EV-34 • Backend: 257 passed in 17.36s; Ruff aprovado e 118 arquivos Black sem alteração. Recorte do terminal.

EV-35 • Frontend: 45 testes, 45 aprovados, zero falhas; conclusão das verificações locais. Recorte do terminal.

## Anexo A | Integridade e sincronização

01/12/2026 — registros da publicação documental

EV-36 • Integridade aprovada: 45 arquivos catalogados, hashes locais e blobs preparados no Git conferidos.

EV-37 • Branch main sincronizada com origin/main e working tree clean. Recorte do terminal.

O Pull Request nº 1 foi confirmado como integrado. As evidências acima demonstram o controle de integridade e a sincronização documental, não o deploy do software.

### Anexo B | Evidências históricas (v1.3)

Reproduzimos integralmente as oito páginas de evidências do relatório original, com as figuras 1 a 33. Os identificadores e legendas são preservados. As capturas registram a vitrine, ranking, propostas, avaliações, investidor, instalação e modo offline, solicitação de permissão de notificações, exclusão de conta descartável e movimento reduzido.

As figuras são históricas e não devem ser interpretadas como nova execução em 01/12/2026. A figura 32 contém o identificador de e-mail de uma conta descartável do teste; o anexo é destinado à entrega acadêmica, e deve ser revisado quanto a dados identificáveis antes de publicação pública.


## Evidências públicas selecionadas

- [EV-34: resultado backend e qualidade estática](../evidencias/EV-34-backend.png) — recorte da captura de 01/12.
- [EV-35: resultado frontend](../evidencias/EV-35-frontend.png) — recorte da captura de 01/12.

[Índice de evidências históricas e atuais](indice-de-evidencias.md). A entrega acadêmica em Word mantém todos os anexos originais.

[Protocolo complementar de validação](plano-de-validacao-complementar.md).


## Verificação complementar — 02/12/2026

[Resultados e plano de fechamento](validacao-complementar/README.md): 30 testes de frontend histórico e 8 verificações isoladas de score/ranking aprovados; comparação de commits realizada; acesso publicado e regressão integrada bloqueados. Os 302 testes e 37 evidências de 01/12 permanecem como histórico separado.
