---
document_id: "DOC-PI-05-STARUP-4CF5FC2EAF0B"
title: "Módulo 04 — Processos de negócio"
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

# Módulo 04 — Processos de negócio

> **Leitura vigente (02/12/2026):** [Atualização consolidada](../../entrega-parte-2/atualizacao-vigente.md) · [Inspeção da main](../../entrega-parte-2/tecnica/inspecao-github.md). As informações históricas abaixo são preservadas; o ranking por regras e a simulação de contratação são os recursos verificados na main.

**Relatório integrado de regras de negócios, tecnologias e High Tech:** [Markdown](../../entrega-parte-2/tecnica/regras-de-negocio-e-high-tech.md) · [PDF](../../entrega-parte-2/arquivos/StarUP_Relatorio_Regras_de_Negocio_e_High_Tech_2.0.pdf).

<!-- STARUP-PARTE-2-2026-12-02 -->
> **Atualização de 02/12/2026 — versão 2.0.** Consulte a [entrega consolidada](../../entrega-parte-2/README.md) e o [registro vigente](../../entrega-parte-2/atualizacao-vigente.md). Preservamos a análise histórica abaixo. Machine Learning e pagamentos são informados como implementados pela equipe; homologação específica não comprovada. Os valores de mercado vigentes constam em [TAM/SAM/SOM](../../entrega-parte-2/negocio/tam-sam-som.md).
<!-- /STARUP-PARTE-2-2026-12-02 -->

[← Índice mestre](../../README.md) · [Resultados vigentes](../../evidencias-publicas/README.md) · [Matriz acadêmica](../../academico/avaliacao.md)

> **Versão 2.0 — 01/12/2026.** Os estados históricos são preservados como procedência. O relatório de resultados vigentes prevalece para a rodada local atual. Os caminhos históricos entre crases identificam fontes sob guarda da equipe, não arquivos necessariamente publicados.

#### 04 — Processos de negócio

> Fonte interna: `documentacao/edicao_2.0/04_Processos_de_Negocio/README.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

| Controle | Valor |
|---|---|
| Identificador | DOC-04-001 |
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

##### Leitura aprofundada

Explicação detalhada deste módulo (`DETALHAMENTO.md`): conceitos, funcionamento, exemplos, procedimentos e limites.

##### Objetivo e escopo

Descrevemos o caminho que liga a demanda do cliente à proposta, à entrega e à avaliação da startup.

Descrever o processo implementado de validação, com responsabilidade explícita.

##### Fluxo principal implementado

Cliente cria demanda pública → startup envia proposta → cliente aceita uma proposta → demais propostas pendentes são rejeitadas → startup inicia trabalho → startup registra entrega → cliente avalia → sistema conclui demanda/solução e publica resultado quando permitido.

##### Exceções e pontos de controle

Cliente pode rejeitar proposta; startup pode retirar proposta pendente. Aceite é transacional, com bloqueio da demanda. Entrega exige conteúdo. Conclusão exige avaliação válida do proprietário. Cliente controla visibilidade e cancelamento conforme serviços de demandas. Privacidade deve ser conferida em toda leitura.

##### Processos fora do MVP

Chat, pagamentos, investimento financeiro, convites privados e auditoria independente não foram identificados como funcionalidades atuais. A decisão de investimento ocorre fora do fluxo financeiro da plataforma.

##### Modelagem

O diagrama de estados editável está no módulo 06. Ele é um diagrama de estados, não BPMN. Modelo BPMN com pools, eventos e gateways ainda deve ser validado com os responsáveis; não foi fabricado como processo aprovado.

##### Fontes, evidências e dependências

Backend: `solutions/services.py`, `reviews/services.py`, `demands/services.py`.

##### Riscos e pendências

Mantemos os pontos de validação deste módulo no controle de pendências. A revisão do código identifica as regras implementadas; a confirmação do funcionamento depende dos testes e das evidências do ambiente de entrega.

##### Histórico documental

| Versão | Data | Descrição |
|---|---|---|
| 1.0 | 29/10/2026 | Primeira edição da documentação do StarUP. |
| 2.0 | 17/11/2026 | Revisão de consistência e incorporação dos testes locais completos. |

Voltar ao índice mestre (`../README.md`)

##### Fluxos completos e ações complementares

Cliente, Startup, Investidor, ações comuns e regras de transição (`FLUXOS_COMPLETOS_POR_PERFIL.md`). Ações incluídas na documentação não representam testes adicionais executados.

#### 04 — Processos de Negocio: explicação detalhada

> Fonte interna: `documentacao/edicao_2.0/04_Processos_de_Negocio/DETALHAMENTO.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

