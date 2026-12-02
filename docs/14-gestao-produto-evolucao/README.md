---
document_id: "DOC-PI-05-STARUP-7DD4B9EE8206"
title: "Módulo 14 — Gestão do produto e evolução"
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
document_type: "HISTORICO_CONSOLIDADO"
source_scope: "Consolidação documental; evidências e limites no conteúdo"
---

# Módulo 14 — Gestão do produto e evolução

> **Leitura vigente (02/12/2026):** [Atualização consolidada](../../entrega-parte-2/atualizacao-vigente.md) · [Inspeção da main](../../entrega-parte-2/tecnica/inspecao-github.md). As informações históricas abaixo são preservadas; o ranking por regras e a simulação de contratação são os recursos verificados na main.

<!-- STARUP-PARTE-2-2026-12-02 -->
> **Atualização de 02/12/2026 — versão 2.0.** Consulte a [entrega consolidada](../../entrega-parte-2/README.md) e o [registro vigente](../../entrega-parte-2/atualizacao-vigente.md). Preservamos a análise histórica abaixo. Machine Learning e pagamentos são informados como implementados pela equipe; homologação específica não comprovada. Os valores de mercado vigentes constam em [TAM/SAM/SOM](../../entrega-parte-2/negocio/tam-sam-som.md).
<!-- /STARUP-PARTE-2-2026-12-02 -->

[← Índice mestre](../../README.md) · [Resultados vigentes](../../evidencias-publicas/README.md) · [Matriz acadêmica](../../academico/avaliacao.md)

> **Versão 2.0 — 01/12/2026.** Os estados históricos são preservados como procedência. O relatório de resultados vigentes prevalece para a rodada local atual. Os caminhos históricos entre crases identificam fontes sob guarda da equipe, não arquivos necessariamente publicados.

#### 14 — Gestão do produto e evolução

