---
document_id: "DOC-PI-05-STARUP-88B0E32C80BB"
title: "Módulo 03 — Engenharia de requisitos"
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

# Módulo 03 — Engenharia de requisitos

> **Leitura vigente (02/12/2026):** [Atualização consolidada](../../entrega-parte-2/atualizacao-vigente.md) · [Inspeção da main](../../entrega-parte-2/tecnica/inspecao-github.md). As informações históricas abaixo são preservadas; o ranking por regras e a simulação de contratação são os recursos verificados na main.

<!-- STARUP-PARTE-2-2026-12-02 -->
> **Atualização de 02/12/2026 — versão 2.0.** Consulte a [entrega consolidada](../../entrega-parte-2/README.md) e o [registro vigente](../../entrega-parte-2/atualizacao-vigente.md). Preservamos a análise histórica abaixo. Machine Learning e pagamentos são informados como implementados pela equipe; homologação específica não comprovada. Os valores de mercado vigentes constam em [TAM/SAM/SOM](../../entrega-parte-2/negocio/tam-sam-som.md).
<!-- /STARUP-PARTE-2-2026-12-02 -->

[← Índice mestre](../../README.md) · [Resultados vigentes](../../evidencias-publicas/README.md) · [Matriz acadêmica](../../academico/avaliacao.md)

> **Versão 2.0 — 01/12/2026.** Os estados históricos são preservados como procedência. O relatório de resultados vigentes prevalece para a rodada local atual. Os caminhos históricos entre crases identificam fontes sob guarda da equipe, não arquivos necessariamente publicados.

#### 03 — Engenharia de requisitos

> Fonte interna: `documentacao/edicao_2.0/03_Engenharia_de_Requisitos/README.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

| Controle | Valor |
|---|---|
| Identificador | DOC-03-001 |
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
| matching | Comparação que indica startups e demandas compatíveis. |
| MVP | Primeira versão com as funções essenciais para testar a proposta do produto. |
| homologação | Verificação feita pelos responsáveis para confirmar que o sistema atende ao esperado. |
| cache | Cópia temporária de dados para acelerar o acesso ou permitir uso sem conexão. |
| sessão | Mecanismo que mantém o usuário identificado após entrar na conta. |
| CSRF | Proteção contra ações enviadas por outro site sem a intenção do usuário. |
| RTO | Tempo máximo desejado para recuperar o serviço após uma falha. |
| RPO | Quantidade máxima de dados que se aceita perder, medida em tempo. |
| SLA | Compromisso de nível de serviço, como prazo de atendimento ou disponibilidade. |
| push | Notificação enviada ao navegador com autorização do usuário. |
| payload | Conteúdo de dados enviado em uma comunicação. |
| papel | Tipo de usuário que determina as ações permitidas. |

##### Leitura aprofundada

Explicação detalhada deste módulo (`DETALHAMENTO.md`): conceitos, funcionamento, exemplos, procedimentos e limites.

##### Objetivo e escopo

Documentamos os requisitos identificados no código e os critérios que usaremos para verificar cada função.

Esta ERS inicial descreve requisitos reconstruídos do código, com origem técnica e sem aprovação de negócio. Todos os RF abaixo possuem implementação identificada; comportamento integrado depende de homologação.

##### Requisitos funcionais

| ID | Requisito inferido do código | Critério preliminar |
|---|---|---|
| RF-001 | Cadastro e login por papel | Conta válida entra; dados de acesso inválidos não revelam identidade |
| RF-002 | Criar e editar demanda | Somente cliente autorizado escreve; limites de campos respeitados |
| RF-003 | Enviar uma única proposta | Startup envia uma única proposta por demanda aberta |
| RF-004 | Aceitar proposta e rejeitar concorrentes | Uma única solução aceita mesmo com concorrência |
| RF-005 | Iniciar execução e entregar | Somente startup participante executa transições válidas |
| RF-006 | Avaliar entrega e concluir | Proprietário atribui inteiro de 1 a 5 após entrega; avaliação única |
| RF-007 | Vitrine e perfis públicos | Retornar só conteúdo permitido sem identidade de investidor |
| RF-008 | Ranking de matching | Pontuação e desempate consistentes com a fórmula |
| RF-009 | Excluir conta | Sanitizar dados e impedir autenticação posterior |
| RF-010 | Tags e imagens de demandas | Até 8 tags e 4 imagens com permissões aplicadas |
| RF-011 | Push opcional | Consentimento obrigatório e payload genérico |
| RF-012 | Recomendações para startup | Não recomendar demandas já propostas pela startup |

Prioridade proposta: RF-001 a RF-009 e RF-012 Must; RF-010 e RF-011 Should. Justificativa: preservar fluxo principal, privacidade e descoberta. A equipe deve confirmar o escopo obrigatório.

##### Regras de negócio

RN-001: tipo de usuário que não pode ser alterado pela API. RN-002: uma proposta por startup/demanda. RN-003: uma solução aceita por demanda. RN-004: avaliação única, inteira entre 1 e 5, pelo dono após entrega. RN-005: investidor sem escrita de demandas/propostas/avaliações. RN-006: propostas e entregas não públicas. RN-007: demanda nova precisa ser pública para receber propostas.

##### Requisitos não funcionais

RNF-001: escrita exige sessão e CSRF; comprovar com testes de rejeição. RNF-002: respostas privadas não devem entrar no cache offline; testes do worker executados nesta versão da documentação. RNF-003: instalação reproduzível com Python/PostgreSQL/Redis e migrações; execução pendente. RNF-004: navegação por teclado e contraste devem ser avaliados; auditoria de acessibilidade pendente. RNF-005: desempenho, disponibilidade, RTO e RPO precisam de metas de negócio; nenhum SLA foi aprovado.

##### HU-001 / UC-001 — Validar uma solução

Como cliente, quero selecionar uma startup e avaliar sua entrega para resolver minha demanda. Pré-condições: conta CLIENT ativa, demanda pública aberta e startup ativa. Fluxo: criar demanda; startup propõe; cliente aceita; startup inicia e entrega; cliente avalia. Pós-condição: demanda e solução COMPLETED, avaliação registrada. Exceções: proposta duplicada, acesso por terceiro, transição inválida, nota fora da faixa, cancelamento. Critério: dados e permissões consistentes em todas as etapas.

##### Lacunas

Elicitação com usuários, requisitos acadêmicos, requisitos de suporte, metas não funcionais e aprovação do MVP permanecem pendentes. Ver matriz inicial no módulo 00.

##### Fontes, evidências e dependências

Origem dos RF: serviços dos respectivos apps; endpoints e contrato no módulo 09. Testes associados no módulo 11.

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

#### 03 — Engenharia de Requisitos: explicação detalhada

> Fonte interna: `documentacao/edicao_2.0/03_Engenharia_de_Requisitos/DETALHAMENTO.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

