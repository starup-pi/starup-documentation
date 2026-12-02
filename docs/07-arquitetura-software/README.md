---
document_id: "DOC-PI-05-STARUP-30AB021DCC60"
title: "Módulo 07 — Arquitetura de software"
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

# Módulo 07 — Arquitetura de software

> **Leitura vigente (02/12/2026):** [Atualização consolidada](../../entrega-parte-2/atualizacao-vigente.md) · [Inspeção da main](../../entrega-parte-2/tecnica/inspecao-github.md). As informações históricas abaixo são preservadas; o ranking por regras e a simulação de contratação são os recursos verificados na main.

**Relatório integrado de regras de negócios, tecnologias e High Tech:** [Markdown](../../entrega-parte-2/tecnica/regras-de-negocio-e-high-tech.md) · [PDF](../../entrega-parte-2/arquivos/StarUP_Relatorio_Regras_de_Negocio_e_High_Tech_2.0.pdf).

<!-- STARUP-PARTE-2-2026-12-02 -->
> **Atualização de 02/12/2026 — versão 2.0.** Consulte a [entrega consolidada](../../entrega-parte-2/README.md) e o [registro vigente](../../entrega-parte-2/atualizacao-vigente.md). Preservamos a análise histórica abaixo. Machine Learning e pagamentos são informados como implementados pela equipe; homologação específica não comprovada. Os valores de mercado vigentes constam em [TAM/SAM/SOM](../../entrega-parte-2/negocio/tam-sam-som.md).
<!-- /STARUP-PARTE-2-2026-12-02 -->

[← Índice mestre](../../README.md) · [Resultados vigentes](../../evidencias-publicas/README.md) · [Matriz acadêmica](../../academico/avaliacao.md)

> **Versão 2.0 — 01/12/2026.** Os estados históricos são preservados como procedência. O relatório de resultados vigentes prevalece para a rodada local atual. Os caminhos históricos entre crases identificam fontes sob guarda da equipe, não arquivos necessariamente publicados.

#### 07 — Arquitetura de software

> Fonte interna: `documentacao/edicao_2.0/07_Arquitetura_de_Software/README.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

| Controle | Valor |
|---|---|
| Identificador | DOC-07-001 |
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
| deploy | Publicação de uma versão do sistema para acesso dos usuários. |
| PWA | Aplicação web que pode ser instalada e oferecer recursos limitados sem conexão. |
| sessão | Mecanismo que mantém o usuário identificado após entrar na conta. |
| CSRF | Proteção contra ações enviadas por outro site sem a intenção do usuário. |
| CORS | Regras que controlam quais sites podem ler respostas do servidor pelo navegador. |
| proxy | Intermediário que encaminha uma requisição para outro servidor. |
| mesma origem | Mesmo protocolo, domínio e porta usados pelo navegador. |
| migração | Alteração controlada da estrutura do banco de dados. |
| ADR | Registro de uma decisão importante sobre a organização técnica do sistema. |
| push | Notificação enviada ao navegador com autorização do usuário. |
| outbox | Fila persistente de mensagens que ainda precisam ser enviadas. |
| storage | Local usado para guardar arquivos. |
| legado | Parte anterior do sistema que ainda foi mantida. |

##### Leitura aprofundada

Explicação detalhada deste módulo (`DETALHAMENTO.md`): conceitos, funcionamento, exemplos, procedimentos e limites.

##### Objetivo e escopo

Descrevemos como as partes do StarUP se comunicam e quais decisões orientam essa organização.

O sistema atual é um backend organizado em módulos Django, com uma PWA que não exige etapa de preparação dos arquivos. A configuração recomendada serve a interface e a API na mesma origem. Não foram encontrados React ou Angular no frontend atual.

##### Estrutura lógica

`accounts`: autenticação e conta. `usuarios`: identidade e estruturas legadas. `profiles`: perfis por tipo de usuário. `demands`: demandas e mídia. `solutions`: propostas e transições. `reviews`: confirmação e nota. `feed`: conjunto de dados permitido para exibição pública. `privacy`: consentimento e exclusão. `notifications`: inscrições e outbox. `common`: permissões, erros e infraestrutura compartilhada.

##### Decisões existentes extraídas

- DEC-001: o login usa sessão e proteção CSRF. O token de autenticação não fica no armazenamento local do navegador.
- DEC-002: as regras são executadas em funções próprias. Operações relacionadas usam transações: se uma etapa falhar, o banco desfaz as alterações do conjunto. Não são usadas ações automáticas de negócio por eventos do Django, chamados signals.
- DEC-003: FeedPost liga cada publicação a um tipo de registro por chaves estrangeiras. Isso permite ao banco conferir os vínculos. A alternativa chamada GenericForeignKey foi descartada porque não oferece a mesma verificação direta.
- DEC-004: estruturas antigas foram mantidas para permitir a transferência controlada dos dados.
- DEC-005: as notificações ficam em uma fila salva no banco. Um comando programado faz o envio, sem a ferramenta Celery.

Essas decisões já estavam descritas no repositório. Não representam novas aprovações da equipe.

##### Riscos arquiteturais

Se o frontend for publicado separadamente na Vercel, será necessário encaminhar corretamente as chamadas à API e revisar as configurações de autenticação e segurança. A existência de origem Vercel em CORS não altera API_BASE vazio: o cliente continua buscando na própria origem. Não há evidência suficiente para validar o ambiente Render/Vercel efetivamente publicado.

O código Python carrega e ordena os resultados do ranking. É preciso medir o desempenho quando a quantidade de registros aumentar. Banco, Redis e storage precisam de políticas operacionais e recuperação comprovada.

##### ADR proposta

ADR-001: manter mesma origem no deploy ou documentar proxy verificável. Estado: PROPOSTO. Motivo: compatibilidade com sessão, proteção CSRF e resolução relativa da API. Alternativas: servir PWA pelo Django, proxy reverso ou reformular integração entre origens. Escolha final depende do ambiente e teste completo.

##### Fontes, evidências e dependências

Backend: `docs/architecture.md`, `config/settings.py`, `config/urls.py`; frontend `app.js` (API_BASE).

##### Riscos e pendências

Mantemos os pontos de validação deste módulo no controle de pendências. A revisão do código identifica as regras implementadas; a confirmação do funcionamento depende dos testes e das evidências do ambiente de entrega.

##### Histórico documental

| Versão | Data | Descrição |
|---|---|---|
| 1.0 | 29/10/2026 | Primeira edição da documentação do StarUP. |
| 2.0 | 17/11/2026 | Revisão de consistência e incorporação dos testes locais completos. |

Voltar ao índice mestre (`../README.md`)

#### 07 — Arquitetura de Software: explicação detalhada

> Fonte interna: `documentacao/edicao_2.0/07_Arquitetura_de_Software/DETALHAMENTO.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

