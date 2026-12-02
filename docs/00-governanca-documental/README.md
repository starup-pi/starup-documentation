---
document_id: "DOC-PI-05-STARUP-DE5BE428529F"
title: "Módulo 00 — Governança documental"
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

# Módulo 00 — Governança documental

> **Leitura vigente (02/12/2026):** [Atualização consolidada](../../entrega-parte-2/atualizacao-vigente.md) · [Inspeção da main](../../entrega-parte-2/tecnica/inspecao-github.md). As informações históricas abaixo são preservadas; o ranking por regras e a simulação de contratação são os recursos verificados na main.

<!-- STARUP-PARTE-2-2026-12-02 -->
> **Atualização de 02/12/2026 — versão 2.0.** Consulte a [entrega consolidada](../../entrega-parte-2/README.md) e o [registro vigente](../../entrega-parte-2/atualizacao-vigente.md). Preservamos a análise histórica abaixo. Machine Learning e pagamentos são informados como implementados pela equipe; homologação específica não comprovada. Os valores de mercado vigentes constam em [TAM/SAM/SOM](../../entrega-parte-2/negocio/tam-sam-som.md).
<!-- /STARUP-PARTE-2-2026-12-02 -->

[← Índice mestre](../../README.md) · [Resultados vigentes](../../evidencias-publicas/README.md) · [Matriz acadêmica](../../academico/avaliacao.md)

> **Versão 2.0 — 01/12/2026.** Os estados históricos são preservados como procedência. O relatório de resultados vigentes prevalece para a rodada local atual. Os caminhos históricos entre crases identificam fontes sob guarda da equipe, não arquivos necessariamente publicados.

#### 00 — Governança documental

