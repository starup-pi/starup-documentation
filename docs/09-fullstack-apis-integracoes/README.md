---
document_id: "DOC-PI-05-STARUP-ACA6FBDC94F3"
title: "Módulo 09 — Frontend, backend, APIs e integrações"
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

# Módulo 09 — Frontend, backend, APIs e integrações

> **Leitura vigente (02/12/2026):** [Atualização consolidada](../../entrega-parte-2/atualizacao-vigente.md) · [Inspeção da main](../../entrega-parte-2/tecnica/inspecao-github.md). As informações históricas abaixo são preservadas; o ranking por regras e a simulação de contratação são os recursos verificados na main.

**Relatório integrado de regras de negócios, tecnologias e High Tech:** [Markdown](../../entrega-parte-2/tecnica/regras-de-negocio-e-high-tech.md) · [PDF](../../entrega-parte-2/arquivos/StarUP_Relatorio_Regras_de_Negocio_e_High_Tech_2.0.pdf).

<!-- STARUP-PARTE-2-2026-12-02 -->
> **Atualização de 02/12/2026 — versão 2.0.** Consulte a [entrega consolidada](../../entrega-parte-2/README.md) e o [registro vigente](../../entrega-parte-2/atualizacao-vigente.md). Preservamos a análise histórica abaixo. Machine Learning e pagamentos são informados como implementados pela equipe; homologação específica não comprovada. Os valores de mercado vigentes constam em [TAM/SAM/SOM](../../entrega-parte-2/negocio/tam-sam-som.md).
<!-- /STARUP-PARTE-2-2026-12-02 -->

[← Índice mestre](../../README.md) · [Resultados vigentes](../../evidencias-publicas/README.md) · [Matriz acadêmica](../../academico/avaliacao.md)

> **Versão 2.0 — 01/12/2026.** Os estados históricos são preservados como procedência. O relatório de resultados vigentes prevalece para a rodada local atual. Os caminhos históricos entre crases identificam fontes sob guarda da equipe, não arquivos necessariamente publicados.

#### 09 — Frontend, backend, APIs e integrações

> Fonte interna: `documentacao/edicao_2.0/09_Frontend_Backend_APIs_e_Integracoes/README.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

| Controle | Valor |
|---|---|
| Identificador | DOC-09-001 |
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
| frontend | Parte do sistema que o usuário vê e utiliza. |
| backend | Parte que processa as ações e aplica as regras do sistema. |
| API | Conjunto de rotas e regras para a comunicação entre sistemas. |
| baseline | Versão de referência usada na análise. |
| MVP | Primeira versão com as funções essenciais para testar a proposta do produto. |
| PWA | Aplicação web que pode ser instalada e oferecer recursos limitados sem conexão. |
| cookie | Pequeno dado guardado pelo navegador e enviado ao servidor conforme suas regras. |
| CSRF | Proteção contra ações enviadas por outro site sem a intenção do usuário. |
| CORS | Regras que controlam quais sites podem ler respostas do servidor pelo navegador. |
| mesma origem | Mesmo protocolo, domínio e porta usados pelo navegador. |
| OpenAPI | Formato usado para descrever as rotas, os dados e as respostas de uma API. |
| SBOM | Lista dos componentes e bibliotecas usados pelo software. |
| push | Notificação enviada ao navegador com autorização do usuário. |
| VAPID | Chaves que identificam o servidor no envio de notificações web. |
| lock | Arquivo que fixa versões de dependências para tornar a instalação mais previsível. |
| selectors | Funções que organizam consultas e limitam quais dados podem ser lidos. |
| services | Funções que executam as regras de negócio. |
| runtime | Ambiente ou momento em que o sistema é executado. |
| paginação | Divisão dos resultados em partes menores. |
| papel | Tipo de usuário que determina as ações permitidas. |

##### Leitura aprofundada

Explicação detalhada deste módulo (`DETALHAMENTO.md`): conceitos, funcionamento, exemplos, procedimentos e limites.

##### Objetivo e escopo

Apresentamos a interface, o servidor e as rotas de comunicação usadas pelo StarUP.

Referência do código testado: catalogo_api.md e openapi_baseline.yaml. O contrato foi regenerado e validado em novembro e é semanticamente igual à baseline. A anotação de autenticação de leitura permanece divergente do comportamento público; openapi_corrigido_local.yaml e os patches são propostas históricas ainda não aplicadas ao código testado.

##### Cliente

Estado principal em memória, roteamento por hash, API relativa na mesma origem. `api()` centraliza fetch, JSON/FormData e tratamento de erros. `allPages()` apoia paginação. Login/cadastro e escritas usam CSRF. O identificador de inscrição push pode usar localStorage; isso não equivale a armazenar token de autenticação.

##### Servidor

Views/serializers validam contrato; services aplicam regras e transações; selectors delimitam consultas. `config/urls.py` expõe API v1, admin autenticado, schema/docs e lista explícita de assets da PWA. Rotas legadas não devem ser inferidas como públicas só porque o código existe.

##### Autenticação e consumo

Obter CSRF em GET `/api/v1/auth/csrf/`; enviar cookie e X-CSRFToken em escritas; após login, usar token rotacionado. Cadastro retorna 202 inclusive para identidade duplicada segundo documentação técnica. DELETE `/api/v1/me/` inicia exclusão/sanitização. Consultar contrato para campos de cada papel e códigos completos.

##### Integrações

PostgreSQL, Redis e Web Push. VAPID exige chaves externas e agendamento do comando de envio. Não há integração de pagamento nem transação de investimento demonstrada no MVP. Versionamento atual: prefixo v1; política de depreciação ainda proposta.

##### Fontes, evidências e dependências

Backend `config/urls.py`, `openapi.yaml`, apps; frontend `app.js`.

##### Riscos e pendências

Mantemos os pontos de validação deste módulo no controle de pendências. A revisão do código identifica as regras implementadas; a confirmação do funcionamento depende dos testes e das evidências do ambiente de entrega.

##### Histórico documental

| Versão | Data | Descrição |
|---|---|---|
| 1.0 | 29/10/2026 | Primeira edição da documentação do StarUP. |
| 2.0 | 17/11/2026 | Revisão de consistência e incorporação dos testes locais completos. |

Voltar ao índice mestre (`../README.md`)

##### Dependências e licenças

Os repositórios preservam LICENSE MIT e os créditos originais. As licenças das dependências não decorrem automaticamente dessa licença. Dependências e constraints da baseline foram instaladas e pip check passou; o freeze real integra as evidências de novembro. A auditoria e atualização propostas em outubro permanecem históricas e não foram aplicadas nesta baseline. Licenças indiretas/SBOM e auditoria atual de vulnerabilidades continuam pendentes. django-cors-headers 4.9.0 foi instalado, mas não está fixado no requirements.lock original.

##### Atualização de testes — 17/11/2026

255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Os resultados de outubro permanecem nos relatórios históricos do módulo 11.

##### Correção do contrato

Correção local pronta para revisão (`CORRECAO_CONTRATO_LOCAL.md`).

#### 09 — Frontend Backend APIs e Integracoes: explicação detalhada

> Fonte interna: `documentacao/edicao_2.0/09_Frontend_Backend_APIs_e_Integracoes/DETALHAMENTO.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

