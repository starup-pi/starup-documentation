---
document_id: "DOC-PI-05-STARUP-E90796436660"
title: "Módulo 12 — DevOps, infraestrutura e configurações"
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

# Módulo 12 — DevOps, infraestrutura e configurações

> **Leitura vigente (02/12/2026):** [Atualização consolidada](../../entrega-parte-2/atualizacao-vigente.md) · [Inspeção da main](../../entrega-parte-2/tecnica/inspecao-github.md). As informações históricas abaixo são preservadas; o ranking por regras e a simulação de contratação são os recursos verificados na main.

<!-- STARUP-PARTE-2-2026-12-02 -->
> **Atualização de 02/12/2026 — versão 2.0.** Consulte a [entrega consolidada](../../entrega-parte-2/README.md) e o [registro vigente](../../entrega-parte-2/atualizacao-vigente.md). Preservamos a análise histórica abaixo. Machine Learning e pagamentos são informados como implementados pela equipe; homologação específica não comprovada. Os valores de mercado vigentes constam em [TAM/SAM/SOM](../../entrega-parte-2/negocio/tam-sam-som.md).
<!-- /STARUP-PARTE-2-2026-12-02 -->

[← Índice mestre](../../README.md) · [Resultados vigentes](../../evidencias-publicas/README.md) · [Matriz acadêmica](../../academico/avaliacao.md)

> **Versão 2.0 — 01/12/2026.** Os estados históricos são preservados como procedência. O relatório de resultados vigentes prevalece para a rodada local atual. Os caminhos históricos entre crases identificam fontes sob guarda da equipe, não arquivos necessariamente publicados.

#### 12 — DevOps, infraestrutura e configurações

> Fonte interna: `documentacao/edicao_2.0/12_DevOps_Infraestrutura_e_Configuracoes/README.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

| Controle | Valor |
|---|---|
| Identificador | DOC-12-001 |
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
| repositório | Local onde o código e seu histórico são organizados. |
| release | Versão do sistema preparada para entrega. |
| rollback | Retorno controlado a uma versão anterior. |
| backup | Cópia de segurança dos dados. |
| restore | Restauração dos dados a partir de uma cópia de segurança. |
| build | Etapa que prepara os arquivos para execução ou publicação. |
| proxy | Intermediário que encaminha uma requisição para outro servidor. |
| mesma origem | Mesmo protocolo, domínio e porta usados pelo navegador. |
| schema | Estrutura dos dados ou descrição do contrato de uma API, conforme o contexto. |
| migração | Alteração controlada da estrutura do banco de dados. |
| storage | Local usado para guardar arquivos. |
| CI/CD | Automação da verificação e da preparação ou publicação de versões. |
| teste rápido das funções principais | Teste rápido das funções essenciais após instalar ou publicar o sistema. |
| HTTP | Protocolo de comunicação usado entre navegador e servidor. |
| lock | Arquivo que fixa versões de dependências para tornar a instalação mais previsível. |
| runtime | Ambiente ou momento em que o sistema é executado. |
| shell | Conjunto básico de arquivos da interface, no contexto da PWA. |

##### Leitura aprofundada

Explicação detalhada deste módulo (`DETALHAMENTO.md`): conceitos, funcionamento, exemplos, procedimentos e limites.

##### Objetivo e escopo

Descrevemos os passos de instalação, configuração e publicação, indicando os procedimentos que ainda precisam ser testados.

##### Guia de instalação derivado do repositório

Pré-requisitos: Git, Docker Compose ou Python >=3.12 com PostgreSQL e Redis. Manter `starup-frontend` e `starup-backend` em pastas irmãs. Entrar no backend, copiar `.env.example` para `.env`, gerar chaves/senhas independentes e preencher. Não compartilhar o arquivo.

```bash
docker compose up --build -d
docker compose exec web python manage.py migrate
docker compose exec web python manage.py createsuperuser
docker compose exec web pytest
```

Abrir http://localhost:8000/. O Compose é de desenvolvimento: usa runserver, PostgreSQL 17, Redis 7 e volumes para banco/mídia. Este procedimento foi extraído do código e não executado nesta versão da documentação.

##### Execução local alternativa

```bash
python -m venv .venv
.venv/bin/python -m pip install -c requirements.lock -e '.[dev]'
.venv/bin/python manage.py migrate
.venv/bin/python manage.py runserver
.venv/bin/python -m pytest
```

Exportar as variáveis antes: settings não carrega .env automaticamente. No Windows, usar os executáveis equivalentes de `.venv/Scripts/`.

##### Configuração

DJANGO_SECRET_KEY, DJANGO_DEBUG, DJANGO_ALLOWED_HOSTS; POSTGRES_DB/USER/PASSWORD/HOST/PORT; REDIS_URL; PRIVACY_POLICY_VERSION; VAPID_PUBLIC_KEY/PRIVATE_KEY/SUBJECT; PWA_ROOT; MEDIA_ROOT; CSRF_TRUSTED_ORIGINS e PUSH_ALLOWED_HOSTS quando necessário. Não documentar os valores reais.

##### Produção e releases

Dockerfile possui estágio runtime com Gunicorn. Configurar HTTPS/proxy confiável, DEBUG falso, hosts, cookies, storage persistente e Redis protegido. Validar mesma origem ou proxy da API antes de liberar. CI/CD, hospedagem efetiva, rollback, monitoramento e alertas não foram confirmados.

Release proposto: fixar commits → backup banco+mídia → instalar dependências → migrar → teste rápido das funções principais → ativar → observar. Reverter imagem/código só se compatível com schema; migração reversa exige plano de dados. Incrementar versão do worker quando alterar shell; usuário confirma atualização. Programar a execução de `manage.py send_pending_push` apenas com infraestrutura e consentimentos válidos.

##### Recuperação

A restauração sintética local foi executada: 27 tabelas e uma imagem permaneceram idênticas. RTO/RPO, política e teste de recuperação da operação real ainda estão pendentes. Consultar o módulo 08 e o relatório local do módulo 11.

##### Fontes, evidências e dependências

Backend: `docs/development.md`, `.env.example`, `Dockerfile`, `compose.yaml`, `config/settings.py`; frontend `service-worker.js`.

##### Riscos e pendências

Mantemos os pontos de validação deste módulo no controle de pendências. A revisão do código identifica as regras implementadas; a confirmação do funcionamento depende dos testes e das evidências do ambiente de entrega.

##### Histórico documental

| Versão | Data | Descrição |
|---|---|---|
| 1.0 | 29/10/2026 | Primeira edição da documentação do StarUP. |
| 2.0 | 17/11/2026 | Revisão de consistência e incorporação dos testes locais completos. |

Voltar ao índice mestre (`../README.md`)

##### Atualização de testes — 17/11/2026

255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Os resultados de outubro permanecem nos relatórios históricos do módulo 11.

#### 12 — DevOps Infraestrutura e Configuracoes: explicação detalhada

> Fonte interna: `documentacao/edicao_2.0/12_DevOps_Infraestrutura_e_Configuracoes/DETALHAMENTO.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