> Fonte interna: `documentacao/edicao_2.0/00_Governanca_Documental/README.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

| Controle | Valor |
|---|---|
| Identificador | DOC-00-001 |
| Versão / data | 2.0 / 01/12/2026 |
| Autor | Equipe StarUP |
| Responsáveis pela conferência | Marlio Ramos: documentação; João Pedro, Victor Torres e Luis Augusto: partes técnicas; professores: avaliação acadêmica conforme atribuição |
| Aprovação formal | Não registrada para esta versão |
| Status | VALIDADO (documentalmente) |
| Público | Equipe StarUP, orientadores e mantenedores |

##### Termos técnicos deste módulo

As explicações abaixo ajudam a acompanhar a leitura. Nomes de arquivos, comandos e campos do sistema foram mantidos como aparecem no código.

| Termo | Explicação simples |
|---|---|
| matching | Comparação que indica startups e demandas compatíveis. |
| baseline | Versão de referência usada na análise. |
| MVP | Primeira versão com as funções essenciais para testar a proposta do produto. |
| homologação | Verificação feita pelos responsáveis para confirmar que o sistema atende ao esperado. |
| rastreabilidade | Ligação entre uma necessidade, o código que a atende e os testes correspondentes. |
| release | Versão do sistema preparada para entrega. |
| JSON | Formato de texto usado para organizar e trocar dados. |
| ADR | Registro de uma decisão importante sobre a organização técnica do sistema. |

##### Leitura aprofundada

Explicação detalhada deste módulo (`DETALHAMENTO.md`): conceitos, funcionamento, exemplos, procedimentos e limites.

##### Objetivo e escopo

Organizamos neste módulo os padrões, as fontes e o controle das versões da nossa documentação.

Controlar a origem e a manutenção desta documentação, evitando confundir função encontrada no código com função testada e aceita pelos responsáveis.

##### Política e convenções

- Módulos 00 a 16; Markdown UTF-8; arquivos auxiliares CSV, JSON, Mermaid e YAML.
- Requisitos RF/RNF/RN/HU/UC, testes CT, riscos RSK, pendências GAP e decisões ADR.
- Usar IMPLEMENTADO apenas para presença verificada no código; aprovação funcional exige execução e aceite.
- Aprovações devem registrar pessoa, data, versão, escopo e evidências. As aprovações formais ainda precisam ser registradas.
- Atualizar documentos após mudança de requisitos, migrações, endpoints ou regras; revisar a baseline antes de cada entrega.
- Arquivar versões substituídas sem apagar decisões; manter uma fonte principal e referências cruzadas.
- Não registrar dados de acesso, documentos civis, e-mails privados ou conteúdo de produção.

##### Índice dos controles

- `catalogo_evidencias.csv`: arquivos rastreados, commits e SHA-256.
- `baseline.json`: versão de referência e limitações.
- `diagnostico.md`: resumo dos achados e plano em ordem de prioridade.
- `rastreabilidade.csv`: requisito, regra, código, teste e homologação.
- `catalogo_entregaveis.csv`: todos os itens previstos no plano de documentação, com situação identificada.
- `pendencias.csv`: ações, prioridades e critérios de fechamento.
- `template_documento.md`: padrão reutilizável.
- `auditoria.md`: verificação documental e limites.

##### Glossário

MVP: menor versão útil validável. Demanda: necessidade publicada pelo cliente. Proposta: solução ofertada por startup. Entrega: registro da execução. Avaliação: nota do proprietário após entrega. Matching: ordenação por regras. Baseline: conjunto fixo de commits. Homologação: validação de cenários por responsáveis autorizados.

##### Indicadores propostos

Cobertura de requisitos = requisitos com evidência / requisitos catalogados. Cobertura de homologação = cenários aprovados / cenários planejados. Aprovação documental = documentos aprovados / documentos aplicáveis. Metas propostas: 100% dos itens críticos rastreáveis e homologados; zero segredos em documentação. Periodicidade: por release. Resultado real de aprovação formal: zero documentos aprovados. Demais métricas devem ser calculadas após consolidação do escopo.

##### Fontes, evidências e dependências

Fonte: plano de documentação do projeto e inventário de arquivos dos dois repositórios. Nenhuma norma foi declarada atendida ou certificada.

##### Riscos e pendências

Mantemos os pontos de validação deste módulo no controle de pendências. A revisão do código identifica as regras implementadas; a confirmação do funcionamento depende dos testes e das evidências do ambiente de entrega.

##### Histórico documental

| Versão | Data | Descrição |
|---|---|---|
| 1.0 | 29/10/2026 | Primeira edição da documentação do StarUP. |
| 2.0 | 01/12/2026 | Revisão de consistência e incorporação dos testes locais completos. |

Voltar ao índice mestre (`../README.md`)

##### Atualização de testes — 17/11/2026

255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Os resultados de outubro permanecem nos relatórios históricos do módulo 11.

##### Verificação autenticada do Cliente

15 cenários aprovados no alcance registrado, incluindo publicação, edição, rascunho, visibilidade e restauração de sessão. O fluxo foi concluído pela API local em novembro; a validação publicada e em navegador real permanece distinta. Para a rodada histórica do Cliente, consulte o relatório desta rodada (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_CLIENTE_AUTENTICADO_2026_10_29.md`).

##### Revisão técnica e documental

Parecer documental e correções (`PARECER_REVISAO_DOCUMENTAL.md`).

##### Validação de consistência

Achados, correções e desalinhamentos técnicos (`VALIDACAO_CONSISTENCIA.md`). O arquivo inconsistencias_e_alinhamentos.csv detalha os 15 pontos e suas providências.

##### Informações restantes

Dados reais e acessos ainda necessários (`DADOS_REAIS_PARA_CONCLUSAO.md`).

#### 00 — Governanca Documental: explicação detalhada

