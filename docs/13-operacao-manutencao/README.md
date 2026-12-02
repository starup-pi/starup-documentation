---
document_id: "DOC-PI-05-STARUP-F2BDBA776A04"
title: "Módulo 13 — Operação, suporte e manutenção"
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

# Módulo 13 — Operação, suporte e manutenção

> **Leitura vigente (02/12/2026):** [Atualização consolidada](../../entrega-parte-2/atualizacao-vigente.md) · [Inspeção da main](../../entrega-parte-2/tecnica/inspecao-github.md). As informações históricas abaixo são preservadas; o ranking por regras e a simulação de contratação são os recursos verificados na main.

<!-- STARUP-PARTE-2-2026-12-02 -->
> **Atualização de 02/12/2026 — versão 2.0.** Consulte a [entrega consolidada](../../entrega-parte-2/README.md) e o [registro vigente](../../entrega-parte-2/atualizacao-vigente.md). Preservamos a análise histórica abaixo. Machine Learning e pagamentos são informados como implementados pela equipe; homologação específica não comprovada. Os valores de mercado vigentes constam em [TAM/SAM/SOM](../../entrega-parte-2/negocio/tam-sam-som.md).
<!-- /STARUP-PARTE-2-2026-12-02 -->

[← Índice mestre](../../README.md) · [Resultados vigentes](../../evidencias-publicas/README.md) · [Matriz acadêmica](../../academico/avaliacao.md)

> **Versão 2.0 — 01/12/2026.** Os estados históricos são preservados como procedência. O relatório de resultados vigentes prevalece para a rodada local atual. Os caminhos históricos entre crases identificam fontes sob guarda da equipe, não arquivos necessariamente publicados.

#### 13 — Operação, suporte e manutenção

> Fonte interna: `documentacao/edicao_2.0/13_Operacao_Suporte_e_Manutencao/README.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

| Controle | Valor |
|---|---|
| Identificador | DOC-13-001 |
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
| commit | Registro de uma alteração no histórico do código. |
| cookie | Pequeno dado guardado pelo navegador e enviado ao servidor conforme suas regras. |
| CSRF | Proteção contra ações enviadas por outro site sem a intenção do usuário. |
| CORS | Regras que controlam quais sites podem ler respostas do servidor pelo navegador. |
| SLA | Compromisso de nível de serviço, como prazo de atendimento ou disponibilidade. |
| service worker | Arquivo JavaScript executado pelo navegador para tarefas como cache e notificações. |
| HTTP | Protocolo de comunicação usado entre navegador e servidor. |
| dependência | Biblioteca ou ferramenta da qual o sistema precisa para funcionar. |

##### Leitura aprofundada

Explicação detalhada deste módulo (`DETALHAMENTO.md`): conceitos, funcionamento, exemplos, procedimentos e limites.

##### Objetivo e escopo

Organizamos os procedimentos de suporte e manutenção para orientar o atendimento a falhas.

##### Procedimento de suporte — falha de login

Confirmar URL/origem e disponibilidade de API; conferir cookie e CSRF sem copiar valores para tickets; verificar configuração de host/HTTPS e Redis; revisar logs sem dados pessoais; repetir com conta sintética. Evitar ampliar CORS indiscriminadamente. Escalar para João Pedro, coordenador técnico da operação, com apoio de Luís Augusto no backend/banco e Victor Torres no frontend.

##### Procedimento de suporte — falha na publicação de imagens

Conferir limite de quatro arquivos e 5 MB por imagem; validar tipo permitido e persistência/permissões de MEDIA_ROOT; verificar migrações e dependência Pillow; confirmar que download ocorre pela rota autorizada, não por diretório público. Registrar status HTTP e identificador técnico sem conteúdo privado.

##### Procedimento de suporte — ranking inesperado

Conferir setor canônico, quantidade de entregas COMPLETED e notas; recalcular fórmula; lembrar que vitrine geral fixa setor em 1 e recomendações excluem qualquer demanda já proposta. Registrar exemplo sintético e commit.

##### Procedimento de suporte — interface desatualizada

Conferir versão do service worker, atualização aguardando confirmação e assets servidos. Preservar formulários antes de atualizar. Cópia offline do feed é limitada e não garante revogação retroativa de conteúdo público.

##### Manutenção e incidentes

Classificação proposta: crítico para vazamento/perda de dados ou indisponibilidade geral; alto para bloqueio do fluxo principal; médio para falha parcial; baixo para detalhe visual. Não há SLA aprovado. Registrar impacto, início, diagnóstico, mitigação, evidência e encerramento. Manter responsável e substituto por serviço. Histórico real de incidentes ainda não consolidado no acervo do projeto.

##### Fontes, evidências e dependências

Procedimentos propostos baseados em arquivos de configuração e arquitetura; não são incidentes já tratados.

##### Riscos e pendências

Mantemos os pontos de validação deste módulo no controle de pendências. A revisão do código identifica as regras implementadas; a confirmação do funcionamento depende dos testes e das evidências do ambiente de entrega.

##### Histórico documental

| Versão | Data | Descrição |
|---|---|---|
| 1.0 | 29/10/2026 | Primeira edição da documentação do StarUP. |
| 2.0 | 17/11/2026 | Revisão de consistência e incorporação dos testes locais completos. |

Voltar ao índice mestre (`../README.md`)

##### Canal de atendimento confirmado

Para suporte do StarUP e solicitações sobre dados pessoais, utilizar **[endereço de e-mail reservado]**, endereço da Secretaria da Faculdade Senac. Registramos esse canal para ambas as finalidades, conforme o cadastro do projeto.

A confirmação registra o canal indicado; não atribui automaticamente à Secretaria a condição de controladora dos dados. Não foram informados responsável nominal pelo acompanhamento da caixa, prazo de resposta ou retenção das mensagens. O funcionamento do atendimento não foi testado e o endereço ainda não foi incluído na política do site publicado por esta atualização. Não foram enviadas mensagens de teste.

#### 13 — Operacao Suporte e Manutencao: explicação detalhada

> Fonte interna: `documentacao/edicao_2.0/13_Operacao_Suporte_e_Manutencao/DETALHAMENTO.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

