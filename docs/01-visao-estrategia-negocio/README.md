---
document_id: "DOC-PI-05-STARUP-87D383B2AA55"
title: "Módulo 01 — Visão e estratégia de negócio"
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

# Módulo 01 — Visão e estratégia de negócio

> **Leitura vigente (02/12/2026):** [Atualização consolidada](../../entrega-parte-2/atualizacao-vigente.md) · [Inspeção da main](../../entrega-parte-2/tecnica/inspecao-github.md). As informações históricas abaixo são preservadas; o ranking por regras e a simulação de contratação são os recursos verificados na main.

<!-- STARUP-PARTE-2-2026-12-02 -->
> **Atualização de 02/12/2026 — versão 2.0.** Consulte a [entrega consolidada](../../entrega-parte-2/README.md) e o [registro vigente](../../entrega-parte-2/atualizacao-vigente.md). Preservamos a análise histórica abaixo. Machine Learning e pagamentos são informados como implementados pela equipe; homologação específica não comprovada. Os valores de mercado vigentes constam em [TAM/SAM/SOM](../../entrega-parte-2/negocio/tam-sam-som.md).
<!-- /STARUP-PARTE-2-2026-12-02 -->

[← Índice mestre](../../README.md) · [Resultados vigentes](../../evidencias-publicas/README.md) · [Matriz acadêmica](../../academico/avaliacao.md)

> **Versão 2.0 — 01/12/2026.** Os estados históricos são preservados como procedência. O relatório de resultados vigentes prevalece para a rodada local atual. Os caminhos históricos entre crases identificam fontes sob guarda da equipe, não arquivos necessariamente publicados.

#### 01 — Visão e estratégia de negócio

> Fonte interna: `documentacao/edicao_2.0/01_Visao_e_Estrategia_de_Negocio/README.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

| Controle | Valor |
|---|---|
| Identificador | DOC-01-001 |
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
| MVP | Primeira versão com as funções essenciais para testar a proposta do produto. |
| papel | Tipo de usuário que determina as ações permitidas. |

##### Leitura aprofundada

Explicação detalhada deste módulo (`DETALHAMENTO.md`): conceitos, funcionamento, exemplos, procedimentos e limites.

##### Objetivo e escopo

Apresentamos o problema que buscamos resolver, o valor do StarUP e as hipóteses que ainda precisamos validar.

Conectar startups em validação a clientes com demandas reais e tornar resultados verificáveis visíveis a potenciais investidores.

##### Problema, valor e participantes

Startups precisam demonstrar utilidade; clientes precisam resolver necessidades; investidores procuram histórico de execução. O produto organiza demanda, proposta, entrega e avaliação. Desenvolvemos o StarUP como Projeto Integrador do curso de Análise e Desenvolvimento de Sistemas da Faculdade Senac; regulamento e rubrica ainda pendentes no acervo do projeto.

No código, CLIENT admite pessoa física ou jurídica. STARTUP oferece soluções. INVESTOR consulta resultados, com identidade isolada dos demais participantes. Administrador é função operacional privilegiada, não um quarto papel de cadastro público.

##### Hipóteses a validar

H1: clientes conseguem descrever necessidades de forma compreensível. H2: startups encontram demandas relevantes e apresentam propostas. H3: o aceite se transforma em entrega. H4: avaliações vinculadas a trabalhos ajudam a analisar o histórico. H5: investidores percebem valor nesse histórico.

##### Modelo e viabilidade

Cobrança, valores, receitas, custos, mercado e concorrentes não foram comprovados pelos repositórios. Modelo comercial e estudo de viabilidade econômica permanecem PROPOSTOS. A implementação demonstra uma solução técnica; viabilidade operacional exige usuários, suporte, retenção e segurança definidos.

##### Indicadores propostos

Medir proporção de demandas que recebem proposta, tempo até primeira proposta, proporção aceita, entregas avaliadas e satisfação após entrega. Valores de meta e resultados reais pendentes. A plataforma não processa investimento financeiro no MVP.

##### Fontes, evidências e dependências

Fonte de contexto: definição do projeto StarUP. Fontes técnicas: backend `docs/architecture.md`, `profiles/models.py`, `common/roles.py`.

##### Riscos e pendências

Mantemos os pontos de validação deste módulo no controle de pendências. A revisão do código identifica as regras implementadas; a confirmação do funcionamento depende dos testes e das evidências do ambiente de entrega.

##### Histórico documental

| Versão | Data | Descrição |
|---|---|---|
| 1.0 | 29/10/2026 | Primeira edição da documentação do StarUP. |
| 2.0 | 17/11/2026 | Revisão de consistência e incorporação dos testes locais completos. |

Voltar ao índice mestre (`../README.md`)

#### 01 — Visao e Estrategia de Negocio: explicação detalhada

> Fonte interna: `documentacao/edicao_2.0/01_Visao_e_Estrategia_de_Negocio/DETALHAMENTO.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