Equipe StarUP · Versão 2.0 · 17/11/2026 · Em revisão

Neste módulo, apresentamos os conceitos, as regras e os procedimentos que utilizamos no StarUP. Registramos os resultados disponíveis e as verificações necessárias para concluir a entrega.

##### Organização geral

O frontend é feito com HTML, CSS e JavaScript puro. HTML estrutura o conteúdo; CSS define apresentação; JavaScript controla interação e comunicação. Não há etapa de build obrigatória no frontend descrito. O backend usa Django com Django REST Framework, que recebe requisições, aplica regras e responde pela API.

PostgreSQL mantém os dados persistentes. Redis apoia cache e limites compartilhados conforme configuração. Arquivos de imagens ficam no storage do Django. O backend verifica a permissão antes de servir essas imagens. Notificações usam uma fila persistente para envio posterior.

##### Camadas da aplicação

| Camada | Responsabilidade | Exemplo |
|---|---|---|
| Interface | Coletar ações e apresentar resultados | Formulário de demanda em app.js. |
| View | Receber a chamada e devolver resposta | Rota de criar demanda. |
| Serializer | Conferir formato e campos | Limite de título e validação de tags. |
| Service | Executar regra de negócio | Aceitar proposta dentro de transação. |
| Selector | Consultar somente dados permitidos | Listar demandas visíveis ao participante. |
| Model e banco | Representar dados e aplicar restrições | Proposta única por startup/demanda. |

Essas responsabilidades se complementam. Validar um campo no navegador melhora a experiência, mas não substitui a validação do servidor. Uma restrição no banco funciona como defesa adicional para integridade, especialmente em solicitações concorrentes.

##### Decisões e efeitos

A sessão mantém a identificação da conta sem guardar token de login no localStorage. A proteção CSRF confere escritas originadas no navegador. As operações centrais usam serviços explícitos e transações. O histórico ajuda a compreender mudanças de estado. A separação entre registros públicos e privados reduz exposição indevida.

##### Hospedagem e mesma origem

O frontend usa API_BASE vazio, portanto chama a API no próprio endereço da página. Uma publicação separada na Vercel precisa de encaminhamento ou arquitetura compatível. As consultas públicas funcionaram no domínio testado e gravações de Cliente foram confirmadas. Isso não descreve automaticamente toda a configuração do painel de hospedagem nem valida todos os papéis.

##### Escalabilidade e manutenção

A pontuação do matching é calculada e ordenada em Python. Com aumento do volume, precisamos medir consumo, tempo e quantidade de consultas. A melhoria deve partir de medição, não da escolha antecipada de uma tecnologia mais complexa. Alterar a forma de calcular pode afetar ranking, contrato e testes.

##### Registro de decisão arquitetural

Cada decisão nova deve explicar problema, alternativas, escolha, benefícios, custos e consequências. Por exemplo, escolher servir interface e API na mesma origem simplifica a sessão, mas define como a infraestrutura deve encaminhar os arquivos. Registrar a decisão permite entender o motivo quando outra pessoa assumir a manutenção.

##### Referências e continuidade

Consultar o resumo do módulo (`README.md`), o glossário (`../00_Governanca_Documental/GLOSSARIO_SIMPLES.md`) e o índice geral (`../README.md`). As descrições técnicas consideram o backend no commit `e2093451db2893da1ceda861584b6fdc2cd0f3b3` e o frontend no commit `14855eb5719f78cb9c4e37f1fb28173b7f841e01`, conforme o catálogo de evidências. Contexto, propostas e procedimentos são diferenciados de execução comprovada.

## Rastreabilidade e metadados

- [Catálogo de entregáveis do módulo](../../rastreabilidade/README.md#modulo-07)
- [Metadados históricos do módulo](../../metadados/README.md#modulo-07)