Equipe StarUP · Versão 2.0 · 17/11/2026 · Em revisão

Neste módulo, apresentamos os conceitos, as regras e os procedimentos que utilizamos no StarUP. Registramos os resultados disponíveis e as verificações necessárias para concluir a entrega.

##### Ambientes e finalidade

Desenvolvimento é usado para construir e depurar. Testes e homologação usam dados fictícios e verificam mudanças antes da liberação. Produção é o ambiente usado pelos participantes reais. Separar esses ambientes evita que testes apaguem ou alterem dados de uso.

O Compose do repositório é de desenvolvimento e usa runserver. O Dockerfile também possui estágio runtime com Gunicorn para publicação. Não devemos tratar um ambiente local funcionando como prova de configuração adequada de produção.

##### Instalação orientada

1. Obter frontend e backend em pastas irmãs.
2. Conferir versão do Python e dependências do projeto.
3. Preparar PostgreSQL e Redis, ou seguir o Compose descrito no README.
4. Configurar variáveis com valores próprios do ambiente.
5. Aplicar migrações em banco autorizado.
6. Disponibilizar o caminho do frontend em PWA_ROOT.
7. Iniciar o serviço e testar uma consulta pública.
8. Executar testes antes de usar a instalação como referência.

O settings não carrega automaticamente um arquivo .env em execução Python local. É preciso disponibilizar as variáveis ao processo. No Compose, env_file cumpre esse papel. Uma variável escrita em arquivo mas não carregada pelo processo não muda o comportamento do Django.

##### Variáveis que exigem atenção

DJANGO_SECRET_KEY deve ser secreta e específica do ambiente. DJANGO_DEBUG deve estar desativado na publicação real. DJANGO_ALLOWED_HOSTS define os hosts aceitos. POSTGRES_* define conexão com banco. REDIS_URL indica cache. MEDIA_ROOT guarda imagens. PWA_ROOT indica os arquivos da interface. CSRF_TRUSTED_ORIGINS deve corresponder às origens necessárias. Chaves VAPID servem ao push e não devem entrar no Git.

