---
document_id: "DOC-PI-05-STARUP-63CC3C4BC122"
title: "Módulo 10 — Segurança, privacidade e LGPD"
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

# Módulo 10 — Segurança, privacidade e LGPD

> **Leitura vigente (02/12/2026):** [Atualização consolidada](../../entrega-parte-2/atualizacao-vigente.md) · [Inspeção da main](../../entrega-parte-2/tecnica/inspecao-github.md). As informações históricas abaixo são preservadas; o ranking por regras e a simulação de contratação são os recursos verificados na main.

<!-- STARUP-PARTE-2-2026-12-02 -->
> **Atualização de 02/12/2026 — versão 2.0.** Consulte a [entrega consolidada](../../entrega-parte-2/README.md) e o [registro vigente](../../entrega-parte-2/atualizacao-vigente.md). Preservamos a análise histórica abaixo. Machine Learning e pagamentos são informados como implementados pela equipe; homologação específica não comprovada. Os valores de mercado vigentes constam em [TAM/SAM/SOM](../../entrega-parte-2/negocio/tam-sam-som.md).
<!-- /STARUP-PARTE-2-2026-12-02 -->

[← Índice mestre](../../README.md) · [Resultados vigentes](../../evidencias-publicas/README.md) · [Matriz acadêmica](../../academico/avaliacao.md)

> **Versão 2.0 — 01/12/2026.** Os estados históricos são preservados como procedência. O relatório de resultados vigentes prevalece para a rodada local atual. Os caminhos históricos entre crases identificam fontes sob guarda da equipe, não arquivos necessariamente publicados.

#### 10 — Segurança, privacidade e LGPD

> Fonte interna: `documentacao/edicao_2.0/10_Seguranca_Privacidade_e_LGPD/README.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

| Controle | Valor |
|---|---|
| Identificador | DOC-10-001 |
| Versão / data | 2.0 / 01/12/2026 |
| Autor | Equipe StarUP |
| Responsáveis pela conferência | Marlio Ramos: documentação; João Pedro, Giseli Felix: partes técnicas; professores: avaliação acadêmica conforme atribuição |
| Aprovação formal | Não registrada para esta versão |
| Status | VALIDADO (documentalmente) |
| Público | Equipe StarUP, orientadores e mantenedores |

##### Termos técnicos deste módulo

As explicações abaixo ajudam a acompanhar a leitura. Nomes de arquivos, comandos e campos do sistema foram mantidos como aparecem no código.

| Termo | Explicação simples |
|---|---|
| backend | Parte que processa as ações e aplica as regras do sistema. |
| repositório | Local onde o código e seu histórico são organizados. |
| deploy | Publicação de uma versão do sistema para acesso dos usuários. |
| cache | Cópia temporária de dados para acelerar o acesso ou permitir uso sem conexão. |
| sessão | Mecanismo que mantém o usuário identificado após entrar na conta. |
| CSRF | Proteção contra ações enviadas por outro site sem a intenção do usuário. |
| CORS | Regras que controlam quais sites podem ler respostas do servidor pelo navegador. |
| UUID | Identificador usado para distinguir registros. |
| push | Notificação enviada ao navegador com autorização do usuário. |

##### Leitura aprofundada

Explicação detalhada deste módulo (`DETALHAMENTO.md`): conceitos, funcionamento, exemplos, procedimentos e limites.

##### Objetivo e escopo

Reunimos os controles de segurança identificados no código e as medidas de privacidade que ainda precisamos definir.

Esta é uma avaliação técnica inicial, não parecer jurídico nem declaração de conformidade.

##### Controles encontrados

Sessão HttpOnly, SameSite=Lax e Secure fora de DEBUG; CSRF nas escritas; Argon2 como primeiro hasher; permissões por papel/participação; respostas privadas com política de cache; validação de imagens e regravação; allowlist de destinos push; anonimização de identificadores diretos na exclusão. Identidade do investidor fica privada aos participantes, mas acessível à autenticação e operadores autorizados: não é anonimização irreversível.

##### Dados e finalidade técnica observada

E-mail e hash: autenticação. Documento e tipo PF/PJ de cliente: cadastro/validação. Nome e descrição de startup: perfil público. Propostas e entregas: execução privada. Notas: reputação/tração agregada. Endpoints push e chaves: notificações opcionais. Logs e backups podem ampliar tratamento; inventário operacional deve incluí-los.

##### Ameaças e tratamento proposto

Acesso indevido por UUID: testar escopo por participante. CSRF: testar rejeição sem token. Conteúdo/imagem maliciosa: validar limites e sanitização. Abuso de cadastro e manipulação de notas: moderação e monitoramento. Vazamento em logs/backups: minimização, acesso e retenção. CORS e cookies incorretos no deploy separado: ensaio integrado.

##### Pendências antes de lançamento

Definir controlador, operadores, bases legais, prazos e resposta a incidentes; o canal dos titulares foi informado no registro de canal de atendimento; configurar e testar TLS/proxy; planejar MFA de operadores, recuperação de senha e verificação de e-mail; revisar moderação; auditar dependências; validar exclusão também em backups. O código não cifra documento por campo. Criptografia em disco/banco/backups precisa de evidência externa.

##### Resposta a incidentes — minuta

Conter acessos; preservar evidência sem dados desnecessários; avaliar impacto e titulares; acionar responsáveis; corrigir; restaurar com validação; registrar decisão sobre comunicações segundo legislação aplicável verificada. Pessoas, prazos e contatos dependem de definição formal.

##### Fontes, evidências e dependências

Backend: `config/settings.py`, `privacy/services.py`, `common/permissions.py`, `demands/media.py`; arquitetura do repositório. Legislação e versões normativas não foram pesquisadas para parecer legal nesta versão da documentação.

##### Riscos e pendências

Mantemos os pontos de validação deste módulo no controle de pendências. A revisão do código identifica as regras implementadas; a confirmação do funcionamento depende dos testes e das evidências do ambiente de entrega.

##### Histórico documental

| Versão | Data | Descrição |
|---|---|---|
| 1.0 | 29/10/2026 | Primeira edição da documentação do StarUP. |
| 2.0 | 01/12/2026 | Revisão de consistência e incorporação dos testes locais completos. |

Voltar ao índice mestre (`../README.md`)

##### Canal de atendimento confirmado

Para suporte do StarUP e solicitações sobre dados pessoais, utilizar **[endereço de e-mail reservado]**, endereço da Secretaria da Faculdade Senac. Registramos esse canal para ambas as finalidades, conforme o cadastro do projeto.

A confirmação registra o canal indicado; não atribui automaticamente à Secretaria a condição de controladora dos dados. Não foram informados responsável nominal pelo acompanhamento da caixa, prazo de resposta ou retenção das mensagens. O funcionamento do atendimento não foi testado e o endereço ainda não foi incluído na política do site publicado por esta atualização. Não foram enviadas mensagens de teste.

#### 10 — Seguranca Privacidade e LGPD: explicação detalhada

> Fonte interna: `documentacao/edicao_2.0/10_Seguranca_Privacidade_e_LGPD/DETALHAMENTO.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