> Fonte interna: `documentacao/edicao_2.0/14_Gestao_do_Produto_e_Evolucao/README.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

| Controle | Valor |
|---|---|
| Identificador | DOC-14-001 |
| Versão / data | 2.0 / 17/11/2026 |
| Autor | Equipe StarUP |
| Responsáveis pela conferência | Marlio Ramos: documentação; João Pedro, Victor Torres e Luis Augusto: partes técnicas; professores: avaliação acadêmica conforme atribuição |
| Aprovação formal | Não registrada para esta versão |
| Status | AGUARDANDO VALIDAÇÃO |
| Público | Equipe StarUP, orientadores e mantenedores |

##### Termos técnicos deste módulo

As explicações abaixo ajudam a acompanhar a leitura. Nomes de arquivos, comandos e campos do sistema foram mantidos como aparecem no código.

| Termo | Explicação simples |
|---|---|
| backend | Parte que processa as ações e aplica as regras do sistema. |
| matching | Comparação que indica startups e demandas compatíveis. |
| MVP | Primeira versão com as funções essenciais para testar a proposta do produto. |
| backup | Cópia de segurança dos dados. |
| UUID | Identificador usado para distinguir registros. |
| push | Notificação enviada ao navegador com autorização do usuário. |
| coorte | Grupo de registros ou usuários analisados no mesmo período. |
| PO | Responsável por orientar as prioridades e o valor do produto. |

##### Leitura aprofundada

Explicação detalhada deste módulo (`DETALHAMENTO.md`): conceitos, funcionamento, exemplos, procedimentos e limites.

##### Objetivo e escopo

Apresentamos as prioridades de evolução e explicamos como funciona a pontuação de compatibilidade do StarUP.

##### MVP e lista de melhorias e tarefas propostas

Must: autenticação, demanda, proposta, aceite, entrega, avaliação, permissões e descoberta. Should: publicação enriquecida e push. Evoluções propostas: recuperação de senha, verificação de e-mail, moderação e reforço operacional. Chat e pagamentos não devem ser anunciados como existentes.

##### Matching implementado

Pontuação = 100 × (0,25C + 0,35M + 0,25E + 0,15T), arredondada em uma casa e limitada a 0–100.

- C = 1 quando setor corresponde; caso contrário 0,2. Comparação por slug normalizado, sem substrings.
- M = média das notas / 5; sem avaliações, 0,5.
- E = min(1; 0,4 + 0,2 × min(N; 3)).
- T = 1 − exp(−0,5N), com N de entregas concluídas.
- Selo: pelo menos uma entrega concluída e média >=4.

Na vitrine geral C=1. Recomendações usam o histórico da própria startup e excluem demandas em que ela já propôs, mesmo retiradas ou rejeitadas. Desempate estável por score, nota, entregas, nome e UUID no ranking de startups. Não há evidência de ML. Identificadores `m_auditoria` e `e_economia` são históricos: não comprovam auditoria ou economia financeira medida.

##### Exemplos calculados por leitura da fórmula

Startup sem notas e sem entregas: 52,5 com setor compatível; 32,5 com setor incompatível. Esses números são exemplos matemáticos, não medições de produção. Viés possível: histórico favorece startups já estabelecidas; avaliações combinadas e trabalhos fictícios exigem moderação.

##### Métricas propostas

Conversão em aceite = quantidade de demandas publicadas na coorte que receberam ao menos um aceite até a data de corte / quantidade total de demandas publicadas na mesma coorte. A coorte é definida pela data de publicação, independentemente do estado atual; não usar somente demandas no estado OPEN no denominador. Fixar período e data de corte. Denominador zero: resultado não aplicável. Conclusão = soluções concluídas / soluções com aceite registrado na mesma coorte, com data de corte definida. Tempo até proposta = mediana entre publicação e primeira proposta. Cobertura de avaliação = entregas avaliadas / entregas registradas. São métricas propostas, sem resultados de uso ou metas aprovadas.

##### Plano de evolução com datas a definir

R1: validar a versão de referência e a publicação do sistema. R2: homologar fluxo e privacidade. R3: implantar monitoramento, backup e suporte. R4: aprender com usuários e priorizar evolução. Metas, orçamento e datas aguardam decisão do PO.

##### Fontes, evidências e dependências

Backend `src/starup_backend/matchmaking.py`, `docs/architecture.md`; critérios de testes no módulo 11.

##### Riscos e pendências

Mantemos os pontos de validação deste módulo no controle de pendências. A revisão do código identifica as regras implementadas; a confirmação do funcionamento depende dos testes e das evidências do ambiente de entrega.

##### Histórico documental

| Versão | Data | Descrição |
|---|---|---|
| 1.0 | 29/10/2026 | Primeira edição da documentação do StarUP. |
| 2.0 | 17/11/2026 | Revisão de consistência e incorporação dos testes locais completos. |

Voltar ao índice mestre (`../README.md`)

##### Fluxos completos e ações complementares

Cliente, Startup, Investidor, ações comuns e regras de transição (`../04_Processos_de_Negocio/FLUXOS_COMPLETOS_POR_PERFIL.md`). Ações incluídas na documentação não representam testes adicionais executados.

#### 14 — Gestao do Produto e Evolucao: explicação detalhada

> Fonte interna: `documentacao/edicao_2.0/14_Gestao_do_Produto_e_Evolucao/DETALHAMENTO.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

Equipe StarUP · Versão 2.0 · 17/11/2026 · Em revisão

Neste módulo, apresentamos os conceitos, as regras e os procedimentos que utilizamos no StarUP. Registramos os resultados disponíveis e as verificações necessárias para concluir a entrega.

##### Como priorizamos a evolução

Priorização deve considerar valor para os participantes, risco, dependências e esforço. Uma função que aumenta segurança ou corrige o fluxo central pode ser mais urgente do que um recurso visual novo. O backlog registra necessidades; o roadmap organiza uma sequência de evolução, sem inventar datas aprovadas.

##### Como funciona o matching

O algoritmo calcula uma pontuação por regras. Ele não usa um modelo de aprendizado de máquina na implementação analisada. As entradas principais são compatibilidade de setor, média de avaliações e quantidade de entregas concluídas. O resultado é uma ordenação para apoiar descoberta, não uma decisão automática de contratação ou investimento.

A fórmula é S = 100 × (0,25C + 0,35M + 0,25E + 0,15T), limitada de 0 a 100 e arredondada em uma casa decimal. C vale 1 para setor compatível e 0,2 para incompatível. M é a média das notas dividida por 5; sem nota, começa em 0,5. E = min(1; 0,4 + 0,2 × min(N;3)). T = 1 − exp(−0,5N). N é o número de entregas concluídas.

##### Exemplo sem histórico

