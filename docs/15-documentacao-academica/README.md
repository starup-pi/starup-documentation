---
document_id: "DOC-PI-05-STARUP-37B2A2994587"
title: "Módulo 15 — Manuais, entrega e documentação acadêmica"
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

# Módulo 15 — Manuais, entrega e documentação acadêmica

> **Leitura vigente (02/12/2026):** [Atualização consolidada](../../entrega-parte-2/atualizacao-vigente.md) · [Inspeção da main](../../entrega-parte-2/tecnica/inspecao-github.md). As informações históricas abaixo são preservadas; o ranking por regras e a simulação de contratação são os recursos verificados na main.

**Relatório integrado de regras de negócios, tecnologias e High Tech:** [Markdown](../../entrega-parte-2/tecnica/regras-de-negocio-e-high-tech.md) · [PDF](../../entrega-parte-2/arquivos/StarUP_Relatorio_Regras_de_Negocio_e_High_Tech_2.0.pdf).

<!-- STARUP-PARTE-2-2026-12-02 -->
> **Atualização de 02/12/2026 — versão 2.0.** Consulte a [entrega consolidada](../../entrega-parte-2/README.md) e o [registro vigente](../../entrega-parte-2/atualizacao-vigente.md). Preservamos a análise histórica abaixo. Machine Learning e pagamentos são informados como implementados pela equipe; homologação específica não comprovada. Os valores de mercado vigentes constam em [TAM/SAM/SOM](../../entrega-parte-2/negocio/tam-sam-som.md).
<!-- /STARUP-PARTE-2-2026-12-02 -->

[← Índice mestre](../../README.md) · [Resultados vigentes](../../evidencias-publicas/README.md) · [Matriz acadêmica](../../academico/avaliacao.md)

> **Versão 2.0 — 01/12/2026.** Os estados históricos são preservados como procedência. O relatório de resultados vigentes prevalece para a rodada local atual. Os caminhos históricos entre crases identificam fontes sob guarda da equipe, não arquivos necessariamente publicados.

#### 15 — Manuais, entrega e documentação acadêmica