Equipe StarUP · Versão 2.0 · 17/11/2026 · Em revisão

Neste módulo, apresentamos os conceitos, as regras e os procedimentos que utilizamos no StarUP. Registramos os resultados disponíveis e as verificações necessárias para concluir a entrega.

##### Como usamos os procedimentos de suporte

Um procedimento de suporte organiza o diagnóstico para reduzir tentativas aleatórias. Ele deve informar sintoma, verificações, ação segura, momento de escalar e forma de confirmar recuperação. Não começar apagando dados, reiniciando tudo ou liberando permissões amplas sem conhecer a causa.

##### Falha ao entrar

Conferir se o endereço é o oficial, se a página responde e se o problema ocorre também com uma conta de teste. Observar a resposta do login e o retorno da sessão sem copiar cookie ou senha. Erro de CSRF, recusa de permissão e credencial inválida são situações diferentes. Verificar configuração antes de modificar a autenticação.

##### Demanda não aparece

Conferir o proprietário, a visibilidade, o filtro selecionado e o estado da demanda. Uma demanda privada não aparecer na vitrine pública é comportamento esperado. Uma busca textual pode considerar somente os conteúdos carregados. Recarregar ou limpar filtros pode ajudar a distinguir um filtro ativo de falha de consulta.

##### Imagem não carrega

Conferir se a demanda está no escopo permitido, se o arquivo foi aceito no envio e se o storage persiste entre publicações. A imagem deve ser servida pela rota autorizada. Um 404 pode representar arquivo inexistente ou recurso fora do escopo; não publicar todo o diretório de mídia como tentativa de correção.

##### Ranking inesperado

Verificar setor, notas e entregas COMPLETED. Recalcular a fórmula com os valores reais do cenário. Na vitrine geral, setor fica fixado em 1; no ranking de uma demanda, a compatibilidade pode mudar o resultado. Proposta pendente não é entrega concluída e não deve aumentar o histórico utilizado pela fórmula.

##### Falha de notificações

Conferir consentimento, permissão do navegador, inscrição e configuração VAPID. Verificar se o comando de envio está programado e se a mensagem continua pendente na outbox. Uma notificação simulada em teste não comprova entrega real por um provedor externo.

##### Registro e escalonamento

Anotar início, impacto, usuários afetados em quantidade quando possível, versão, ações executadas e resultado. Definir responsável e substituto. Escalar problemas de dados privados ou integridade com prioridade compatível com o impacto. Não há contatos ou prazos oficiais de suporte confirmados nesta documentação.

##### Manutenção programada

Revisar dependências, capacidade de storage, backup, restauração, permissões e documentação. Antes de alterar, analisar efeito e preparar retorno. Após mudança, repetir as verificações afetadas. Registrar problemas conhecidos permite que outra pessoa reconheça o sintoma sem repetir a investigação inteira.

##### Referências e continuidade

Consultar o resumo do módulo (`README.md`), o glossário (`../00_Governanca_Documental/GLOSSARIO_SIMPLES.md`) e o índice geral (`../README.md`). As descrições técnicas consideram o backend no commit `e2093451db2893da1ceda861584b6fdc2cd0f3b3` e o frontend no commit `14855eb5719f78cb9c4e37f1fb28173b7f841e01`, conforme o catálogo de evidências. Contexto, propostas e procedimentos são diferenciados de execução comprovada.

##### Atualização de responsabilidades

João Pedro coordena a operação; Luís Augusto cuida do backend e do banco; Victor Torres cuida do frontend. Divisão operacional registrada no projeto. Contatos, acessos, substitutos e prazos não foram fornecidos. Consulte o registro de responsabilidades (`../16_Equipe_de_Desenvolvimento_e_GitHub/CONFIRMACAO_DE_RESPONSABILIDADES.md`). Esta atribuição não comprova execução ou aprovação de testes.

##### Canal de atendimento confirmado

Para suporte do StarUP e solicitações sobre dados pessoais, utilizar **[endereço de e-mail reservado]**, endereço da Secretaria da Faculdade Senac. Registramos esse canal para ambas as finalidades, conforme o cadastro do projeto.

A confirmação registra o canal indicado; não atribui automaticamente à Secretaria a condição de controladora dos dados. Não foram informados responsável nominal pelo acompanhamento da caixa, prazo de resposta ou retenção das mensagens. O funcionamento do atendimento não foi testado e o endereço ainda não foi incluído na política do site publicado por esta atualização. Não foram enviadas mensagens de teste.

## Rastreabilidade e metadados

- [Catálogo de entregáveis do módulo](../../rastreabilidade/README.md#modulo-13)
- [Metadados históricos do módulo](../../metadados/README.md#modulo-13)