Para setor compatível, sem notas e sem entregas: 100 × (0,25×1 + 0,35×0,5 + 0,25×0,4 + 0,15×0) = 52,5. Para setor incompatível, o mesmo cenário resulta em 32,5. Portanto, 52,5 não significa que 52,5% dos testes foram aprovados nem que existe 52,5% de chance de sucesso. É a pontuação da regra definida.

##### Vitrine geral e recomendações

Na vitrine geral, não existe uma demanda alvo, então o fator setorial é fixado em 1. No ranking de uma demanda, o setor é comparado com a categoria dela. Nas recomendações de uma startup, o histórico da própria startup é usado e demandas já propostas são excluídas, mesmo quando a proposta foi retirada ou rejeitada.

O selo exige ao menos uma entrega concluída e média de nota >=4. Os nomes históricos de campos que mencionam auditoria ou economia não transformam o cálculo em auditoria independente ou economia financeira medida.

##### Métricas de produto

| Indicador | Como calcular | Interpretação |
|---|---|---|
| Demandas com proposta | Demandas da coorte com proposta / demandas da coorte | Indica se oportunidades atraem startups. |
| Conversão em aceite | Demandas da coorte com ao menos um aceite até a data de corte / total de demandas publicadas na coorte | Coorte pela publicação, sem filtrar pelo estado OPEN atual. |
| Conclusão | Soluções concluídas / soluções aceitas da coorte | Indica resultado do fluxo de execução. |
| Tempo até proposta | Mediana entre publicação e primeira proposta | Indica velocidade de resposta. |
| Avaliação de entregas | Entregas avaliadas / entregas registradas na coorte | Indica participação na confirmação final. |

Definir período, filtros e tratamento de denominador zero. Não misturar contagem de conteúdo carregado na tela com total global do banco. Metas dependem de decisão e medição inicial.

##### Limites e evolução

Histórico pode favorecer quem já concluiu trabalhos. Avaliações combinadas podem distorcer reputação. Para avaliar a qualidade da recomendação, precisamos de exemplos julgados por pessoas e uma definição de relevância. Não inventar acurácia ou precisão sem dados de referência. Melhorias devem ser comparadas com a regra atual usando cenários reproduzíveis.

##### Referências e continuidade

Consultar o resumo do módulo (`README.md`), o glossário (`../00_Governanca_Documental/GLOSSARIO_SIMPLES.md`) e o índice geral (`../README.md`). As descrições técnicas consideram o backend no commit `e2093451db2893da1ceda861584b6fdc2cd0f3b3` e o frontend no commit `14855eb5719f78cb9c4e37f1fb28173b7f841e01`, conforme o catálogo de evidências. Contexto, propostas e procedimentos são diferenciados de execução comprovada.

##### Por que contagens e notas podem ser diferentes entre telas

O ranking usa contagem de soluções COMPLETED no histórico da startup, inclusive trabalhos privados somente como agregados, sem publicar os detalhes. No perfil público, os contadores de trabalhos em andamento/concluídos consideram demandas públicas do cliente ativo; a média de notas da startup é agregada pelas avaliações ligadas ao seu histórico. No perfil de cliente, a nota resume as entregas avaliadas por ele no conjunto público, não uma nota recebida pelo próprio cliente.

Portanto, não devemos exigir que todo contador de perfil seja igual a completed_tests do matching. O nome completed_tests no contrato significa entregas concluídas usadas pela fórmula, não quantidade de testes automatizados de qualidade aprovados. Fonte: profiles/selectors.py e matchmaking.py. Essas diferenças foram conferidas no código, não medidas em todos os cenários publicados.


###### Definição única de conversão

Conversão em aceite = quantidade de demandas publicadas na coorte que receberam ao menos um aceite até a data de corte / quantidade total de demandas publicadas na mesma coorte. A coorte é definida pela data de publicação, independentemente do estado atual; não usar somente demandas no estado OPEN no denominador. Fixar período e data de corte. Denominador zero: resultado não aplicável. Conclusão = soluções concluídas / soluções com aceite registrado na mesma coorte, com data de corte definida. Tempo até proposta = mediana entre publicação e primeira proposta. Cobertura de avaliação = entregas avaliadas / entregas registradas. São métricas propostas, sem resultados de uso ou metas aprovadas.

## Rastreabilidade e metadados

- [Catálogo de entregáveis do módulo](../../rastreabilidade/README.md#modulo-14)
- [Metadados históricos do módulo](../../metadados/README.md#modulo-14)