> Fonte interna: `documentacao/edicao_2.0/15_Manuais_Entrega_e_Documentacao_Academica/README.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

| Controle | Valor |
|---|---|
| Identificador | DOC-15-001 |
| Versão / data | 2.0 / 01/12/2026 |
| Autor | Equipe StarUP |
| Responsáveis pela conferência | Marlio Ramos: documentação; João Pedro, Victor Torres e Luis Augusto: partes técnicas; professores: avaliação acadêmica conforme atribuição |
| Aprovação formal | Não registrada para esta versão |
| Status | AGUARDANDO VALIDAÇÃO |
| Público | Equipe StarUP, orientadores e mantenedores |

##### Termos técnicos deste módulo

As explicações abaixo ajudam a acompanhar a leitura. Nomes de arquivos, comandos e campos do sistema foram mantidos como aparecem no código.

| Termo | Explicação simples |
|---|---|
| matching | Comparação que indica startups e demandas compatíveis. |
| baseline | Versão de referência usada na análise. |
| MVP | Primeira versão com as funções essenciais para testar a proposta do produto. |
| homologação | Verificação feita pelos responsáveis para confirmar que o sistema atende ao esperado. |
| papel | Tipo de usuário que determina as ações permitidas. |

##### Leitura aprofundada

Explicação detalhada deste módulo (`DETALHAMENTO.md`): conceitos, funcionamento, exemplos, procedimentos e limites.

##### Objetivo e escopo

Reunimos os guias de uso e desenvolvimento e a estrutura prevista para a apresentação acadêmica do projeto.

##### Guia rápido — cliente

Cadastrar papel cliente com campos solicitados; autenticar; publicar demanda com categoria, descrição e referências; acompanhar propostas; selecionar uma; acompanhar entrega; atribuir nota de 1 a 5 para confirmar conclusão. Conferir visibilidade antes de publicar conteúdo. Acompanhar erros sem reenviar repetidamente se houver dúvida sobre confirmação.

##### Guia rápido — startup

Cadastrar perfil e setor; consultar demandas/recomendações; abrir detalhe e enviar proposta; acompanhar aceite; iniciar execução; registrar entrega; consultar avaliação e histórico. Uma proposta por demanda; retirada não permite reapresentação na mesma demanda na baseline.

##### Guia rápido — investidor

Consultar vitrine, perfis e resultados públicos. O perfil de investidor não publica demandas, propostas ou avaliações. Pontuação não é garantia de retorno nem certificação. A plataforma não processa investimento no MVP.

##### Guia rápido — administrador

Usar conta operacional autorizada; não usar o papel investidor como administrador. Acesso à identidade no admin é restrito a superusuários conforme arquitetura. Definir política de acesso e auditoria antes de produção.

##### Onboarding de desenvolvimento

Ler módulos 01/03/07, obter os repositórios e seguir o módulo 12. A baseline foi clonada, instalada em ambiente Python isolado e testada com PostgreSQL local em novembro. A execução Docker/Compose, a implantação publicada e a transferência para outro mantenedor ainda não foram comprovadas.

##### Relatório acadêmico — roteiro

Introdução: problema de validação de startups. Justificativa: conexão com demandas reais. Objetivo: implementar e avaliar o fluxo de validação. Fundamentação: incluir fontes consultadas sobre requisitos, arquitetura, marketplace e qualidade. Metodologia: descrever práticas reais da equipe. Desenvolvimento: arquitetura, modelos, dados e implementação. Resultados: apenas testes e validações comprovados. Discussão: limitações de matching, privacidade e operação. Conclusão: responder objetivos sem declarar impacto não medido. Apêndices: modelos, contratos e casos de teste. Anexos: materiais externos autorizados.

Professores cadastrados: Geraldo Gomes e Andre Silva. Rubrica, atribuições acadêmicas específicas, prazo e padrão institucional ainda não foram fornecidos. Não afirmar conformidade ABNT sem confirmar normas e exigências institucionais.

##### Checklist de entrega do projeto

Commits fixados; instruções e contratos disponíveis; testes registrados; segredos ausentes; responsáveis definidos; riscos residuais aceitos; homologação e termo de aceite preenchidos no módulo 11. Os últimos itens permanecem pendentes.

##### Fontes, evidências e dependências

Consultar o catálogo de evidências no módulo 00. Dependências: requisitos (03), código nos commits registrados e validação pelos responsáveis.

##### Riscos e pendências

Mantemos os pontos de validação deste módulo no controle de pendências. A revisão do código identifica as regras implementadas; a confirmação do funcionamento depende dos testes e das evidências do ambiente de entrega.

##### Histórico documental

| Versão | Data | Descrição |
|---|---|---|
| 1.0 | 29/10/2026 | Primeira edição da documentação do StarUP. |
| 2.0 | 01/12/2026 | Revisão de consistência e incorporação dos testes locais completos. |

Voltar ao índice mestre (`../README.md`)

##### Referência cadastrada

Professores e/ou protótipo (`REFERENCIAS_ACADEMICAS.md`).

##### Fluxos completos e ações complementares

Cliente, Startup, Investidor, ações comuns e regras de transição (`../04_Processos_de_Negocio/FLUXOS_COMPLETOS_POR_PERFIL.md`). Ações incluídas na documentação não representam testes adicionais executados.

##### Revisão técnica e documental

Relatório técnico acadêmico (`RELATORIO_TECNICO_ACADEMICO.md`).

##### Conferência acadêmica preparatória

Pré-avaliação da entrega (`PRE_AVALIACAO_ACADEMICA.md`).

#### 15 — Manuais Entrega e Documentacao Academica: explicação detalhada

> Fonte interna: `documentacao/edicao_2.0/15_Manuais_Entrega_e_Documentacao_Academica/DETALHAMENTO.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

Equipe StarUP · Versão 2.0 · 01/12/2026 · Em revisão

Neste módulo, apresentamos os conceitos, as regras e os procedimentos que utilizamos no StarUP. Registramos os resultados disponíveis e as verificações necessárias para concluir a entrega.

##### Manual do Cliente

Entre na conta Cliente e abra Minhas demandas. Para criar uma oportunidade, escolha Nova demanda, preencha título, descrição e categoria e confira a visibilidade. Use tags para organizar o assunto e imagens apenas quando puderem ser compartilhadas com o público escolhido. Ao enviar, aguarde a confirmação antes de repetir o clique.