> Fonte interna: `documentacao/edicao_2.0/00_Governanca_Documental/DETALHAMENTO.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

Equipe StarUP · Versão 2.0 · 01/12/2026 · Em revisão

Neste módulo, apresentamos os conceitos, as regras e os procedimentos que utilizamos no StarUP. Registramos os resultados disponíveis e as verificações necessárias para concluir a entrega.

##### Como organizamos nossa documentação

A documentação é a referência de trabalho da equipe. Ela explica o produto, mostra como o sistema foi construído e orienta quem precisa usá-lo ou mantê-lo. Para localizar um assunto, começamos pelo índice geral e seguimos para o módulo correspondente. Cada módulo mantém uma visão resumida no README e a explicação aprofundada neste arquivo.

Usamos uma versão de referência do código, chamada baseline. Ela evita misturar uma regra antiga com uma alteração posterior. Um documento sobre uma rota ou tabela deve indicar o repositório, o commit e o caminho do arquivo. Quando o código mudar, conferimos se a explicação continua correta. O histórico registra o que foi alterado e por quê.

##### Como interpretar a situação de um item

| Situação | Significado prático |
|---|---|
| Implementado no código | Encontramos os arquivos e a regra correspondente. Isso não comprova sozinho o funcionamento publicado. |
| Testado em determinado cenário | Executamos os passos indicados e registramos o resultado naquele ambiente. |
| Proposto | É uma recomendação ou decisão ainda não adotada. |
| Não verificado | Não temos evidência suficiente para concluir. |
| Não aplicável | O item não faz parte do escopo definido; a justificativa deve ser registrada. |

Uma pendência é uma atividade ou informação que falta. Não é necessariamente um defeito. Por exemplo, faltar o nome do responsável por suporte é uma pendência de organização; uma requisição que retorna erro inesperado é um possível defeito técnico. Mantemos essa diferença para não gerar conclusões incorretas.

##### Procedimento de atualização

1. Identificar a mudança: requisito, tela, rota, banco, infraestrutura ou regra.
2. Localizar o documento principal desse assunto, sem criar outra explicação concorrente.
3. Atualizar o texto e os exemplos, preservando nomes de arquivos e campos.
4. Conferir requisitos, testes e manuais relacionados.
5. Registrar a fonte e o commit da mudança.
6. Pedir revisão a quem conhece a parte alterada.
7. Registrar a decisão de aprovação quando ela ocorrer.

##### Revisão e aprovação

Revisão é a conferência do conteúdo. Aprovação é a confirmação de que o responsável aceita aquela versão para a finalidade definida. Não representa uma certificação externa. Uma pessoa pode aprovar o texto de um manual sem afirmar que todos os testes de infraestrutura passaram. O registro precisa indicar exatamente o que foi aprovado.

O catálogo de entregáveis funciona como uma lista de controle. Seus 521 itens incluem campos, subseções e artefatos: não correspondem a 521 documentos concluídos. Devemos avaliar cada item conforme o MVP real, justificar exclusões e detalhar os itens aplicáveis.

##### Exemplo de rastreabilidade

A necessidade de escolher uma startup está ligada ao requisito de aceitar proposta, ao serviço de transição de soluções e aos testes de concorrência. Se o comportamento do aceite mudar, revisamos esses três pontos. Assim conseguimos entender o impacto de uma alteração sem depender da memória de uma pessoa.

##### Cuidados com as evidências

Logs devem mostrar o necessário para entender o resultado, sem senhas, cookies, tokens ou documentos civis. Um print de tela prova apenas o que aparece na imagem. Uma lista de testes coletados prova que os testes foram identificados, não que foram executados. Relatórios históricos devem manter sua data para não serem confundidos com a rodada atual.

##### Referências e continuidade

Consultar o resumo do módulo (`README.md`), o glossário (`../00_Governanca_Documental/GLOSSARIO_SIMPLES.md`) e o índice geral (`../README.md`). As descrições técnicas consideram o backend no commit `e2093451db2893da1ceda861584b6fdc2cd0f3b3` e o frontend no commit `14855eb5719f78cb9c4e37f1fb28173b7f841e01`, conforme o catálogo de evidências. Contexto, propostas e procedimentos são diferenciados de execução comprovada.

#### Glossário técnico em linguagem simples

> Fonte interna: `documentacao/edicao_2.0/00_Governanca_Documental/GLOSSARIO_SIMPLES.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


Equipe StarUP

Versão 2.0 · 17/11/2026

Este glossário explica os termos usados na documentação do StarUP. Os nomes técnicos permanecem para ajudar a equipe a localizar o mesmo assunto no código.