Equipe StarUP · Versão 2.0 · 17/11/2026 · Em revisão

Neste módulo, apresentamos os conceitos, as regras e os procedimentos que utilizamos no StarUP. Registramos os resultados disponíveis e as verificações necessárias para concluir a entrega.

##### Como uma ação percorre o sistema

Ao publicar demanda, o navegador coleta campos e envia a chamada para a API. O backend identifica a conta pela sessão, confere CSRF e valida os campos. O serviço verifica se a conta é Cliente, cria os registros e responde. A interface só deve confirmar sucesso após a resposta adequada do servidor.

##### Como usar o catálogo detalhado

O arquivo `API_DETALHADA.md` descreve as 32 operações do contrato versionado: método, rota, parâmetros, corpo de entrada e respostas documentadas. O contrato é uma referência técnica. Ele não comprova que cada resposta possível foi observada em produção. Quando houver divergência entre contrato e código, registrar e investigar.

Método GET consulta. POST normalmente cria ou executa uma ação. PATCH altera parte de um registro. DELETE representa a operação de exclusão definida naquela rota; o nome não garante eliminação física de todo o histórico. No StarUP, a exclusão de conta sanitiza identificadores e preserva determinados vínculos mínimos.

##### Autenticação passo a passo

1. Consultar o endpoint de CSRF.
2. Manter o cookie recebido no navegador.
3. Enviar credenciais de login pelo formulário seguro.
4. Usar o token CSRF rotacionado depois do login.
5. Enviar sessão e CSRF nas escritas subsequentes.
6. Ao sair, limpar o estado privado da interface.

Nunca colocar senha ou cookie em exemplo publicado. Para exemplos, usar marcadores e dados fictícios. Um token de CSRF não é a senha da conta, mas também não deve ser espalhado em relatórios desnecessariamente.

##### Dados JSON e envio de imagens

JSON organiza dados textuais em campos. Quando há arquivos, o formulário usa multipart, formato que permite enviar texto e arquivos na mesma requisição. O frontend não deve forçar Content-Type JSON ao enviar FormData, pois o navegador prepara a separação das partes.

Tags podem chegar como lista conforme o contrato. Na edição de imagens, keep_image_ids indica quais arquivos existentes devem permanecer. IDs de outra demanda não podem ser usados para manter ou transferir imagem. A lista vazia e a ausência do campo podem ter efeitos diferentes; conferir o contrato antes de montar uma integração.

##### Respostas e diagnóstico

HTTP 200 indica sucesso em consultas ou ações conforme a rota. HTTP 201 normalmente confirma criação; 202 indica recebimento; 204 indica sucesso sem corpo. HTTP 400 indica entrada inválida; 403 indica recusa de permissão; 404 indica recurso não encontrado no escopo; 409 indica conflito com a situação atual. A rota e o código determinam o significado exato.

Uma resposta 403 não prova que a senha esteja errada. Pode envolver CSRF ou permissão. Uma resposta 404 pode preservar privacidade ao não revelar um recurso de outro usuário. Diagnosticar exige método, rota, resposta e contexto, sem incluir dados secretos.

##### Referências e continuidade

Consultar o resumo do módulo (`README.md`), o glossário (`../00_Governanca_Documental/GLOSSARIO_SIMPLES.md`) e o índice geral (`../README.md`). As descrições técnicas consideram o backend no commit `e2093451db2893da1ceda861584b6fdc2cd0f3b3` e o frontend no commit `14855eb5719f78cb9c4e37f1fb28173b7f841e01`, conforme o catálogo de evidências. Contexto, propostas e procedimentos são diferenciados de execução comprovada.

##### Consulta técnica completa

Manual das 32 operações da API (`API_DETALHADA.md`).

##### Campos condicionais de cadastro — complemento da validação

O campo pode aparecer como opcional no esquema genérico e ser obrigatório para um papel específico. A tabela abaixo corresponde ao validate() de accounts/serializers.py, não apenas à lista required do OpenAPI.