Uma demanda aberta pode ser editada. Para ocultar da vitrine, use Tornar privada; isso não cancela o trabalho. Para receber propostas de startups que ainda não participam, a oportunidade precisa estar pública. Acompanhe Propostas recebidas e confira conteúdo antes de aceitar. Depois da entrega, atribua uma nota de 1 a 5 para confirmar o resultado.

##### Manual da Startup

Entre com o papel Startup. Verifique nome, descrição, site e setor, porque essas informações ajudam o cliente a entender sua atuação. Explore a vitrine e as recomendações, abra uma demanda e avalie se consegue atender. Envie uma proposta clara com resultado pretendido e limites do trabalho fictício ou real, conforme o caso.

Depois do aceite, inicie a execução e registre a entrega pela ação correspondente. Uma entrega registrada aguarda avaliação; ela ainda não é COMPLETED. Não tente reenviar proposta para o mesmo par startup/demanda após retirada, pois a baseline mantém a regra de unicidade.

##### Manual do Investidor

Use a vitrine, os perfis públicos e os resultados para conhecer as startups. A identidade do investidor não aparece em um diretório público no MVP. Isso não significa que o cadastro deixe de ser dado pessoal para a plataforma. O investidor não publica demanda, proposta ou avaliação.

A pontuação ajuda a ordenar conteúdo, mas não certifica uma startup nem garante retorno financeiro. A decisão e a realização de investimento não são processadas pelo fluxo financeiro desta versão.

##### Guia de desenvolvimento

Começar pelo índice e pelos módulos de requisitos, arquitetura e instalação. Conferir os dois commits e manter frontend/backend compatíveis. Executar testes em banco separado. Antes de gravar regras de negócio, localizar o serviço correspondente; evitar alterações diretas de banco que ultrapassem as validações da aplicação.

Para contribuir, descrever problema e critério de conclusão, produzir alteração delimitada, executar verificações afetadas e atualizar documentação. O fluxo de branches e revisão deve ser acordado com a equipe; não foi presumido um processo formal já adotado.

##### Estrutura do relatório acadêmico

A introdução apresenta o problema e o contexto. A justificativa explica por que o projeto é relevante. Os objetivos indicam o que foi buscado. A fundamentação utiliza referências consultadas. A metodologia descreve o trabalho real. O desenvolvimento apresenta requisitos, decisões e implementação. Resultados incluem apenas medições e testes comprovados. Discussão e conclusão explicam limites e objetivos atendidos.

Não transformar um roteiro em histórico inventado de entrevistas, sprints ou pesquisas. Os professores Geraldo Gomes e Andre Silva estão cadastrados; faltam atribuições acadêmicas específicas, prazo e regras da atividade. As fontes devem ser conferidas e formatadas conforme a exigência institucional aplicável. Não há declaração de conformidade ABNT automática.

##### Transferência de conhecimento

Uma pessoa nova deve conseguir localizar código, configurar ambiente, entender dados, executar testes e identificar responsáveis. O teste de continuidade precisa ser realizado, não apenas listado. Anotar os pontos em que o participante precisou de ajuda mostra quais instruções devem ser melhoradas.

##### Referências e continuidade

Consultar o resumo do módulo (`README.md`), o glossário (`../00_Governanca_Documental/GLOSSARIO_SIMPLES.md`) e o índice geral (`../README.md`). As descrições técnicas consideram o backend no commit `e2093451db2893da1ceda861584b6fdc2cd0f3b3` e o frontend no commit `14855eb5719f78cb9c4e37f1fb28173b7f841e01`, conforme o catálogo de evidências. Contexto, propostas e procedimentos são diferenciados de execução comprovada.

#### Referências acadêmicas e protótipo

> Fonte interna: `documentacao/edicao_2.0/15_Manuais_Entrega_e_Documentacao_Academica/REFERENCIAS_ACADEMICAS.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


Equipe StarUP

##### Professores

- Geraldo Gomes.
- Andre Silva.

Atribuições específicas, prazo e critérios de avaliação ainda precisam de confirmação.

##### Figma

Protótipo StarUP (referência privada sob guarda da equipe).

Link registrado; conteúdo e correspondência com a implementação não foram analisados nesta atualização.

#### StarUP — Relatório técnico acadêmico

> Fonte interna: `documentacao/edicao_2.0/15_Manuais_Entrega_e_Documentacao_Academica/RELATORIO_TECNICO_ACADEMICO.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