| Termo | Significado |
|---|---|
| ADR | Registro de uma decisão importante sobre a organização técnica do sistema. |
| API | Conjunto de rotas e regras para a comunicação entre sistemas. |
| backend | Parte que processa as ações e aplica as regras do sistema. |
| backup | Cópia de segurança dos dados. |
| baseline | Versão de referência usada na análise. |
| branch | Linha de trabalho separada no histórico do código. |
| build | Etapa que prepara os arquivos para execução ou publicação. |
| cache | Cópia temporária de dados para acelerar o acesso ou permitir uso sem conexão. |
| CI/CD | Automação da verificação e da preparação ou publicação de versões. |
| commit | Registro de uma alteração no histórico do código. |
| cookie | Pequeno dado guardado pelo navegador e enviado ao servidor conforme suas regras. |
| coorte | Grupo de registros ou usuários analisados no mesmo período. |
| CORS | Regras que controlam quais sites podem ler respostas do servidor pelo navegador. |
| CSRF | Proteção contra ações enviadas por outro site sem a intenção do usuário. |
| dependência | Biblioteca ou ferramenta da qual o sistema precisa para funcionar. |
| deploy | Publicação de uma versão do sistema para acesso dos usuários. |
| E2E | Teste do fluxo completo, passando pela interface e pelo servidor. |
| endpoint | Endereço da API usado para uma ação ou consulta. |
| FK | Chave estrangeira, que liga um registro a outro no banco de dados. |
| framework | Estrutura pronta que ajuda a desenvolver o sistema. |
| frontend | Parte do sistema que o usuário vê e utiliza. |
| heurística | Conjunto de regras usado para calcular uma recomendação. |
| homologação | Verificação feita pelos responsáveis para confirmar que o sistema atende ao esperado. |
| HTTP | Protocolo de comunicação usado entre navegador e servidor. |
| JSON | Formato de texto usado para organizar e trocar dados. |
| legado | Parte anterior do sistema que ainda foi mantida. |
| lock | Arquivo que fixa versões de dependências para tornar a instalação mais previsível. |
| matching | Comparação que indica startups e demandas compatíveis. |
| mesma origem | Mesmo protocolo, domínio e porta usados pelo navegador. |
| migração | Alteração controlada da estrutura do banco de dados. |
| MoSCoW | Forma de priorizar o que é obrigatório, importante, opcional ou ficará para depois. |
| MVP | Primeira versão com as funções essenciais para testar a proposta do produto. |
| OpenAPI | Formato usado para descrever as rotas, os dados e as respostas de uma API. |
| outbox | Fila persistente de mensagens que ainda precisam ser enviadas. |
| paginação | Divisão dos resultados em partes menores. |
| papel | Tipo de usuário que determina as ações permitidas. |
| payload | Conteúdo de dados enviado em uma comunicação. |
| PO | Responsável por orientar as prioridades e o valor do produto. |
| PR | Pedido de revisão e inclusão de alterações no código. |
| proxy | Intermediário que encaminha uma requisição para outro servidor. |
| proxy de entregas | Estimativa indireta baseada na quantidade de entregas. |
| push | Notificação enviada ao navegador com autorização do usuário. |
| PWA | Aplicação web que pode ser instalada e oferecer recursos limitados sem conexão. |
| QA | Atividades de verificação da qualidade do software. |
| RACI | Quadro que indica quem executa, aprova, é consultado e recebe informação. |
| rastreabilidade | Ligação entre uma necessidade, o código que a atende e os testes correspondentes. |
| release | Versão do sistema preparada para entrega. |
| repositório | Local onde o código e seu histórico são organizados. |
| restore | Restauração dos dados a partir de uma cópia de segurança. |
| rollback | Retorno controlado a uma versão anterior. |
| RPO | Quantidade máxima de dados que se aceita perder, medida em tempo. |
| RTO | Tempo máximo desejado para recuperar o serviço após uma falha. |
| runbook | Passo a passo para resolver uma situação de operação ou suporte. |
| runtime | Ambiente ou momento em que o sistema é executado. |
| SBOM | Lista dos componentes e bibliotecas usados pelo software. |
| schema | Estrutura dos dados ou descrição do contrato de uma API, conforme o contexto. |
| selectors | Funções que organizam consultas e limitam quais dados podem ser lidos. |
| serializers | Componentes que validam e organizam os dados recebidos e enviados pela API. |
| service worker | Arquivo JavaScript executado pelo navegador para tarefas como cache e notificações. |
| services | Funções que executam as regras de negócio. |
| sessão | Mecanismo que mantém o usuário identificado após entrar na conta. |
| shell | Conjunto básico de arquivos da interface, no contexto da PWA. |
| SLA | Compromisso de nível de serviço, como prazo de atendimento ou disponibilidade. |
| teste rápido das funções principais | Teste rápido das funções essenciais após instalar ou publicar o sistema. |
| storage | Local usado para guardar arquivos. |
| TLS | Proteção que cifra a comunicação entre navegador e servidor. |
| UUID | Identificador usado para distinguir registros. |
| VAPID | Chaves que identificam o servidor no envio de notificações web. |
| views | Componentes que recebem requisições e devolvem respostas. |
| WCAG | Diretrizes usadas para avaliar a acessibilidade de conteúdo web. |
| índice | Estrutura do banco que ajuda a localizar registros com mais rapidez. |