Equipe StarUP · Versão 2.0 · 17/11/2026 · Em revisão

Neste módulo, apresentamos os conceitos, as regras e os procedimentos que utilizamos no StarUP. Registramos os resultados disponíveis e as verificações necessárias para concluir a entrega.

##### Visão do processo principal

O processo começa com uma necessidade do cliente e termina com uma entrega confirmada. A plataforma registra as etapas para que os participantes conheçam a situação da conexão. A demanda e a proposta são registros diferentes: uma demanda pode receber várias propostas, mas somente uma startup pode ser selecionada na regra atual.

##### Etapas, responsáveis e resultados

| Etapa | Quem atua | O que faz | Resultado |
|---|---|---|---|
| Publicar | Cliente | Descreve demanda, categoria e visibilidade | Demanda OPEN. |
| Propor | Startup | Envia texto de proposta | Solução SUBMITTED. |
| Selecionar | Cliente proprietário | Aceita uma proposta | Solução ACCEPTED e demanda IN_PROGRESS. |
| Iniciar | Startup selecionada | Registra início | Solução IN_PROGRESS. |
| Entregar | Startup selecionada | Registra texto da entrega | Solução DELIVERED. |
| Avaliar | Cliente proprietário | Atribui nota válida | Demanda e solução COMPLETED. |

A demanda entra em andamento no aceite; a solução entra em andamento quando a startup inicia. A diferença é importante para não interpretar os dois registros como se tivessem sempre o mesmo estado.

##### Processo alternativo: rejeição e retirada

Enquanto a proposta está SUBMITTED, o cliente pode rejeitar e a startup pode retirar. Aceitar uma proposta também rejeita outras propostas pendentes daquela demanda. A regra de uma proposta por startup/demanda permanece: retirar uma proposta não significa que seja permitido criar outra para o mesmo par.

##### Processo alternativo: cancelamento de demanda

O serviço permite cancelamento pelo proprietário quando a demanda está OPEN. As propostas ainda pendentes são rejeitadas e recebem histórico. O cancelamento não deve ser tratado como exclusão física. Antes de aplicá-lo, a interface e o manual precisam deixar claro o efeito sobre a oportunidade.

##### Edição e visibilidade

A alteração do conteúdo da demanda é restrita à situação OPEN. Fora dela, o serviço admite somente mudança de visibilidade. Isso evita reescrever uma necessidade enquanto uma solução já está sendo executada. A visibilidade pública permite descoberta; a privada restringe o acesso conforme a participação.

##### Pontos de controle

No cadastro, verificar papel e dados obrigatórios. Na publicação, verificar autoria e campos. Na proposta, verificar disponibilidade e duplicidade. No aceite, garantir exclusividade. Na entrega, exigir conteúdo. Na avaliação, confirmar proprietário, estado e nota. Em todas as leituras, aplicar as regras de visibilidade.

##### O que fica fora deste processo

A negociação de valores, o contrato financeiro, o pagamento e a decisão de investimento não são processados pelo MVP identificado. Um registro COMPLETED confirma a conclusão do fluxo da plataforma, não uma auditoria independente da qualidade técnica ou do resultado financeiro da solução.

##### Referências e continuidade

Consultar o resumo do módulo (`README.md`), o glossário (`../00_Governanca_Documental/GLOSSARIO_SIMPLES.md`) e o índice geral (`../README.md`). As descrições técnicas consideram o backend no commit `e2093451db2893da1ceda861584b6fdc2cd0f3b3` e o frontend no commit `14855eb5719f78cb9c4e37f1fb28173b7f841e01`, conforme o catálogo de evidências. Contexto, propostas e procedimentos são diferenciados de execução comprovada.

#### Fluxos completos por perfil e regras do StarUP