##### Publicação controlada

Registrar commits de frontend/backend, salvar banco e mídia, instalar dependências compatíveis e aplicar migrações. Depois executar um teste rápido: página inicial, login, consulta da conta e uma gravação de teste autorizada. Conferir logs sem dados pessoais. A liberação deve ter responsável e possibilidade de retorno.

##### Retorno de versão

Voltar somente o código pode ser insuficiente se o banco já mudou. Antes de reverter, conferir compatibilidade da versão anterior com o schema atual. Restaurar backup pode perder dados gravados depois dele; isso deve ser avaliado. O procedimento deve indicar a decisão, o ponto de retorno e as verificações após restaurar.

##### Observabilidade

Logs registram eventos, métricas mostram comportamento ao longo do tempo e alertas avisam situações que exigem ação. Definir o que observar: disponibilidade, erros de login, falhas de gravação, tempo de resposta, uso de banco/storage e fila de notificações. Não registrar corpos completos de requisições que contenham informações privadas.

##### Atualização da PWA

Alterar o shell exige controlar a versão do service worker. A interface pede confirmação antes de ativar a atualização, para preservar formulários em andamento. Testar cache antigo, atualização e retorno da conexão; não prometer que todo conteúdo privado funciona offline.

##### Referências e continuidade

Consultar o resumo do módulo (`README.md`), o glossário (`../00_Governanca_Documental/GLOSSARIO_SIMPLES.md`) e o índice geral (`../README.md`). As descrições técnicas consideram o backend no commit `e2093451db2893da1ceda861584b6fdc2cd0f3b3` e o frontend no commit `14855eb5719f78cb9c4e37f1fb28173b7f841e01`, conforme o catálogo de evidências. Contexto, propostas e procedimentos são diferenciados de execução comprovada.

Material operacional adicional: PROCEDIMENTO BACKUP E RESTAURACAO (`PROCEDIMENTO_BACKUP_E_RESTAURACAO.md`).

#### Procedimento de backup e restauração — pronto para execução autorizada

> Fonte interna: `documentacao/edicao_2.0/12_DevOps_Infraestrutura_e_Configuracoes/PROCEDIMENTO_BACKUP_E_RESTAURACAO.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


Equipe StarUP · 2.0 · 17/11/2026

##### Objetivo

Confirmar recuperação de dados e imagens em destino separado. Em 17/11/2026, o procedimento foi exercitado com dados sintéticos locais: 27 tabelas e uma imagem permaneceram idênticas após restauração. A cópia operacional, política, frequência, retenção e metas de recuperação continuam sem comprovação. Consultar o relatório local do módulo 11.

##### Pré-condições

Identificar o banco correto, o storage de mídia e a versão da aplicação. Definir destino protegido e espaço disponível. Ter acesso autorizado aos dados e um ambiente separado para restauração. Não usar o mesmo banco de produção como destino do teste. Não imprimir senhas em logs.

##### Execução

1. Registrar início, versão, banco e volume de mídia envolvidos.
2. Planejar consistência entre banco e arquivos; se necessário, usar janela controlada para evitar gravações incompatíveis durante a cópia.
3. Produzir backup pelo recurso adequado ao PostgreSQL/hospedagem, com a configuração real do ambiente.
4. Copiar a mídia correspondente e registrar identificação da cópia.
5. Conferir se arquivos existem, têm tamanho esperado e acesso restrito.
6. Restaurar banco e mídia em ambiente separado.
7. Disponibilizar a versão compatível do código nesse ambiente.
8. Reaplicar os tratamentos de exclusão necessários para evitar retorno indevido de dados removidos.
9. Conferir contagens, vínculos, demandas, propostas, notas e amostras de imagens autorizadas.
10. Testar autenticação e um fluxo fictício sem enviar notificações reais indevidas.
11. Registrar duração, falhas e resultado da conferência.
12. Encerrar o ambiente de teste conforme política aprovada, preservando somente evidências necessárias.

##### Resultado esperado

Ambiente restaurado consistente, com dados e imagens correspondentes e controles de acesso funcionando. Comparar o tempo real com o RTO definido e o ponto recuperado com o RPO. Esses objetivos ainda precisam de valor formal definido pela operação.

##### Registro de execução

| Campo | Informação a preencher na execução |
|---|---|
| Responsável e data | Quem executou e quando |
| Ambiente origem/destino | Identificadores sem credenciais |
| Versão do código | Commits de frontend e backend |
| Backup de banco e mídia | Identificação das cópias |
| Conferências | Contagens, vínculos e imagens verificadas |
| Tempo e ponto recuperado | Medidas observadas |
| Resultado e falhas | Conclusão e correções necessárias |

Não há comando único seguro para todas as hospedagens. O responsável pelo ambiente deve confirmar os parâmetros reais antes de executar uma operação de recuperação.

#### Como reproduzir os testes locais

> Fonte interna: `documentacao/edicao_2.0/12_DevOps_Infraestrutura_e_Configuracoes/REPRODUZIR_TESTES_LOCAIS.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