Equipe StarUP · Versão 2.0 · 17/11/2026 · Em revisão

Neste módulo, apresentamos os conceitos, as regras e os procedimentos que utilizamos no StarUP. Registramos os resultados disponíveis e as verificações necessárias para concluir a entrega.

##### O problema que buscamos resolver

Uma startup em fase de validação precisa mostrar que sua solução funciona em uma situação real. Ao mesmo tempo, clientes precisam resolver problemas e nem sempre conhecem soluções novas. Investidores podem se interessar pelo resultado dessas experiências, mas precisam distinguir promessa de histórico efetivo.

O StarUP organiza esse encontro. O cliente publica uma demanda, a startup apresenta uma proposta e, após o aceite, registra uma entrega. O cliente confirma o resultado com uma avaliação. Esse caminho cria um histórico que ajuda outras pessoas a conhecer a atuação da startup.

##### Proposta de valor por participante

| Participante | Necessidade | Como o StarUP pode ajudar | Limite atual |
|---|---|---|---|
| Cliente | Encontrar uma solução para uma necessidade | Publicar demanda e comparar propostas | O sistema não garante o resultado comercial da contratação. |
| Startup | Encontrar oportunidades de validação | Consultar demandas, enviar proposta e construir histórico | A pontuação não substitui avaliação do cliente. |
| Investidor | Conhecer startups com histórico | Consultar perfis e entregas avaliadas | Não há processamento de investimento financeiro no MVP. |

O papel CLIENT inclui pessoa física ou pessoa jurídica. Por isso, a documentação usa cliente quando se refere à implementação. Empresa é um dos públicos do produto, mas não representa todo o conjunto permitido pelo código.

##### Objetivos e limites

Nosso objetivo de produto é facilitar conexões que levem a soluções avaliadas. Para isso, a versão atual organiza cadastro, demandas, propostas, execução, entrega, avaliação e descoberta. Pagamentos, chat, auditoria independente e transferência de investimento não devem ser anunciados como recursos existentes.

Também precisamos separar objetivo de resultado medido. Afirmar que pretendemos reduzir o tempo para encontrar uma solução é válido como objetivo. Afirmar que reduzimos esse tempo exige uma comparação com dados reais e período definido.

##### Hipóteses de validação

H1: clientes conseguem descrever necessidades de forma compreensível. H2: startups encontram demandas relevantes e apresentam propostas. H3: o aceite se transforma em entrega. H4: avaliações vinculadas a trabalhos ajudam a analisar o histórico. H5: investidores percebem valor nesse histórico.

Para avaliar essas hipóteses, precisamos acompanhar a jornada. Se muitas demandas não recebem propostas, o problema pode estar no conteúdo, no público disponível ou na descoberta. Se propostas são aceitas mas não entregues, precisamos investigar execução e alinhamento de expectativas. Uma métrica isolada não explica a causa.

##### Modelo de negócio e viabilidade

Não há comprovação de cobrança implementada ou de valores aprovados nesta baseline. Portanto, preços e receitas não podem ser apresentados como realidade operacional. O estudo financeiro deve separar custos de hospedagem, manutenção, suporte e aquisição de usuários das hipóteses de receita.

Uma avaliação de viabilidade deve informar a fonte dos valores, período, premissas e cenários. O mesmo vale para concorrentes: precisamos comparar produtos com fontes verificadas, sem declarar superioridade apenas por opinião. Nesta documentação não foi realizada uma pesquisa atual de mercado.

##### Como apresentar o produto

Uma descrição compatível com o MVP é: “O StarUP conecta clientes com demandas a startups que oferecem soluções. A plataforma organiza propostas, entregas e avaliações, permitindo que participantes e investidores conheçam o histórico público das conexões”. Essa descrição evita prometer investimento, certificação ou resultado financeiro que o sistema não realiza.

##### Referências e continuidade

Consultar o resumo do módulo (`README.md`), o glossário (`../00_Governanca_Documental/GLOSSARIO_SIMPLES.md`) e o índice geral (`../README.md`). As descrições técnicas consideram o backend no commit `e2093451db2893da1ceda861584b6fdc2cd0f3b3` e o frontend no commit `14855eb5719f78cb9c4e37f1fb28173b7f841e01`, conforme o catálogo de evidências. Contexto, propostas e procedimentos são diferenciados de execução comprovada.

## Rastreabilidade e metadados

- [Catálogo de entregáveis do módulo](../../rastreabilidade/README.md#modulo-01)
- [Metadados históricos do módulo](../../metadados/README.md#modulo-01)