Equipe StarUP · Versão 2.0 · 01/12/2026 · Em revisão

Neste módulo, apresentamos os conceitos, as regras e os procedimentos que utilizamos no StarUP. Registramos os resultados disponíveis e as verificações necessárias para concluir a entrega.

##### Objetivo dos controles

Protegemos identidade, dados privados e integridade das ações. Segurança envolve código, configuração e rotina operacional. Uma validação no navegador não é suficiente, porque o backend também pode receber requisições fora da interface. Por isso conferimos papel, propriedade e estado antes de gravar.

##### Tipos de informação

| Informação | Tratamento esperado |
|---|---|
| Senha | Armazenar hash, nunca texto legível; não registrar em logs. |
| E-mail e documento do cliente | Restringir ao uso cadastral e às permissões previstas. |
| Perfil público da startup | Exibir apenas campos definidos para publicação. |
| Proposta e entrega | Restringir aos participantes autorizados. |
| Avaliação | Vincular à solução e aplicar regras de publicação. |
| Inscrição push | Manter privada e usar somente na finalidade autorizada. |

##### Sessão, CSRF e CORS

Sessão permite ao servidor reconhecer a conta. CSRF ajuda a impedir escritas provocadas por outro site sem intenção do usuário. CORS controla a leitura de respostas por páginas em outras origens; não é um substituto para autenticação. Não devemos desligar esses controles apenas para fazer um teste passar.

Cookies Secure dependem de HTTPS fora de desenvolvimento. HttpOnly impede leitura do cookie por JavaScript. SameSite limita situações de envio entre sites. A configuração precisa corresponder ao modo real de publicação. O fluxo deve ser testado no navegador, não presumido apenas pela presença das opções.

##### Privacidade do investidor

Não há diretório público de investidores no MVP. O alias privado não torna a pessoa juridicamente anônima: a plataforma mantém dados de autenticação. O controle de acesso de operadores precisa ser tratado separadamente do acesso de participantes comuns.

##### Exclusão de conta

A rotina remove ou sanitiza identificadores diretos, textos e inscrições conforme o código. Ela não deve ser descrita como remoção irreversível de toda informação de todos os backups. Registros mínimos e vínculos podem permanecer. Política de retenção e avaliação de reidentificação exigem definição operacional.

##### Imagens e arquivos