| Papel | Campos comuns obrigatórios | Campos adicionais obrigatórios | Campos adicionais opcionais permitidos |
|---|---|---|---|
| CLIENT | email, password, role, policy_version | person_type, document, display_name | legal_name |
| STARTUP | email, password, role, policy_version | startup_name | description, website, category, legal_name |
| INVESTOR | email, password, role, policy_version | Nenhum | Nenhum campo de perfil adicional |

A senha ainda passa pelos validadores configurados e policy_version precisa corresponder à política vigente. Campos de outro papel são recusados. O presente complemento não altera o contrato da baseline.

#### StarUP — API detalhada em linguagem simples

> Fonte interna: `documentacao/edicao_2.0/09_Frontend_Backend_APIs_e_Integracoes/API_DETALHADA.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


**Contrato da API:** este manual descreve o contrato original da baseline. Os patches de outubro propõem corrigir as divergências de autenticação; a baseline original executada em novembro ainda não recebeu esses patches. O contrato proposto está em `openapi_corrigido_local.yaml` e a alteração em `correcao_contrato_api.patch`. O envio/publicação ainda não ocorreu.

Equipe StarUP · 2.0 · 17/11/2026

Descrição extraída do OpenAPI da baseline, sem execução nova de rotas. Campo obrigatório no esquema não substitui regras adicionais do servidor. PATCH pode aceitar envio parcial conforme a implementação. Ausência de um erro no contrato não significa que ele nunca possa ocorrer.

##### API-001 — GET `/api/v1/auth/csrf/`

Consulta informações; não deve alterar registros.

**Segurança declarada:** sem sessão obrigatória declarada nesta operação. Conferir também papel, propriedade e estado nos serviços.


**Corpo de entrada:** não descrito para esta operação no contrato.


###### Respostas documentadas

**HTTP 200** — Resposta descrita pelo esquema abaixo.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `csrf_token` | string | Sim | Conferir validação da operação |
| `policy_version` | string | Não | Conferir validação da operação |


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

##### API-002 — POST `/api/v1/auth/login/`

Envia dados para criação ou execução da ação indicada pela rota.

**Segurança declarada:** sem sessão obrigatória declarada nesta operação. Conferir também papel, propriedade e estado nos serviços.


###### Dados enviados

Formatos: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `email` | email | Sim | mínimo de caracteres: 1 |
| `password` | string | Sim | máximo de caracteres: 128; mínimo de caracteres: 1; somente envio |


###### Respostas documentadas

**HTTP 200** — Resposta descrita pelo esquema abaixo.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `csrf_token` | string | Sim | Conferir validação da operação |
| `policy_version` | string | Não | Conferir validação da operação |


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

##### API-003 — POST `/api/v1/auth/logout/`

Envia dados para criação ou execução da ação indicada pela rota.

**Segurança declarada:** sessão cookieAuth. Conferir também papel, propriedade e estado nos serviços.


**Corpo de entrada:** não descrito para esta operação no contrato.


###### Respostas documentadas

**HTTP 204** — No response body

Sem corpo de resposta documentado.


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

##### API-004 — POST `/api/v1/auth/register/`

Envia dados para criação ou execução da ação indicada pela rota.

**Segurança declarada:** sem sessão obrigatória declarada nesta operação. Conferir também papel, propriedade e estado nos serviços.


###### Dados enviados

Formatos: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `email` | email | Sim | máximo de caracteres: 255; mínimo de caracteres: 1 |
| `password` | string | Sim | máximo de caracteres: 128; mínimo de caracteres: 1; somente envio |
| `role` | RoleEnum | Sim | valores: CLIENT, STARTUP, INVESTOR |
| `policy_version` | string | Sim | máximo de caracteres: 32; mínimo de caracteres: 1 |
| `legal_name` | string | Não | máximo de caracteres: 150 |
| `person_type` | PersonTypeEnum | Não | valores: PF, PJ |
| `document` | string | Não | máximo de caracteres: 32; mínimo de caracteres: 1 |
| `display_name` | string | Não | máximo de caracteres: 120; mínimo de caracteres: 1 |
| `startup_name` | string | Não | máximo de caracteres: 100; mínimo de caracteres: 1 |
| `description` | string | Não | máximo de caracteres: 300 |
| `website` | uri | Não | Conferir validação da operação |
| `category` | string | Não | máximo de caracteres: 40 |


###### Respostas documentadas

**HTTP 202** — Resposta descrita pelo esquema abaixo.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `message` | string | Sim | Conferir validação da operação |


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

##### API-005 — GET `/api/v1/categories/`

Consulta informações; não deve alterar registros.

**Segurança declarada:** sem sessão obrigatória declarada nesta operação. Conferir também papel, propriedade e estado nos serviços.

###### Parâmetros

| Nome | Local | Obrigatório | Tipo |
|---|---|---|---|
| `page` | query | Não | integer |

**Corpo de entrada:** não descrito para esta operação no contrato.


###### Respostas documentadas

**HTTP 200** — Resposta descrita pelo esquema abaixo.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `count` | integer | Sim | Conferir validação da operação |
| `next` | uri | Não | aceita nulo |
| `previous` | uri | Não | aceita nulo |
| `results` | lista de Category | Sim | Conferir validação da operação |


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

##### API-006 — GET `/api/v1/clients/{id}/`

Consulta informações; não deve alterar registros.

**Segurança declarada:** sem sessão obrigatória declarada nesta operação. Conferir também papel, propriedade e estado nos serviços.

###### Parâmetros

| Nome | Local | Obrigatório | Tipo |
|---|---|---|---|
| `id` | path | Sim | uuid |

**Corpo de entrada:** não descrito para esta operação no contrato.


###### Respostas documentadas

**HTTP 200** — Resposta descrita pelo esquema abaixo.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `id` | uuid | Sim | Conferir validação da operação |
| `display_name` | string | Sim | Conferir validação da operação |
| `open_count` | integer | Sim | Conferir validação da operação |
| `completed_count` | integer | Sim | Conferir validação da operação |
| `average_rating` | double | Sim | aceita nulo |
| `review_count` | integer | Sim | Conferir validação da operação |


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

##### API-007 — GET `/api/v1/clients/{id}/demands/`

Consulta informações; não deve alterar registros.

**Segurança declarada:** sem sessão obrigatória declarada nesta operação. Conferir também papel, propriedade e estado nos serviços.

###### Parâmetros

| Nome | Local | Obrigatório | Tipo |
|---|---|---|---|
| `id` | path | Sim | uuid |
| `page` | query | Não | integer |
| `status` | query | Não | string |

**Corpo de entrada:** não descrito para esta operação no contrato.


###### Respostas documentadas

**HTTP 200** — Resposta descrita pelo esquema abaixo.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `count` | integer | Sim | Conferir validação da operação |
| `next` | uri | Não | aceita nulo |
| `previous` | uri | Não | aceita nulo |
| `results` | lista de Demand | Sim | Conferir validação da operação |


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

##### API-008 — GET `/api/v1/demand-images/{image_id}/`

Consulta informações; não deve alterar registros.

**Segurança declarada:** autenticação opcional: o contrato aceita consulta sem sessão e também sessão cookieAuth. O escopo de dados continua sujeito às permissões. Conferir também papel, propriedade e estado nos serviços.

###### Parâmetros

| Nome | Local | Obrigatório | Tipo |
|---|---|---|---|
| `image_id` | path | Sim | uuid |

**Corpo de entrada:** não descrito para esta operação no contrato.


###### Respostas documentadas

**HTTP 200** — Resposta descrita pelo esquema abaixo.

Estrutura: `binary`. Consultar os esquemas do contrato para variantes e listas.


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

##### API-009 — GET `/api/v1/demands/`

Consulta informações; não deve alterar registros.

**Segurança declarada:** sessão cookieAuth. Conferir também papel, propriedade e estado nos serviços.

###### Parâmetros

| Nome | Local | Obrigatório | Tipo |
|---|---|---|---|
| `mine` | query | Não | boolean |
| `page` | query | Não | integer |
| `status` | query | Não | string |
| `visibility` | query | Não | string |

**Corpo de entrada:** não descrito para esta operação no contrato.


###### Respostas documentadas

**HTTP 200** — Resposta descrita pelo esquema abaixo.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `count` | integer | Sim | Conferir validação da operação |
| `next` | uri | Não | aceita nulo |
| `previous` | uri | Não | aceita nulo |
| `results` | lista de Demand | Sim | Conferir validação da operação |


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.


**Divergência de contrato identificada:** o OpenAPI declara cookieAuth, mas ClientWritePermission aceita métodos de leitura e demand_projection aplica o escopo público/participante. A leitura de demanda pública não depende obrigatoriamente de login no código. O roteiro HTTP de novembro confirmou leitura pública conforme escopo. O YAML original foi preservado e a correção histórica proposta ainda não foi aplicada à baseline testada.
##### API-010 — POST `/api/v1/demands/`

Envia dados para criação ou execução da ação indicada pela rota.

**Segurança declarada:** sessão cookieAuth. Conferir também papel, propriedade e estado nos serviços.


###### Dados enviados

Formatos: `application/json`, `multipart/form-data`, `application/x-www-form-urlencoded`.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `title` | string | Sim | máximo de caracteres: 160; mínimo de caracteres: 1 |
| `description` | string | Sim | máximo de caracteres: 10000; mínimo de caracteres: 1 |
| `category_id` | uuid | Sim | Conferir validação da operação |
| `visibility` | VisibilityEnum | Não | padrão: PUBLIC |
| `tags` | lista de string | Não | máximo de itens: 8 |
| `images` | lista de binary | Não | máximo de itens: 4; somente envio |
| `keep_image_ids` | lista de uuid | Não | máximo de itens: 4; somente envio |


###### Respostas documentadas

**HTTP 201** — Resposta descrita pelo esquema abaixo.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `id` | uuid | Sim | Conferir validação da operação |
| `title` | string | Sim | Conferir validação da operação |
| `description` | string | Sim | Conferir validação da operação |
| `tags` | lista de string | Sim | Conferir validação da operação |
| `images` | lista de DemandImage | Sim | Conferir validação da operação |
| `client_id` | uuid | Sim | Conferir validação da operação |
| `client_name` | string | Sim | Conferir validação da operação |
| `rating` | integer | Sim | aceita nulo |
| `selected_startup_id` | uuid | Sim | aceita nulo |
| `selected_startup_name` | string | Sim | aceita nulo |
| `category_id` | uuid | Sim | Conferir validação da operação |
| `category_name` | string | Sim | Conferir validação da operação |
| `status` | string | Sim | Conferir validação da operação |
| `visibility` | string | Sim | Conferir validação da operação |
| `created_at` | date-time | Sim | Conferir validação da operação |
| `updated_at` | date-time | Sim | Conferir validação da operação |
| `completed_at` | date-time | Sim | aceita nulo |


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

##### API-011 — GET `/api/v1/demands/{id}/`

Consulta informações; não deve alterar registros.

**Segurança declarada:** sessão cookieAuth. Conferir também papel, propriedade e estado nos serviços.

###### Parâmetros

| Nome | Local | Obrigatório | Tipo |
|---|---|---|---|
| `id` | path | Sim | uuid |

**Corpo de entrada:** não descrito para esta operação no contrato.


###### Respostas documentadas

**HTTP 200** — Resposta descrita pelo esquema abaixo.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `id` | uuid | Sim | Conferir validação da operação |
| `title` | string | Sim | Conferir validação da operação |
| `description` | string | Sim | Conferir validação da operação |
| `tags` | lista de string | Sim | Conferir validação da operação |
| `images` | lista de DemandImage | Sim | Conferir validação da operação |
| `client_id` | uuid | Sim | Conferir validação da operação |
| `client_name` | string | Sim | Conferir validação da operação |
| `rating` | integer | Sim | aceita nulo |
| `selected_startup_id` | uuid | Sim | aceita nulo |
| `selected_startup_name` | string | Sim | aceita nulo |
| `category_id` | uuid | Sim | Conferir validação da operação |
| `category_name` | string | Sim | Conferir validação da operação |
| `status` | string | Sim | Conferir validação da operação |
| `visibility` | string | Sim | Conferir validação da operação |
| `created_at` | date-time | Sim | Conferir validação da operação |
| `updated_at` | date-time | Sim | Conferir validação da operação |
| `completed_at` | date-time | Sim | aceita nulo |


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.


**Divergência de contrato identificada:** o OpenAPI declara cookieAuth, mas ClientWritePermission aceita métodos de leitura e demand_projection aplica o escopo público/participante. A leitura de demanda pública não depende obrigatoriamente de login no código. O roteiro HTTP de novembro confirmou leitura pública conforme escopo. O YAML original foi preservado e a correção histórica proposta ainda não foi aplicada à baseline testada.
##### API-012 — PATCH `/api/v1/demands/{id}/`

Atualiza os campos permitidos de um registro.

**Segurança declarada:** sessão cookieAuth. Conferir também papel, propriedade e estado nos serviços.

###### Parâmetros

| Nome | Local | Obrigatório | Tipo |
|---|---|---|---|
| `id` | path | Sim | uuid |

###### Dados enviados

Formatos: `application/json`, `multipart/form-data`, `application/x-www-form-urlencoded`.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `title` | string | Não | máximo de caracteres: 160; mínimo de caracteres: 1 |
| `description` | string | Não | máximo de caracteres: 10000; mínimo de caracteres: 1 |
| `category_id` | uuid | Não | Conferir validação da operação |
| `visibility` | VisibilityEnum | Não | padrão: PUBLIC |
| `tags` | lista de string | Não | máximo de itens: 8 |
| `images` | lista de binary | Não | máximo de itens: 4; somente envio |
| `keep_image_ids` | lista de uuid | Não | máximo de itens: 4; somente envio |


###### Respostas documentadas

**HTTP 200** — Resposta descrita pelo esquema abaixo.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `id` | uuid | Sim | Conferir validação da operação |
| `title` | string | Sim | Conferir validação da operação |
| `description` | string | Sim | Conferir validação da operação |
| `tags` | lista de string | Sim | Conferir validação da operação |
| `images` | lista de DemandImage | Sim | Conferir validação da operação |
| `client_id` | uuid | Sim | Conferir validação da operação |
| `client_name` | string | Sim | Conferir validação da operação |
| `rating` | integer | Sim | aceita nulo |
| `selected_startup_id` | uuid | Sim | aceita nulo |
| `selected_startup_name` | string | Sim | aceita nulo |
| `category_id` | uuid | Sim | Conferir validação da operação |
| `category_name` | string | Sim | Conferir validação da operação |
| `status` | string | Sim | Conferir validação da operação |
| `visibility` | string | Sim | Conferir validação da operação |
| `created_at` | date-time | Sim | Conferir validação da operação |
| `updated_at` | date-time | Sim | Conferir validação da operação |
| `completed_at` | date-time | Sim | aceita nulo |


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

##### API-013 — POST `/api/v1/demands/{id}/cancel/`

Envia dados para criação ou execução da ação indicada pela rota.

**Segurança declarada:** sessão cookieAuth. Conferir também papel, propriedade e estado nos serviços.

###### Parâmetros

| Nome | Local | Obrigatório | Tipo |
|---|---|---|---|
| `id` | path | Sim | uuid |

**Corpo de entrada:** não descrito para esta operação no contrato.


###### Respostas documentadas

**HTTP 200** — Resposta descrita pelo esquema abaixo.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `id` | uuid | Sim | Conferir validação da operação |
| `title` | string | Sim | Conferir validação da operação |
| `description` | string | Sim | Conferir validação da operação |
| `tags` | lista de string | Sim | Conferir validação da operação |
| `images` | lista de DemandImage | Sim | Conferir validação da operação |
| `client_id` | uuid | Sim | Conferir validação da operação |
| `client_name` | string | Sim | Conferir validação da operação |
| `rating` | integer | Sim | aceita nulo |
| `selected_startup_id` | uuid | Sim | aceita nulo |
| `selected_startup_name` | string | Sim | aceita nulo |
| `category_id` | uuid | Sim | Conferir validação da operação |
| `category_name` | string | Sim | Conferir validação da operação |
| `status` | string | Sim | Conferir validação da operação |
| `visibility` | string | Sim | Conferir validação da operação |
| `created_at` | date-time | Sim | Conferir validação da operação |
| `updated_at` | date-time | Sim | Conferir validação da operação |
| `completed_at` | date-time | Sim | aceita nulo |


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

##### API-014 — GET `/api/v1/feed/`

Consulta informações; não deve alterar registros.

**Segurança declarada:** sem sessão obrigatória declarada nesta operação. Conferir também papel, propriedade e estado nos serviços.

###### Parâmetros

| Nome | Local | Obrigatório | Tipo |
|---|---|---|---|
| `cursor` | query | Não | string |
| `kind` | query | Não | string |
| `tag` | query | Não | string |

**Corpo de entrada:** não descrito para esta operação no contrato.


###### Respostas documentadas

**HTTP 200** — Resposta descrita pelo esquema abaixo.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `next` | uri | Não | aceita nulo |
| `previous` | uri | Não | aceita nulo |
| `results` | lista de FeedPost | Sim | Conferir validação da operação |


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

##### API-015 — GET `/api/v1/matchmaking/demands/{demand_id}/`

Consulta informações; não deve alterar registros.

Returns ranked startup matches for a specific demand.

**Segurança declarada:** autenticação opcional: o contrato aceita consulta sem sessão e também sessão cookieAuth. O escopo de dados continua sujeito às permissões. Conferir também papel, propriedade e estado nos serviços.

###### Parâmetros

| Nome | Local | Obrigatório | Tipo |
|---|---|---|---|
| `demand_id` | path | Sim | uuid |

**Corpo de entrada:** não descrito para esta operação no contrato.


###### Respostas documentadas

**HTTP 200** — Resposta descrita pelo esquema abaixo.

Estrutura: `lista de DemandMatchResult`. Consultar os esquemas do contrato para variantes e listas.


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

##### API-016 — GET `/api/v1/matchmaking/recommended-demands/`

Consulta informações; não deve alterar registros.

Returns open demands ranked by sector match for the authenticated startup.

**Segurança declarada:** sessão cookieAuth. Conferir também papel, propriedade e estado nos serviços.


**Corpo de entrada:** não descrito para esta operação no contrato.


###### Respostas documentadas

**HTTP 200** — Resposta descrita pelo esquema abaixo.

Estrutura: `lista de RecommendedDemandResult`. Consultar os esquemas do contrato para variantes e listas.


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

##### API-017 — GET `/api/v1/matchmaking/traction-showcase/`

Consulta informações; não deve alterar registros.

Returns active startups ranked by client-reviewed delivery history.

**Segurança declarada:** autenticação opcional: o contrato aceita consulta sem sessão e também sessão cookieAuth. O escopo de dados continua sujeito às permissões. Conferir também papel, propriedade e estado nos serviços.

###### Parâmetros

| Nome | Local | Obrigatório | Tipo |
|---|---|---|---|
| `min_score` | query | Não | double |

**Corpo de entrada:** não descrito para esta operação no contrato.


###### Respostas documentadas

**HTTP 200** — Resposta descrita pelo esquema abaixo.

Estrutura: `lista de DemandMatchResult`. Consultar os esquemas do contrato para variantes e listas.


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

##### API-018 — GET `/api/v1/me/`

Consulta informações; não deve alterar registros.

**Segurança declarada:** sessão cookieAuth. Conferir também papel, propriedade e estado nos serviços.


**Corpo de entrada:** não descrito para esta operação no contrato.


###### Respostas documentadas

**HTTP 200** — Resposta descrita pelo esquema abaixo.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `id` | uuid | Sim | Conferir validação da operação |
| `email` | email | Sim | Conferir validação da operação |
| `role` | string | Sim | Conferir validação da operação |
| `legal_name` | string | Sim | Conferir validação da operação |
| `profile` | object | Sim | Conferir validação da operação |


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

##### API-019 — DELETE `/api/v1/me/`

Executa a exclusão definida para esta rota; conferir o alcance de remoção.

**Segurança declarada:** sessão cookieAuth. Conferir também papel, propriedade e estado nos serviços.


**Corpo de entrada:** não descrito para esta operação no contrato.


###### Respostas documentadas

**HTTP 204** — No response body

Sem corpo de resposta documentado.


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

##### API-020 — PATCH `/api/v1/my-startups/{id}/`

Atualiza os campos permitidos de um registro.

**Segurança declarada:** sessão cookieAuth. Conferir também papel, propriedade e estado nos serviços.

###### Parâmetros

| Nome | Local | Obrigatório | Tipo |
|---|---|---|---|
| `id` | path | Sim | uuid |

###### Dados enviados

Formatos: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `name` | string | Não | máximo de caracteres: 100; mínimo de caracteres: 1 |
| `description` | string | Não | máximo de caracteres: 300 |
| `website` | uri | Não | Conferir validação da operação |
| `category` | string | Não | máximo de caracteres: 40 |


###### Respostas documentadas

**HTTP 204** — No response body

Sem corpo de resposta documentado.


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

##### API-021 — GET `/api/v1/push/config/`

Consulta informações; não deve alterar registros.

**Segurança declarada:** sessão cookieAuth. Conferir também papel, propriedade e estado nos serviços.


**Corpo de entrada:** não descrito para esta operação no contrato.


###### Respostas documentadas

**HTTP 200** — Resposta descrita pelo esquema abaixo.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `public_key` | string | Sim | Conferir validação da operação |


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

##### API-022 — POST `/api/v1/push/subscriptions/`

Envia dados para criação ou execução da ação indicada pela rota.

**Segurança declarada:** sessão cookieAuth. Conferir também papel, propriedade e estado nos serviços.


###### Dados enviados

Formatos: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `endpoint` | uri | Sim | máximo de caracteres: 2048; mínimo de caracteres: 1 |
| `keys` | PushKeysRequest | Sim | Conferir validação da operação |
| `consent` | boolean | Sim | Conferir validação da operação |


###### Respostas documentadas

**HTTP 201** — Resposta descrita pelo esquema abaixo.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `id` | uuid | Sim | Conferir validação da operação |


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

##### API-023 — DELETE `/api/v1/push/subscriptions/{subscription_id}/`

Executa a exclusão definida para esta rota; conferir o alcance de remoção.

**Segurança declarada:** sessão cookieAuth. Conferir também papel, propriedade e estado nos serviços.

###### Parâmetros

| Nome | Local | Obrigatório | Tipo |
|---|---|---|---|
| `subscription_id` | path | Sim | uuid |

**Corpo de entrada:** não descrito para esta operação no contrato.


###### Respostas documentadas

**HTTP 204** — No response body

Sem corpo de resposta documentado.


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

##### API-024 — POST `/api/v1/reviews/`

Envia dados para criação ou execução da ação indicada pela rota.

**Segurança declarada:** sessão cookieAuth. Conferir também papel, propriedade e estado nos serviços.


###### Dados enviados

Formatos: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `solution_id` | uuid | Sim | Conferir validação da operação |
| `rating` | integer | Sim | máximo: 5; mínimo: 1 |


###### Respostas documentadas

**HTTP 201** — Resposta descrita pelo esquema abaixo.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `id` | uuid | Sim | Conferir validação da operação |
| `solution_id` | uuid | Sim | Conferir validação da operação |
| `rating` | integer | Sim | Conferir validação da operação |
| `created_at` | date-time | Sim | Conferir validação da operação |


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

##### API-025 — GET `/api/v1/solutions/`

Consulta informações; não deve alterar registros.

**Segurança declarada:** sessão cookieAuth. Conferir também papel, propriedade e estado nos serviços.

###### Parâmetros

| Nome | Local | Obrigatório | Tipo |
|---|---|---|---|
| `page` | query | Não | integer |

**Corpo de entrada:** não descrito para esta operação no contrato.


###### Respostas documentadas

**HTTP 200** — Resposta descrita pelo esquema abaixo.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `count` | integer | Sim | Conferir validação da operação |
| `next` | uri | Não | aceita nulo |
| `previous` | uri | Não | aceita nulo |
| `results` | lista de Solution | Sim | Conferir validação da operação |


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

##### API-026 — POST `/api/v1/solutions/`

Envia dados para criação ou execução da ação indicada pela rota.

**Segurança declarada:** sessão cookieAuth. Conferir também papel, propriedade e estado nos serviços.


###### Dados enviados

Formatos: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `demand_id` | uuid | Sim | Conferir validação da operação |
| `proposal` | string | Sim | máximo de caracteres: 10000; mínimo de caracteres: 1 |


###### Respostas documentadas

**HTTP 201** — Resposta descrita pelo esquema abaixo.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `id` | uuid | Sim | Conferir validação da operação |
| `demand_id` | uuid | Sim | Conferir validação da operação |
| `startup_id` | uuid | Sim | Conferir validação da operação |
| `startup_name` | string | Sim | Conferir validação da operação |
| `proposal` | string | Sim | Conferir validação da operação |
| `delivery` | string | Sim | Conferir validação da operação |
| `status` | string | Sim | Conferir validação da operação |
| `created_at` | date-time | Sim | Conferir validação da operação |
| `updated_at` | date-time | Sim | Conferir validação da operação |


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

##### API-027 — GET `/api/v1/solutions/{id}/`

Consulta informações; não deve alterar registros.

**Segurança declarada:** sessão cookieAuth. Conferir também papel, propriedade e estado nos serviços.

###### Parâmetros

| Nome | Local | Obrigatório | Tipo |
|---|---|---|---|
| `id` | path | Sim | uuid |

**Corpo de entrada:** não descrito para esta operação no contrato.


###### Respostas documentadas

**HTTP 200** — Resposta descrita pelo esquema abaixo.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `id` | uuid | Sim | Conferir validação da operação |
| `demand_id` | uuid | Sim | Conferir validação da operação |
| `startup_id` | uuid | Sim | Conferir validação da operação |
| `startup_name` | string | Sim | Conferir validação da operação |
| `proposal` | string | Sim | Conferir validação da operação |
| `delivery` | string | Sim | Conferir validação da operação |
| `status` | string | Sim | Conferir validação da operação |
| `created_at` | date-time | Sim | Conferir validação da operação |
| `updated_at` | date-time | Sim | Conferir validação da operação |


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

##### API-028 — GET `/api/v1/solutions/{id}/history/`

Consulta informações; não deve alterar registros.

**Segurança declarada:** sessão cookieAuth. Conferir também papel, propriedade e estado nos serviços.

###### Parâmetros

| Nome | Local | Obrigatório | Tipo |
|---|---|---|---|
| `id` | path | Sim | uuid |
| `page` | query | Não | integer |

**Corpo de entrada:** não descrito para esta operação no contrato.


###### Respostas documentadas

**HTTP 200** — Resposta descrita pelo esquema abaixo.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `count` | integer | Sim | Conferir validação da operação |
| `next` | uri | Não | aceita nulo |
| `previous` | uri | Não | aceita nulo |
| `results` | lista de StatusEvent | Sim | Conferir validação da operação |


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

##### API-029 — POST `/api/v1/solutions/{id}/transition/`

Envia dados para criação ou execução da ação indicada pela rota.

**Segurança declarada:** sessão cookieAuth. Conferir também papel, propriedade e estado nos serviços.

###### Parâmetros

| Nome | Local | Obrigatório | Tipo |
|---|---|---|---|
| `id` | path | Sim | uuid |

###### Dados enviados

Formatos: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `status` | StatusEnum | Sim | valores: ACCEPTED, REJECTED, WITHDRAWN, IN_PROGRESS, DELIVERED |
| `delivery` | string | Não | máximo de caracteres: 10000; mínimo de caracteres: 1 |


###### Respostas documentadas

**HTTP 200** — Resposta descrita pelo esquema abaixo.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `id` | uuid | Sim | Conferir validação da operação |
| `demand_id` | uuid | Sim | Conferir validação da operação |
| `startup_id` | uuid | Sim | Conferir validação da operação |
| `startup_name` | string | Sim | Conferir validação da operação |
| `proposal` | string | Sim | Conferir validação da operação |
| `delivery` | string | Sim | Conferir validação da operação |
| `status` | string | Sim | Conferir validação da operação |
| `created_at` | date-time | Sim | Conferir validação da operação |
| `updated_at` | date-time | Sim | Conferir validação da operação |


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

##### API-030 — GET `/api/v1/startups/`

Consulta informações; não deve alterar registros.

**Segurança declarada:** sem sessão obrigatória declarada nesta operação. Conferir também papel, propriedade e estado nos serviços.

###### Parâmetros

| Nome | Local | Obrigatório | Tipo |
|---|---|---|---|
| `page` | query | Não | integer |

**Corpo de entrada:** não descrito para esta operação no contrato.


###### Respostas documentadas

**HTTP 200** — Resposta descrita pelo esquema abaixo.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `count` | integer | Sim | Conferir validação da operação |
| `next` | uri | Não | aceita nulo |
| `previous` | uri | Não | aceita nulo |
| `results` | lista de PublicStartup | Sim | Conferir validação da operação |


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

##### API-031 — GET `/api/v1/startups/{id}/`

Consulta informações; não deve alterar registros.

**Segurança declarada:** sem sessão obrigatória declarada nesta operação. Conferir também papel, propriedade e estado nos serviços.

###### Parâmetros

| Nome | Local | Obrigatório | Tipo |
|---|---|---|---|
| `id` | path | Sim | uuid |

**Corpo de entrada:** não descrito para esta operação no contrato.


###### Respostas documentadas

**HTTP 200** — Resposta descrita pelo esquema abaixo.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `id` | uuid | Sim | Conferir validação da operação |
| `name` | string | Sim | Conferir validação da operação |
| `description` | string | Sim | Conferir validação da operação |
| `website` | string | Sim | Conferir validação da operação |
| `category` | string | Sim | Conferir validação da operação |
| `average_rating` | double | Sim | aceita nulo |
| `review_count` | integer | Sim | Conferir validação da operação |
| `completed_count` | integer | Sim | Conferir validação da operação |
| `in_progress_count` | integer | Sim | Conferir validação da operação |


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

##### API-032 — GET `/api/v1/startups/{id}/demands/`

Consulta informações; não deve alterar registros.

**Segurança declarada:** sem sessão obrigatória declarada nesta operação. Conferir também papel, propriedade e estado nos serviços.

###### Parâmetros

| Nome | Local | Obrigatório | Tipo |
|---|---|---|---|
| `id` | path | Sim | uuid |
| `page` | query | Não | integer |
| `status` | query | Não | string |

**Corpo de entrada:** não descrito para esta operação no contrato.


###### Respostas documentadas

**HTTP 200** — Resposta descrita pelo esquema abaixo.

| Campo | Tipo | Obrigatório no esquema | Regras descritas |
|---|---|---|---|
| `count` | integer | Sim | Conferir validação da operação |
| `next` | uri | Não | aceita nulo |
| `previous` | uri | Não | aceita nulo |
| `results` | lista de Demand | Sim | Conferir validação da operação |


**Verificação recomendada:** conferir resultado com dados válidos, campos inválidos, recurso inexistente e conta sem permissão quando aplicável. O relatório do módulo 11 informa o que já foi executado.

#### Correção local do contrato

> Fonte interna: `documentacao/edicao_2.0/09_Frontend_Backend_APIs_e_Integracoes/CORRECAO_CONTRATO_LOCAL.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Registro histórico da edição 1.0, de 29/10/2026. As contagens, bloqueios e decisões abaixo descrevem aquela rodada. Para a situação vigente, consultar a edição 2.0 (`../00_Governanca_Documental/SITUACAO_ATUAL_DA_ENTREGA.md`).