Equipe StarUP · Versão 2.0 · 17/11/2026 · Em revisão

Neste módulo, apresentamos os conceitos, as regras e os procedimentos que utilizamos no StarUP. Registramos os resultados disponíveis e as verificações necessárias para concluir a entrega.

##### O que é um requisito

Requisito é uma necessidade que o sistema deve atender. Um requisito funcional descreve uma ação, como publicar demanda. Um requisito não funcional descreve uma característica de qualidade, como limitar o acesso a dados privados. Uma regra de negócio determina uma condição, como permitir apenas uma proposta por startup em cada demanda.

Cada requisito deve ser claro o suficiente para gerar um teste. Evitamos frases como “o sistema deve ser rápido” sem definir qual ação, quantidade de dados e tempo aceitável. Enquanto a equipe não definir uma meta de desempenho, registramos a necessidade de medição, sem inventar um número aprovado.

##### Modelo de especificação

| Campo | O que registrar |
|---|---|
| Identificador | Código único, como RF-003. |
| Descrição | A ação ou característica esperada. |
| Origem | Código, decisão, entrevista ou regra acadêmica. |
| Justificativa | Por que a necessidade existe. |
| Prioridade | Importância para a versão. |
| Critério de aceitação | Condição observável para considerar o requisito atendido. |
| Evidência | Arquivo, teste, resultado e versão analisada. |

##### Exemplo detalhado: RF-003 — Enviar proposta

A startup autenticada envia uma proposta para uma demanda disponível e aberta. O sistema associa a proposta à startup da sessão, não a uma identidade escolhida livremente no formulário. A combinação startup/demanda deve ser única. Repetir a tentativa não pode criar outra proposta para a mesma combinação.

Pré-condições: conta ativa do papel STARTUP, perfil correspondente e demanda no escopo de leitura. Resultado esperado: solução no estado SUBMITTED e evento de histórico. Se a demanda não estiver aberta, a ação deve ser recusada. Se já houver proposta, o banco e o serviço devem impedir duplicidade. Esses comportamentos são identificados no código; o relatório de testes informa quais foram executados.

##### Exemplo detalhado: RF-004 — Aceitar proposta

O cliente proprietário escolhe uma proposta pendente. O sistema precisa garantir que duas solicitações concorrentes não deixem duas startups aceitas. O serviço usa transação e bloqueio de registros; o banco possui restrição para uma solução selecionada por demanda. Ao aceitar, a demanda passa para IN_PROGRESS e propostas pendentes concorrentes são rejeitadas com histórico.

##### Exemplo detalhado: RF-006 — Avaliar entrega

A avaliação é realizada pelo proprietário após a solução chegar a DELIVERED. A nota é inteira, de 1 a 5, e não pode ser repetida para a mesma solução. Na mesma operação, a solução e a demanda passam para COMPLETED. Assim, o registro de conclusão fica ligado à confirmação do cliente.

##### Requisitos de permissão

Investidor consulta informações permitidas, mas não publica demanda, proposta ou avaliação. Cliente não pode editar demanda de outro cliente. Startup não pode executar a transição de outra startup. Esconder botões ajuda a interface, mas a proteção precisa existir no backend, porque alguém pode tentar chamar a API diretamente.