Equipe StarUP · Edição 2.0 · 17/11/2026

##### Preparação

Obter os repositórios frontend/backend nos commits da baseline, em pastas irmãs. Preparar Python 3.12, Node.js, PostgreSQL exclusivo com permissão de criar banco de testes e dependências do projeto. Configurar POSTGRES_HOST, POSTGRES_PORT, POSTGRES_DB, POSTGRES_USER e POSTGRES_PASSWORD com valores do ambiente isolado; nunca apontar para produção. PWA_ROOT deve apontar para o frontend. MEDIA_ROOT deve ser separado.

O ambiente original foi Windows com PostgreSQL portátil 17.12. O procedimento Docker do README é alternativa documentada, não execução comprovada desta rodada. As versões efetivamente instaladas estão no pip-freeze das evidências. O lock original não fixa django-cors-headers: alinhar os locks para reprodução exata.

##### Backend

Na pasta backend, após ativar o ambiente Python e instalar as dependências:

~~~powershell
New-Item -ItemType Directory -Force evidencias
python manage.py check --settings=config.test_settings
python manage.py makemigrations --check --dry-run --settings=config.test_settings
python -m pytest -ra --junitxml=evidencias/backend.xml
python manage.py spectacular --settings=config.test_settings --file evidencias/openapi.yaml --validate --fail-on-warn
python -m pip check
~~~

O pytest usa config.test_settings do projeto. A suíte usa PostgreSQL real e cria seu banco de testes; cache/e-mail/transporte push são substituídos conforme a configuração. Para a baseline original, foram coletados 255 casos. A cópia proposta com patch contém dois casos adicionais, não aplicados nesta rodada.

##### Frontend e compatibilidade Windows

Na pasta frontend:

~~~powershell
node --check app.js
node --check service-worker.js
node --test tests/app.test.cjs tests/service-worker.test.cjs
~~~

Se o clone estiver com CRLF, os 18 testes de app podem falhar na preparação do marcador de bootstrap. O problema e a solução definitiva estão em GAP-013. Para reproduzir a execução desta edição sem alterar o produto, use o preload suporte_testes/normalizar-crlf.cjs deste módulo, informando seu caminho absoluto:

~~~powershell
node --require 'C:/CAMINHO/StarUP_Documentacao/12_DevOps_Infraestrutura_e_Configuracoes/suporte_testes/normalizar-crlf.cjs' --test tests/app.test.cjs tests/service-worker.test.cjs
~~~

O adaptador altera somente a leitura de app.js em memória e pressupõe execução na pasta frontend. Não remove asserções.

##### Fluxo e recuperação

Seguir o roteiro integrado (`../11_Qualidade_Testes_Validacao_e_Homologacao/ROTEIRO_INTEGRADO_DE_TESTES.md`) com duas contas Cliente, duas Startup e um Investidor fictícios. Preparar registros independentes para cancelamento/retirada e para as exceções. Conferir estados, sessão, CSRF, permissões, upload e privacidade. Novembro comprovou esse fluxo por HTTP local, sem interação em navegador real.

Para backup, usar o procedimento (`PROCEDIMENTO_BACKUP_E_RESTAURACAO.md`), restaurando somente em destino separado. Comparar contagens, vínculos e hashes de banco/mídia. A evidência desta edição é sintética; não substitui recuperação da operação.

##### Registro

Guardar comando, código de saída, versões, dados fictícios, resultado observado e evidência. Separar APROVADO, REPROVADO, BLOQUEADO e NÃO EXECUTADO. Registrar aceite apenas após manifestação real do responsável. Não somar conjuntos sobrepostos.

## Rastreabilidade e metadados

- [Catálogo de entregáveis do módulo](../../rastreabilidade/README.md#modulo-12)
- [Metadados históricos do módulo](../../metadados/README.md#modulo-12)