Equipe StarUP

A anotação OpenAPI dos GETs de demandas foi alinhada ao acesso público permitido pelo código. A geração não anuncia mais cookieAuth obrigatório para leitura. Criar, editar e cancelar continuam com cookieAuth no contrato. As permissões de execução não foram alteradas.

O guia descreve schema/docs como referências públicas, conforme configuração já existente. Dois testes foram adicionados para evitar retorno das inconsistências.

##### Arquivos e aplicação

- correcao_contrato_api.patch: alteração de views, testes, guia e YAML.
- openapi_corrigido_local.yaml: contrato regenerado após a alteração.
- openapi_baseline.yaml: contrato original preservado como referência histórica.

Revisar o patch contra o commit base e aplicar na branch adequada. Os resultados locais não significam que a alteração já foi enviada ou publicada. Não usar a cópia original como contrato corrigido por engano.

##### Verificações

23 testes sem banco aprovados, incluindo três testes de schema; geração/validação OpenAPI sem erro; Ruff/Black aprovados nos arquivos Python alterados. Consultar evidências do módulo 11. O funcionamento integrado das permissões com PostgreSQL ainda precisa de execução.

## Rastreabilidade e metadados

- [Catálogo de entregáveis do módulo](../../rastreabilidade/README.md#modulo-09)
- [Metadados históricos do módulo](../../metadados/README.md#modulo-09)

## Contrato consultado em 02/12

[OpenAPI exato da main](../../entrega-parte-2/tecnica/openapi-publicado.yaml) · [Diferenças e fontes](../../entrega-parte-2/tecnica/inspecao-github.md).