##### Como manter a rastreabilidade

Ligar requisito à regra, serviço, rota, dados e teste. Ao encontrar divergência, registrar qual fonte descreve o desejado e qual mostra o comportamento atual. Não alterar silenciosamente o requisito para fazer uma falha parecer correta. A prioridade proposta ainda deve ser confirmada pelos responsáveis pelo produto.

##### Referências e continuidade

Consultar o resumo do módulo (`README.md`), o glossário (`../00_Governanca_Documental/GLOSSARIO_SIMPLES.md`) e o índice geral (`../README.md`). As descrições técnicas consideram o backend no commit `e2093451db2893da1ceda861584b6fdc2cd0f3b3` e o frontend no commit `14855eb5719f78cb9c4e37f1fb28173b7f841e01`, conforme o catálogo de evidências. Contexto, propostas e procedimentos são diferenciados de execução comprovada.

Material operacional adicional: ESCOPO E ACEITE DO MVP (`ESCOPO_E_ACEITE_DO_MVP.md`).

#### Escopo técnico e critérios de aceite do MVP

> Fonte interna: `documentacao/edicao_2.0/03_Engenharia_de_Requisitos/ESCOPO_E_ACEITE_DO_MVP.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


Equipe StarUP · 2.0 · 17/11/2026

Adotamos o escopo principal registrado no projeto. O aceite dos testes e a avaliação acadêmica são etapas distintas, com evidências e decisões próprias.

| Função | Critério de aceite operacional | Evidência necessária |
|---|---|---|
| Cadastro e login | Cada papel usa seus campos; sessão reconhece conta e rejeita acesso inválido | Testes de conta e execução no navegador |
| Demanda | Cliente cria e edita demanda aberta; dados persistem e limites são aplicados | Registro criado e relido após recarregar |
| Visibilidade | Privada não aparece no feed anônimo; pública volta ao escopo público | Consulta pública e visualização do proprietário |
| Proposta | Startup cria uma proposta por demanda e apenas para oportunidade válida | Testes válidos, duplicidade e estado inválido |
| Aceite | Só o proprietário aceita; permanece uma solução selecionada | Testes de permissão e concorrência |
| Execução | Só startup participante inicia e entrega na ordem permitida | Histórico e recusa de transição inválida |
| Avaliação | Só proprietário avalia entrega, com inteiro 1–5 e sem repetição | Nota, estados concluídos e cenário inválido |
| Descoberta | Matching usa fórmula e escopo declarados | Casos de pontuação e isolamento |
| Privacidade | Dados privados não aparecem em consultas públicas | Testes de projeção e contas distintas |
| Continuidade | Ambiente pode ser instalado e recuperado conforme guias | Execução limpa e restauração em ambiente separado |

##### Fora da entrega principal confirmada

Editais, eventos, pagamentos, chat e contato direto com investidores ficam como evolução futura. Transferência de investimentos, auditoria independente, convites privados e equipes com múltiplos membros por organização também não foram identificados como funções atuais. Esses recursos não compõem a implementação documentada. Se forem exigidas na entrega acadêmica, deverão virar mudança de escopo registrada.

##### Condição para liberação

O aceite deve informar versão, ambiente, cenários concluídos, falhas abertas e decisão. O relatório precisa separar recomendação técnica de decisão final. Uma aprovação parcial deve dizer qual parte cobre. Sem evidência de execução, o campo de resultado continua não verificado.

##### Inventário funcional ampliado

Os caminhos principais foram complementados com edição, filtros, visibilidade, cancelamento, tags/imagens, retirada de proposta, perfil e setor, históricos públicos, conta, exclusão e notificações opcionais. Consultar os fluxos completos (`../04_Processos_de_Negocio/FLUXOS_COMPLETOS_POR_PERFIL.md`). A inclusão atende à descrição do produto identificado; não constitui resultado de homologação nem atribui automaticamente a mesma prioridade acadêmica a todas as ações.

##### Três fluxos principais confirmados

- Cliente: publicar demanda, acompanhar e escolher proposta, acompanhar entrega e avaliar o resultado.
- Startup: consultar oportunidades, enviar proposta, iniciar a execução aceita e registrar a entrega.
- Investidor: consultar informações públicas, perfis e resultados disponíveis, respeitando a privacidade do perfil.

Cadastro, sessão, controle de acesso e as regras de transição sustentam esses fluxos. As ações complementares já documentadas continuam no inventário de testes; a confirmação acima não elimina cancelamento, visibilidade, imagens ou exceções da validação do que estiver implementado. Notificações permanecem opcionais conforme o inventário. Metas quantitativas de desempenho e critérios acadêmicos específicos não foram informados. A confirmação do escopo mantém os testes pendentes sujeitos à execução e análise.

## Rastreabilidade e metadados

- [Catálogo de entregáveis do módulo](../../rastreabilidade/README.md#modulo-03)
- [Metadados históricos do módulo](../../metadados/README.md#modulo-03)