Equipe StarUP

Faculdade Senac · Análise e Desenvolvimento de Sistemas · Projeto Integrador

Equipe: João Pedro; Victor Torres; Luis Augusto; Guilherme Ramos; Marlio Ramos; Giseli Felix.

Professores informados: Geraldo Gomes e Andre Silva.

Versão 2.0 — Segunda edição · 01/12/2026. Atribuições acadêmicas específicas, prazo, rubrica e formatação institucional ainda precisam ser confirmados.

##### Resumo

O StarUP conecta clientes com necessidades a startups que apresentam soluções e organiza demandas, propostas, aceite, execução, entrega e avaliação. Investidores consultam os resultados públicos. A edição 2.0 descreve a baseline em HTML/CSS/JavaScript e Django/PostgreSQL: 255 testes backend completos e 30 frontend com adaptação Windows passaram. Houve 94 verificações HTTP locais e restauração sintética de 27 tabelas e uma imagem. Não foram concluídas validação publicada, acessibilidade integral, carga ou envio real de push, e não há aceite formal.

Palavras-chave: validação de startups; demandas; desenvolvimento web; API; qualidade de software.

##### 1. Introdução

Startups em validação precisam demonstrar utilidade em situações concretas. Clientes precisam identificar soluções e acompanhar resultados. O projeto propõe um ambiente em que essa interação seja registrada, tornando mais compreensíveis as etapas entre uma necessidade e sua avaliação. A consulta de investidores utiliza o histórico público, sem prometer auditoria independente ou retorno financeiro.

##### 2. Problema e justificativa

O desafio tratado é organizar a descoberta e o acompanhamento de conexões entre clientes e startups. Uma lista de perfis, isoladamente, não registra se houve proposta, aceite ou entrega. Ao ligar esses registros, o StarUP permite observar o progresso e relacionar uma avaliação a uma execução. A relevância comercial ou os efeitos sobre tempo e custo ainda precisam de medição com usuários; não são apresentados como resultados já obtidos.

##### 3. Objetivos

Objetivo geral: estruturar uma plataforma que organize demandas, propostas e entregas avaliadas e permita consultar histórico público de startups.

Objetivos específicos: distinguir os três perfis; organizar estados e permissões; manter integridade dos vínculos; disponibilizar descoberta por regras; preparar documentação de uso e continuidade; verificar comportamentos com testes e registrar limitações.

##### 4. Conceitos técnicos aplicados

Requisitos descrevem o comportamento esperado; regras de negócio limitam ações; critérios de aceitação permitem verificar o resultado. A separação entre interface e servidor evita depender apenas da validação visual. O banco relaciona demandas, soluções e avaliações e impõe restrições para evitar duplicidade.

Uma API organiza a comunicação por métodos e rotas. Sessão mantém a identificação da conta e CSRF protege escritas do navegador. Transações agrupam operações que precisam ocorrer juntas, como avaliar e concluir registros. Esses conceitos foram usados para descrever a arquitetura real; não representam uma revisão bibliográfica completa de normas.

##### 5. Metodologia desta análise

Foram clonados os três repositórios da organização e fixados os commits de frontend/backend já citados na edição 1.0. As dependências foram instaladas em ambiente Python isolado, e PostgreSQL portátil foi iniciado somente em localhost. Executaram-se a suíte completa, checks e um roteiro HTTP com cinco contas fictícias. Foi realizado backup/restauração sintético e comparação de contagens/hashes. A rodada foi repetida por roteiro em novo banco.

A execução original frontend no Windows encontrou dependência de LF no marcador do teste; um adaptador de leitura em memória permitiu executar os 30 casos, sem alteração da lógica do produto. Não foram aplicados os patches históricos do ZIP. Não foram presumidas entrevistas, sprints, pesquisa de mercado ou aprovação da equipe.

##### 6. Desenvolvimento e arquitetura