Voltar ao índice (`../README.md`)

#### Controle de versão documental

> Fonte interna: `documentacao/edicao_2.0/00_Governanca_Documental/CONTROLE_DE_VERSAO.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


| Campo | Valor |
|---|---|
| Documento | Documentação do projeto StarUP — 17 módulos |
| Versão | 2.0 |
| Edição | Segunda edição |
| Data | 17/11/2026 |
| Referência documental da equipe | Marlio Ramos |
| Preparação desta edição | Consolidação técnica assistida por Codex, a pedido do usuário |
| Arquivo de entrega | StarUP_Documentacao_v2.0.zip |
| Aceite formal | Não registrado |

##### Histórico

| Versão | Data | Descrição |
|---|---|---|
| 1.0 | 29/10/2026 | Primeira edição, com validação parcial e patches propostos. |
| 2.0 | 01/12/2026 | Revisão de consistência, suíte PostgreSQL completa, fluxo HTTP e restauração locais, evidências e pendências atualizadas. |

A versão do documento é distinta dos commits, bibliotecas e identificadores de rodadas. Os relatórios históricos preservam suas versões e datas; não são o estado vigente. A edição 2.0 não atribui revisão ou aprovação humana a integrante ou professor.

#### Registro de decisões de escopo e organização

> Fonte interna: `documentacao/edicao_2.0/00_Governanca_Documental/REGISTRO_ESCOPO_E_ORGANIZACAO.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


Equipe StarUP · Versão 2.0 · 01/12/2026

##### Origem das decisões

Consolidamos neste registro as informações de cadastro e as decisões de escopo e organização registradas no cadastro do projeto. O registro separa as definições de cadastro e escopo do aceite dos testes e da avaliação acadêmica.

##### Composição da equipe

Nosso cadastro reúne seis integrantes, com nomes, funções e perfis GitHub no módulo 16. Giseli Felix utiliza https://github.com/giseli25. O vínculo de https://github.com/GuilhermeHRL com Guilherme Ramos está confirmado.

##### Organização operacional

João Pedro coordena a operação. Luís Augusto cuida do backend e do banco. Victor Torres cuida do frontend. Marlio Ramos mantém a documentação. Os acessos aos serviços, os substitutos e os prazos operacionais ainda precisam de registro.

##### Escopo principal

- Cliente: publicar demanda, acompanhar e escolher proposta, acompanhar entrega e avaliar o resultado.
- Startup: consultar oportunidades, propor uma solução, iniciar a execução aceita e registrar a entrega.
- Investidor: consultar informações públicas, perfis e resultados disponíveis.

Editais, eventos, pagamentos, chat e contato direto com investidores ficam como evolução futura. As descrições conceituais desses recursos não constituem comprovação de implementação. Mantemos os critérios detalhados e as ações complementares no módulo 03 e no roteiro de testes.

##### Canal de atendimento

Utilizamos [endereço de e-mail reservado] para suporte do StarUP e solicitações sobre dados pessoais, conforme o cadastro do projeto. O contato foi registrado no registro de canal de atendimento. O responsável pelo acompanhamento da caixa e o prazo de resposta não foram informados. O contato, por si só, não define o controlador dos dados.

##### Situação da entrega

As decisões de cadastro, organização e escopo estão registradas. Permanecem sem confirmação o controlador dos dados, os operadores, os prazos de retenção, a configuração efetiva da hospedagem, a rubrica, o prazo e o formato da entrega acadêmica. Os testes não executados e os aceites técnico, documental e acadêmico seguem seus próprios critérios de encerramento.

## Rastreabilidade e metadados

- [Catálogo de entregáveis do módulo](../../rastreabilidade/README.md#modulo-00)
- [Metadados históricos do módulo](../../metadados/README.md#modulo-00)

## Validação em Pull Requests

O workflow `.github/workflows/validar-documentacao.yml` executa o validador Docs-as-Code em cada PR e push para main, com permissão somente leitura. A simulação local valida o script; a execução remota depende da publicação. O manifesto deve ser regenerado sempre que houver alterações.
