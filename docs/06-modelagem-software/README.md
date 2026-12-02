---
document_id: "DOC-PI-05-STARUP-288FB7F68E80"
title: "Módulo 06 — Modelagem de software"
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

# Módulo 06 — Modelagem de software

> **Leitura vigente (02/12/2026):** [Atualização consolidada](../../entrega-parte-2/atualizacao-vigente.md) · [Inspeção da main](../../entrega-parte-2/tecnica/inspecao-github.md). As informações históricas abaixo são preservadas; o ranking por regras e a simulação de contratação são os recursos verificados na main.

<!-- STARUP-PARTE-2-2026-12-02 -->
> **Atualização de 02/12/2026 — versão 2.0.** Consulte a [entrega consolidada](../../entrega-parte-2/README.md) e o [registro vigente](../../entrega-parte-2/atualizacao-vigente.md). Preservamos a análise histórica abaixo. Machine Learning e pagamentos são informados como implementados pela equipe; homologação específica não comprovada. Os valores de mercado vigentes constam em [TAM/SAM/SOM](../../entrega-parte-2/negocio/tam-sam-som.md).
<!-- /STARUP-PARTE-2-2026-12-02 -->

[← Índice mestre](../../README.md) · [Resultados vigentes](../../evidencias-publicas/README.md) · [Matriz acadêmica](../../academico/avaliacao.md)

> **Versão 2.0 — 01/12/2026.** Os estados históricos são preservados como procedência. O relatório de resultados vigentes prevalece para a rodada local atual. Os caminhos históricos entre crases identificam fontes sob guarda da equipe, não arquivos necessariamente publicados.

#### 06 — Modelagem de software

> Fonte interna: `documentacao/edicao_2.0/06_Modelagem_de_Software/README.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

| Controle | Valor |
|---|---|
| Identificador | DOC-06-001 |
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
| API | Conjunto de rotas e regras para a comunicação entre sistemas. |
| baseline | Versão de referência usada na análise. |
| selectors | Funções que organizam consultas e limitam quais dados podem ser lidos. |

##### Leitura aprofundada

Explicação detalhada deste módulo (`DETALHAMENTO.md`): conceitos, funcionamento, exemplos, procedimentos e limites.

##### Objetivo e escopo

Reunimos os diagramas que ajudam a compreender a organização e o comportamento do nosso sistema.

Disponibilizar modelos editáveis aderentes ao código.

##### Modelos disponíveis

- `arquitetura.mmd`: containers lógicos e dependências.
- `estados_solucao.mmd`: transições centrais verificadas nos serviços.
- `dados.mmd`: entidades principais e relacionamentos.

A API constitui comunicação HTTP/JSON entre navegador e Django. Serviços de domínio centralizam escritas e transações; selectors limitam leitura. Imagens passam por uma view autorizada. Os modelos são reconstruções técnicas da baseline, aguardando revisão.

Diagramas completos de sequência, classes e implantação física dependem de aprofundamento e dados operacionais; não representam entregáveis aprovados nesta versão.

##### Fontes, evidências e dependências

Consultar o catálogo de evidências no módulo 00. Dependências: requisitos (03), código nos commits registrados e validação pelos responsáveis.

##### Riscos e pendências

Mantemos os pontos de validação deste módulo no controle de pendências. A revisão do código identifica as regras implementadas; a confirmação do funcionamento depende dos testes e das evidências do ambiente de entrega.

##### Histórico documental

| Versão | Data | Descrição |
|---|---|---|
| 1.0 | 29/10/2026 | Primeira edição da documentação do StarUP. |
| 2.0 | 17/11/2026 | Revisão de consistência e incorporação dos testes locais completos. |

Voltar ao índice mestre (`../README.md`)

#### 06 — Modelagem de Software: explicação detalhada

> Fonte interna: `documentacao/edicao_2.0/06_Modelagem_de_Software/DETALHAMENTO.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

Equipe StarUP · Versão 2.0 · 17/11/2026 · Em revisão

Neste módulo, apresentamos os conceitos, as regras e os procedimentos que utilizamos no StarUP. Registramos os resultados disponíveis e as verificações necessárias para concluir a entrega.

##### Para que usamos modelos

Um modelo representa uma parte do sistema para facilitar a compreensão. Ele deve responder uma pergunta concreta. O diagrama de dados mostra como os registros se ligam. O de estados mostra quais mudanças são permitidas. O de sequência mostra a ordem das mensagens durante uma ação.

Os nomes técnicos precisam corresponder ao código. Se usamos Demand no código e demanda no texto, explicamos a equivalência. Não acrescentamos classes ou serviços apenas para deixar o desenho mais complexo.

##### Como ler os modelos entregues

`arquitetura.mmd` mostra o navegador, Django, PostgreSQL, Redis, storage e envio push. É uma visão lógica das dependências; não comprova que esses componentes estejam instalados em servidores específicos. `dados.mmd` mostra os principais relacionamentos do domínio. `estados_solucao.mmd` descreve o ciclo da proposta até a conclusão.

##### Diferença entre estado e visibilidade

Estado informa a etapa de trabalho. Visibilidade informa quem pode consultar. Uma demanda pode estar OPEN e PRIVATE ao mesmo tempo. Portanto, tornar privada não equivale a cancelar. O modelo deve manter essas duas dimensões separadas.

##### Relações principais

Um usuário possui no máximo um perfil de cada modelo correspondente, mas o papel público da conta determina sua atuação. Um cliente publica demandas. Uma categoria classifica várias demandas. Uma startup envia soluções. Cada solução possui histórico de transições e pode receber uma avaliação. As imagens pertencem à demanda e seguem sua visibilidade.

##### Sequência de aceite

O navegador envia a solicitação com sessão e CSRF. A view valida os dados. O serviço confere o ator e o escopo, bloqueia os registros necessários e verifica o estado. A proposta escolhida é aceita, as concorrentes pendentes são rejeitadas e o histórico é gravado. A resposta permite à interface atualizar a tela. Se ocorrer falha dentro da transação, as gravações do conjunto devem ser desfeitas.

##### Como manter diagramas

1. Definir o objetivo do diagrama.
2. Conferir entidades, componentes ou estados no código.
3. Desenhar apenas relações pertinentes ao objetivo.
4. Explicar nomes abreviados e exceções fora da figura.
5. Renderizar para detectar erros de sintaxe e legibilidade.
6. Revisar novamente após mudança de regra ou dados.

Os arquivos Mermaid são editáveis. Mantemos o texto-fonte para a equipe atualizar sem redesenhar uma imagem. A entrega de um arquivo editável não substitui sua conferência visual ou validação de negócio.

##### Referências e continuidade

Consultar o resumo do módulo (`README.md`), o glossário (`../00_Governanca_Documental/GLOSSARIO_SIMPLES.md`) e o índice geral (`../README.md`). As descrições técnicas consideram o backend no commit `e2093451db2893da1ceda861584b6fdc2cd0f3b3` e o frontend no commit `14855eb5719f78cb9c4e37f1fb28173b7f841e01`, conforme o catálogo de evidências. Contexto, propostas e procedimentos são diferenciados de execução comprovada.

Modelo adicional: `sequencia_aceite.mmd`, com a comunicação durante o aceite de uma proposta.

## Rastreabilidade e metadados

- [Catálogo de entregáveis do módulo](../../rastreabilidade/README.md#modulo-06)
- [Metadados históricos do módulo](../../metadados/README.md#modulo-06)