> Fonte interna: `documentacao/edicao_2.0/04_Processos_de_Negocio/FLUXOS_COMPLETOS_POR_PERFIL.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


Equipe StarUP · Atualização 2.0 · 17/11/2026

Incluímos nesta descrição os caminhos principais e as ações complementares identificadas no código de referência. A inclusão na documentação não transforma um cenário não executado em teste aprovado. Os relatórios do módulo 11 informam o alcance real das verificações.

##### 1. Cliente — publicar uma necessidade e confirmar o resultado

###### Acesso e preparação

1. Cadastrar uma conta Cliente, com os campos correspondentes a pessoa física ou jurídica.
2. Entrar e conferir a identificação da conta.
3. Consultar Minhas demandas e filtrar a lista entre todas, públicas e privadas.

###### Publicação e manutenção da demanda

4. Criar demanda com título, descrição e categoria.
5. Adicionar tags e imagens, quando necessário. Limites: até oito tags de até 30 caracteres e quatro imagens de até 5 MB cada, com validações adicionais do servidor.
6. Conferir a visibilidade antes de enviar. Pública permite descoberta; privada restringe a consulta conforme propriedade e participação.
7. Enviar e conferir a confirmação de gravação.
8. Editar o conteúdo enquanto a demanda estiver aberta.
9. Alternar entre pública e privada. Mudar visibilidade não equivale a cancelar nem excluir.
10. Cancelar a demanda enquanto estiver aberta, quando for necessário encerrar a oportunidade. O serviço rejeita as propostas ainda pendentes e registra histórico.

###### Matching, proposta e execução

11. Usar Encontrar startups para consultar o ranking relativo à demanda.
12. Abrir perfis públicos para conhecer descrição, setor, avaliações e histórico disponível.
13. Consultar propostas recebidas para suas demandas.
14. Aceitar ou rejeitar uma proposta pendente. Somente o proprietário pode executar essa decisão.
15. Ao aceitar uma proposta, o sistema seleciona uma startup e rejeita as demais propostas pendentes da mesma demanda.
16. Acompanhar início e entrega pela startup selecionada.
17. Após o registro da entrega, atribuir uma nota inteira de 1 a 5. A avaliação confirma a conclusão da solução e da demanda.

###### Limites importantes

Não é permitido editar livremente o conteúdo quando a demanda deixa de estar OPEN; o serviço permite apenas alteração de visibilidade nessa situação. Cancelamento pelo fluxo atual exige OPEN. Uma entrega aguardando nota permanece DELIVERED. A confirmação não representa auditoria financeira ou independente.

##### 2. Startup — encontrar oportunidade, propor e entregar

###### Acesso e perfil

1. Cadastrar uma conta Startup e entrar.
2. Preencher e manter nome, descrição, site e setor do próprio perfil.
3. Conferir as informações públicas, pois elas apoiam a decisão do cliente e a comparação de setor.

###### Descoberta e proposta

4. Consultar a vitrine e as demandas disponíveis.
5. Consultar demandas recomendadas para sua startup.
6. Abrir o detalhe de uma demanda pública e aberta, conferir contexto e requisitos.
7. Enviar uma proposta com a solução pretendida.
8. Acompanhar a proposta; retirar enquanto estiver pendente, se necessário.
9. Aguardar o aceite do cliente. A startup não pode aceitar a própria proposta no lugar dele.

###### Execução e resultado

10. Após o aceite, registrar o início da execução.
11. Registrar a entrega com o texto exigido.
12. Aguardar avaliação do cliente.
13. Consultar o resultado e os dados públicos de histórico e avaliações.

###### Limites importantes

A combinação startup/demanda é única. Retirar a proposta ou recebê-la como rejeitada não autoriza uma segunda proposta para a mesma demanda na versão de referência analisada. Recomendações excluem demandas já propostas pela startup, mesmo após retirada ou rejeição. Só a startup participante pode iniciar e entregar sua solução. O estado deve seguir a sequência permitida; não é possível pular diretamente de proposta enviada para entrega concluída.

##### 3. Investidor — consultar oportunidades e resultados

1. Cadastrar uma conta Investidor com os campos previstos e entrar.
2. Consultar a vitrine de conteúdos públicos.
3. Consultar a vitrine de tração e sua pontuação.
4. Abrir perfis públicos de startups e clientes.
5. Consultar os históricos de demandas públicas e resultados disponibilizados, usando os filtros existentes.
6. Analisar avaliações e quantidade de entregas concluídas, considerando os limites da fórmula.

###### Limites importantes

O perfil de investidor é de consulta. Ele não publica demandas, não envia propostas, não registra entregas e não avalia soluções. Não há processamento de transferência financeira, compra de participação ou contrato de investimento no MVP identificado.

A identidade do investidor não aparece em um diretório público de participantes. A plataforma mantém dados de autenticação, portanto esse isolamento não representa anonimização irreversível. O histórico público não inclui propostas privadas ou acesso a trabalhos fora do escopo público.

##### 4. Ações comuns às contas cadastradas

- Entrar, consultar a própria conta e sair.
- Solicitar exclusão conforme as condições e o alcance descritos no módulo de privacidade.
- Utilizar notificações opcionais quando houver consentimento, permissão do navegador e configuração operacional adequada.
- Consultar política de privacidade e conteúdos públicos permitidos.

A exclusão de conta não deve ser descrita como eliminação física de todos os vínculos e backups. O código sanitiza identificadores e conteúdos conforme a rotina de privacidade. Notificações push dependem também da infraestrutura; sua presença na interface não comprova envio real.

##### 5. Três contextos de matching

| Contexto | Para quem serve | O que compara | Regra importante |
|---|---|---|---|
| Vitrine geral de tração | Consulta pública e investidor | Histórico de startups ativas | Setor fica fixado em 1 porque não há demanda alvo. |
| Startups por demanda | Cliente que analisa sua necessidade, respeitando o escopo da rota | Setor da demanda e histórico das startups | Pode mudar a pontuação em relação à vitrine geral. |
| Demandas recomendadas | Startup autenticada | Demandas públicas abertas e setor/histórico da própria startup | Exclui demandas com proposta anterior da mesma startup. |

O score não é percentual de probabilidade de sucesso. Os fatores de impacto e maturidade usam entregas concluídas; propostas pendentes não contam como execução finalizada. Os detalhes matemáticos estão no módulo 14.

##### 6. Estados e transições

| Registro | Estado | Significado |
|---|---|---|
| Demanda | OPEN | Aberta para o fluxo de oportunidade. |
| Demanda | IN_PROGRESS | Uma proposta foi aceita; conexão em execução. |
| Demanda | COMPLETED | Entrega confirmada pela avaliação do cliente. |
| Demanda | CANCELLED | Oportunidade cancelada conforme regra de estado. |
| Solução | SUBMITTED | Proposta enviada e pendente. |
| Solução | ACCEPTED | Proposta selecionada pelo cliente. |
| Solução | IN_PROGRESS | Startup registrou o início. |
| Solução | DELIVERED | Entrega registrada, aguardando avaliação. |
| Solução | COMPLETED | Entrega avaliada e confirmada. |
| Solução | REJECTED | Proposta rejeitada. |
| Solução | WITHDRAWN | Proposta retirada pela startup. |

No aceite, a demanda entra em IN_PROGRESS enquanto a solução entra em ACCEPTED. São registros com ciclos relacionados, mas não idênticos. A visibilidade PUBLIC/PRIVATE é uma característica separada desses estados.

##### 7. Como verificar os fluxos

Executar caminho válido e suas exceções: campos inválidos, outro proprietário, outra startup, investidor tentando escrever, duplicidade, transição fora da ordem e nota repetida. Usar dados fictícios e preservar os registros que não pertencem ao teste.

Os resultados históricos do Cliente cobrem a rodada de outubro no navegador. Em 17/11/2026, a cadeia completa de proposta, aceite, início, entrega e avaliação foi concluída por HTTP local, com recusas de acesso e exceções, e a suíte PostgreSQL passou. Ainda falta a jornada completa na interface em navegador real e no ambiente publicado.

##### Fontes

Backend de referência: e2093451db2893da1ceda861584b6fdc2cd0f3b3. Consultar services e selectors de demands, solutions, reviews e profiles, matchmaking.py, accounts e privacy. Frontend de referência: 14855eb5719f78cb9c4e37f1fb28173b7f841e01. O módulo 09 mantém o contrato OpenAPI. A documentação de uma função não confirma por si só sua prioridade na avaliação acadêmica.

## Rastreabilidade e metadados

- [Catálogo de entregáveis do módulo](../../rastreabilidade/README.md#modulo-04)
- [Metadados históricos do módulo](../../metadados/README.md#modulo-04)