Arquivos enviados precisam ter tipo, tamanho e resolução conferidos. A regravação remove metadados e reduz riscos. Servir a imagem por uma rota autorizada permite aplicar a visibilidade da demanda; um diretório público irrestrito não teria a mesma proteção. O processo também precisa limpar arquivos quando a operação falha ou o conteúdo é removido.

##### Gestão de incidentes

Registrar o que ocorreu, conter o problema, preservar evidências úteis, avaliar dados afetados e acionar responsáveis. Comunicação legal depende do caso e de avaliação adequada; não inventamos prazos ou obrigações sem verificação específica. Contatos, controlador, bases e retenção ainda precisam de decisão da equipe.

##### Revisão de dependências

Conhecer a versão e a licença das bibliotecas ajuda a manter o software. Uma lista de dependências não equivale a uma análise de vulnerabilidade. O relatório deve indicar ferramenta, base consultada, data, versões e resultado. Nenhuma certificação de segurança ou conformidade legal é declarada por esta documentação.

##### Referências e continuidade

Consultar o resumo do módulo (`README.md`), o glossário (`../00_Governanca_Documental/GLOSSARIO_SIMPLES.md`) e o índice geral (`../README.md`). As descrições técnicas consideram o backend no commit `e2093451db2893da1ceda861584b6fdc2cd0f3b3` e o frontend no commit `14855eb5719f78cb9c4e37f1fb28173b7f841e01`, conforme o catálogo de evidências. Contexto, propostas e procedimentos são diferenciados de execução comprovada.

Material operacional adicional: INVENTARIO DE DADOS E CONTROLES (`INVENTARIO_DE_DADOS_E_CONTROLES.md`).

##### Canal de atendimento confirmado

Para suporte do StarUP e solicitações sobre dados pessoais, utilizar **[endereço de e-mail reservado]**, endereço da Secretaria da Faculdade Senac. Registramos esse canal para ambas as finalidades, conforme o cadastro do projeto.

A confirmação registra o canal indicado; não atribui automaticamente à Secretaria a condição de controladora dos dados. Não foram informados responsável nominal pelo acompanhamento da caixa, prazo de resposta ou retenção das mensagens. O funcionamento do atendimento não foi testado e o endereço ainda não foi incluído na política do site publicado por esta atualização. Não foram enviadas mensagens de teste.

#### Inventário técnico de dados e controles

> Fonte interna: `documentacao/edicao_2.0/10_Seguranca_Privacidade_e_LGPD/INVENTARIO_DE_DADOS_E_CONTROLES.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


Equipe StarUP · 2.0 · 17/11/2026

| Grupo de dados | Uso técnico identificado | Exposição esperada | Controle identificado | Complemento operacional |
|---|---|---|---|---|
| E-mail e senha em hash | Autenticar conta | Privado | Sessão, hash e respostas restritas | Acesso de operadores e retenção |
| Documento de cliente | Cadastro PF/PJ | Privado | Validação e projeção pública limitada | Finalidade institucional e prazo |
| Nome, descrição, site e setor de startup | Perfil e descoberta | Público conforme API | Campos públicos enumerados | Revisão de conteúdo e canal de atendimento |
| Demanda, tags e imagens | Descrever necessidade | Conforme visibilidade | Escopo de consulta e imagem autorizada | Política de conteúdo e mídia |
| Proposta e entrega | Executar conexão | Participantes autorizados | Serviços e permissões por vínculo | Retenção e tratamento de conflito |
| Nota | Confirmar entrega e compor histórico | Conforme projeção/agregação | Nota única e faixa 1–5 | Contestação e prevenção de combinação |
| Investidor | Consulta com identidade isolada | Autenticação privada | Perfil não incluído em diretório público | Acesso administrativo e retenção |
| Inscrição push | Notificação opcional | Privado | Consentimento, allowlist e payload genérico | Limpeza de inscrições e tentativas |
| Logs e backups | Operação e recuperação | Acesso restrito | Necessidade de configuração operacional | Retenção, proteção e restauração |

##### Decisões ainda necessárias

A descrição técnica acima está pronta. Identificação do controlador, canal de contato, operadores e prazos devem refletir a operação real. Não há como extrair um contato oficial ou uma decisão institucional do código. As bases e obrigações aplicáveis exigem análise apropriada antes de publicação comercial.

##### Procedimento de revisão

Conferir cada grupo; verificar se aparecem novos campos ou integrações; registrar finalidade, acesso e período de manutenção; remover coleta sem necessidade definida; testar se os campos privados permanecem fora das respostas públicas; revisar backup e logs. Não substituir essa conferência por uma declaração genérica de conformidade.

## Rastreabilidade e metadados

- [Catálogo de entregáveis do módulo](../../rastreabilidade/README.md#modulo-10)
- [Metadados históricos do módulo](../../metadados/README.md#modulo-10)