O frontend usa arquivos sem etapa de build obrigatória. O backend Django divide responsabilidades em contas, perfis, demandas, soluções, avaliações, feed, privacidade e notificações. Serializers validam entradas, services aplicam regras, selectors limitam consultas e models representam dados. PostgreSQL mantém persistência; Redis é configurado para cache; mídia é servida por rota autorizada.

O fluxo Cliente começa na publicação e termina na avaliação. A Startup propõe, inicia e entrega. O Investidor consulta perfis e resultados públicos. Editar demanda, controlar visibilidade e retirar proposta têm condições de estado próprias. A documentação separa essas ações para evitar tratar os três papéis como uma jornada única.

##### 7. Matching

A pontuação é heurística, calculada por compatibilidade setorial, média de avaliações e entregas concluídas. Não foi identificado modelo de aprendizado de máquina. Na vitrine geral, o setor é fixado por não existir demanda alvo. Em uma demanda específica, a compatibilidade de setor afeta a pontuação. A estimativa de impacto não corresponde a economia financeira medida.

##### 8. Resultados comprovados

255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Os checks de configuração, migrações, geração/validação OpenAPI, consistência das dependências e estilo passaram. O contrato gerado manteve igualdade semântica com o original, inclusive a divergência de autenticação de leitura já conhecida.

O fluxo de demanda até avaliação passou por HTTP local com sessão/CSRF, incluindo recusas e visibilidade de imagem. Os registros de navegador de outubro permanecem históricos; o roteiro de novembro não usou navegador real. As contagens pertencem a conjuntos diferentes e não devem ser somadas.

##### 9. Discussão

A aprovação da suíte PostgreSQL amplia as evidências sobre integridade, migrações, concorrência e regras de acesso. O roteiro HTTP comprova o fluxo local nos cenários exercitados. Isso não demonstra configuração do ambiente publicado nem ausência de todos os defeitos. A falha de portabilidade dos testes, a divergência do schema e o lock incompleto continuam registrados como correções não aplicadas.

A restauração compara dados sintéticos, sem demonstrar recuperação operacional. Decisões de privacidade, retenção, suporte e aceite exigem definições reais. As hipóteses H1–H5 e a métrica de conversão foram unificadas documentalmente; não houve pesquisa de validação comercial.

##### 10. Limitações

Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Também não houve pesquisa com usuários representativos, inspeção completa do Figma, aplicação dos patches de dependências/contrato ou avaliação contra rubrica institucional não fornecida.

##### 11. Considerações finais

A baseline foi verificada localmente com suíte PostgreSQL completa, testes frontend, fluxo HTTP e restauração sintética. A documentação da edição 2.0 consolida resultados, erros conhecidos, histórico e pendências por natureza. A próxima validação deve tratar a versão publicada e a interface em navegador real, além das decisões operacionais e acadêmicas. Não há declaração de liberação, homologação integral ou conformidade institucional.

##### Referências primárias

- StarUP frontend, commit 14855eb5719f78cb9c4e37f1fb28173b7f841e01: https://github.com/starup-pi/starup-frontend/tree/14855eb5719f78cb9c4e37f1fb28173b7f841e01
- StarUP backend, commit e2093451db2893da1ceda861584b6fdc2cd0f3b3: https://github.com/starup-pi/starup-backend/tree/e2093451db2893da1ceda861584b6fdc2cd0f3b3
- Contrato OpenAPI da baseline e catálogo de evidências do módulo 00.
- Relatórios públicos, autenticados e de revisão técnica do módulo 11, com seus limites.
- Protótipo Figma registrado em REFERENCIAS_ACADEMICAS.md; conteúdo não analisado nesta revisão.

##### Apêndices

Os modelos editáveis estão no módulo 06; o dicionário no módulo 08; API no 09; testes e parecer no 11; manuais neste módulo. A normalização acadêmica final depende das instruções institucionais reais.

## Rastreabilidade e metadados

- [Catálogo de entregáveis do módulo](../../rastreabilidade/README.md#modulo-15)
- [Metadados históricos do módulo](../../metadados/README.md#modulo-15)

## Manual de utilização

[Manual do usuário por perfil](manual-usuario.md) · [Termo de homologação (não assinado)](../../entrega-parte-2/qualidade/termo-de-homologacao.md).
