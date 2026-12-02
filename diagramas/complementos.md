---
document_id: "DOC-PI-05-STARUP-4DEDE064C4CA"
title: "5.1. Complementos de governança, produto, qualidade e operação"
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

# 5.1. Complementos de governança, produto, qualidade e operação

[← Índice mestre](../README.md) · [Resultados vigentes](../evidencias-publicas/README.md) · [Matriz acadêmica](../academico/avaliacao.md)

> **Versão 2.0 — 01/12/2026.** Os estados históricos são preservados como procedência. O relatório de resultados vigentes prevalece para a rodada local atual. Os caminhos históricos entre crases identificam fontes sob guarda da equipe, não arquivos necessariamente publicados.

### Complementos de governança, produto, modelos e operação

> Fonte interna: `documentacao/edicao_4.4/01_Complementos_documentais.md`. Registro de referência. Os resultados locais de 01/12 na seção 1 prevalecem; roteiros não executados não representam evidências.

Equipe StarUP | Faculdade Senac Pernambuco | ADS 39 | 2026.2 | 01/12/2026

#### Política documental e qualidade
Mantemos um índice mestre, os 521 IDs ENT-0001 a ENT-0521 e as referências originais. Nomeamos novos arquivos por módulo e assunto, sem substituir IDs existentes. Uma revisão altera a edição, registra data, origem e motivo; preservamos baselines históricas somente para consulta. Cada evidência registra origem, versão, ambiente, resultado e limite. Se um requisito mudar, atualizamos regra, código, teste e matriz na mesma revisão. Arquivamos versões anteriores em acesso restrito; não removemos dados necessários à defesa acadêmica. O manifesto SHA-256 controla integridade, não autoria nem aceite. Para novos documentos, usamos `documentacao/edicao_2.0/00_Governanca_Documental/template_documento.md`. A conferência de conteúdo é feita por responsável técnico ou de produto; a aprovação é registrada pelo próprio responsável. Não atribuímos assinatura a terceiros. A cada release, conferimos IDs únicos, arquivos citados, versões, consistência dos valores de negócio, evidências e pendências; o indicador de rastreabilidade é referências existentes / total catalogado, separado da cobertura funcional e de aceite. Todos os 521 IDs possuem referência de localização, mas não equivalem a 521 entregas aprovadas.

#### Organização da equipe, comunicação e riscos
Trabalhamos com o cadastro e as responsabilidades da edição 2.0, preservados em `16_Equipe_de_Desenvolvimento_e_GitHub/equipe_confirmada.json`. Propomos revisão de produto, interface, backend e documentação antes de cada release, com decisões no backlog/Trello e no changelog; a equipe confirma capacidade, data e autoria antes de atribuir tarefas. Não inventamos sobrenomes, especialidades ou contribuições por commit.

| Risco | Impacto | Controle e condição de encerramento |
|---|---|---|
| Site implantado divergir do código | Fluxos diferentes dos documentados | Registrar SHA do deploy e evidência dos testes autorizados |
| Falha do banco ou dependências | Impossibilidade de completar fluxo | Teste PostgreSQL isolado, migrações e restauração verificada |
| Web Push não entregue | Usuário não recebe aviso | Conferir consentimento, fila, worker, entrega e revogação em conta de teste |
| Ausência de validação comercial | Receita não comprovada | Distinguir aceite de proposta e pagamento confirmado; controlar coortes |
| Exposição de dados | Risco de privacidade | Restringir originais e logs, revisar publicação e direitos de acesso |
| Recomendação injusta ou inadequada | Baixa confiança | Explicar pontuação, usar conjunto rotulado para avaliação futura; não alegar auditoria financeira |

#### Regras de negócio consolidadas e FAQ
- Contratante: pessoa física ou empresa, publica demanda, compara e aceita uma proposta, acompanha execução, confirma entrega por avaliação de 1 a 5. O foco comercial inicial da cobrança é a empresa. Startup: envia proposta, executa e entrega. Investidor: consulta informações públicas e ranking sem expor seu perfil publicamente.
- Teste comercial planejado: R$ 19,90 pelo período de 30 a 45 dias, R$ 7,99 para StarUP e R$ 11,91 para startup. Continuidade opcional R$ 34,90/mês, 25% para StarUP (R$ 8,725 antes de arredondamento; R$ 8,73 quando arredondado, saldo R$ 26,17). Não há renovação automática do teste. Investimento: divisão proposta 50/50 do dinheiro, condicionada a acordo separado; não determina equity. Cobrança e investimento não estão implementados como fluxo financeiro no MVP. Sem taxa inicial para startups. Não representamos a projeção como receita realizada.
- O que é o score? Pontuação de regras por setor, avaliação, entregas e maturidade; não é auditoria financeira, probabilidade de sucesso ou ML treinado. O selo depende de ao menos uma entrega concluída e média >=4.
- Como tratar erro? Repetir leitura segura; para escrita, verificar estado antes de reenviar; registrar data, ambiente, passos, mensagem e versão sem credenciais. Canal e responsabilidades: módulo 13.
- Como excluir conta? Consultar política de privacidade e fluxo de exclusão; não afirmar eliminação universal de histórico quando há dados sujeitos a retenção. Atender solicitações por canal confirmado e registrar resposta.

#### Modelos complementares — visão conceitual, não diagramas de execução homologada
##### Casos de uso e papéis
```mermaid
flowchart LR
 C[Contratante] --> P[Publicar demanda]
 C --> A[Aceitar ou rejeitar proposta]
 C --> V[Confirmar entrega e avaliar]
 S[Startup] --> E[Enviar proposta]
 S --> X[Executar e entregar]
 I[Investidor] --> R[Consultar vitrine e ranking público]
 C --> R
 S --> R
 P --> E --> A --> X --> V
```
##### Modelo de classes conceitual
```mermaid
classDiagram
 class Conta
 class PerfilCliente
 class PerfilStartup
 class Demanda
 class Solucao
 class Avaliacao
 Conta "1" -- "0..1" PerfilCliente
 Conta "1" -- "0..1" PerfilStartup
 PerfilCliente "1" -- "0..*" Demanda
 Demanda "1" -- "0..*" Solucao
 PerfilStartup "1" -- "0..*" Solucao
 Solucao "1" -- "0..1" Avaliacao
```
O diagrama representa relações centrais de negócio; tipos, campos e cardinalidades físicas devem ser conferidos no dicionário e nas migrações; não substitui introspecção PostgreSQL.

##### Atividade do processo principal
```mermaid
flowchart TD
 A([Início]) --> B[Cliente publica demanda]
 B --> C[Startup envia proposta]
 C --> D{Cliente aceita?}
 D -- Não --> E[Rejeição ou aguardar outra proposta]
 D -- Sim --> F[Startup inicia execução]
 F --> G[Startup registra entrega]
 G --> H[Cliente avalia de 1 a 5]
 H --> I([Conclusão])
```

##### C4 simplificado — contexto e contêineres
```mermaid
flowchart LR
 U[Contratante / Startup / Investidor] --> W[Frontend web/PWA]
 W --> API[API REST Django/DRF]
 API --> PG[(PostgreSQL)]
 API -. configuração prevista .-> CACHE[Cache / Redis]
 API -. fila de push .-> WORKER[Comando de envio]
 WORKER -. Web Push .-> N[Navegador]
```
Visão de implantação planejada: frontend Vercel, backend/API Render e PostgreSQL; endpoints e commit implantado devem ser confirmados. Em teste local, usamos o compose e variáveis do backend. Não declaramos serviço Redis, worker ou configuração de produção como ativos sem verificação. O modelo de componentes separa contas, demandas, soluções, avaliações, feed, matching, privacidade e notificações no backend. Consulte `backend/docs/architecture.md`, `backend/config/urls.py`, `backend/src/starup_backend`, `backend/openapi.yaml` e os SVG/Mermaid 4.1 e 2.0.

#### Decisões de arquitetura e compatibilidade — registro proposto
| Decisão | Motivo | Trade-off |
|---|---|---|
| PWA com frontend HTML/CSS/JS e API Django/DRF | Separar apresentação e regras | Exige manter contrato e CORS/CSRF coerentes |
| PostgreSQL e transações | Integridade de relações e concorrência | Exige migrações e testes com banco real |
| Matching por fórmula explicável | Poucos dados históricos disponíveis | Não aprende padrões; relevância não medida sem exemplos rotulados |
| API v1 | Estabilizar contrato | Alteração incompatível exige nova versão, plano de migração e aviso; política proposta, não histórico confirmado |
| Web Push opt-in | Consentimento e avisos genéricos | Depende de navegador, chaves, serviço e worker ativos |

#### Roteiro de usabilidade e treinamento
Percorremos cada papel com dados sintéticos. Em avaliação humana, registramos tarefa, tempo, dificuldade, erro, conclusão e feedback voluntário, sem inventar observações. Conferimos navegação por teclado, foco, leitura por tecnologia assistiva, zoom, contraste, mensagens, responsividade e estados vazio/erro. A execução real em navegador continua bloqueada; o roteiro não é evidência de sucesso. Usamos manuais do módulo 15 para orientar cadastro, publicação, proposta, execução, avaliação e consulta pública. As entrevistas com startup e investidor foram informadas como realizadas pela equipe; as respostas sintetizadas no 4.3 vêm dos documentos, não são transcrição nem comprovação de testes externos.

#### Inventário de rotas e tokens visuais extraído da interface
Rotas declaradas em `frontend/index.html`: demandas, inicio, matchmaking, propostas, publicar-demanda, vitrine. A rota de conta e os perfis são tratados também em `frontend/app.js`.

Declarações de variáveis CSS (amostra das primeiras 30 definições):

```css
--ink: #20211e;
--muted: #74766d;
--line: #e5e6de;
--yellow: #f5d535;
--paper: #fff;
--sidebar: 232px;
--radius: 12px;
--sidebar: 206px;
--sidebar: 230px;
```

Fontes declaradas na folha de estilo:

```css
font-family: Inter, "Segoe UI", Arial, sans-serif;
font-family: inherit;
font-family: monospace;
```
Os tokens são extraídos do código, não uma certificação de contraste ou guia Figma aprovado.

### Nosso relatório integrado de execução, qualidade e evidências

> Fonte interna: `documentacao/edicao_4.1/04_Relatorio_integrado_de_testes.md`. Registro de referência. Os resultados locais de 01/12 na seção 1 prevalecem; roteiros não executados não representam evidências.

Edição 4.1 — 01/12/2026 | StarUp | Faculdade Senac Pernambuco

#### Origem e alcance
Incorporamos nosso Plano de Testes de Software v1.3, criado em 09/10 e revisado em 25/11/2026, com 16 páginas e 33 figuras. Preservamos o PDF original em `academico/` sob guarda privada. Apresentamos os resultados históricos como evidências da equipe, não como nova execução da edição 4.1. O cenário QA-CT02 utilizou dados fictícios no sistema efetivamente executado; isso é teste funcional, não venda paga nem pesquisa de usabilidade com participantes externos.

#### Rodadas distintas
| Rodada | Ambiente | Resultado | Identificação |
|---|---|---|---|
| 17/11 — baseline histórica | Python 3.12.10, PostgreSQL 17.12, Node 25.8.2 | 255 backend, 30 frontend; 94 verificações HTTP relatadas; restauração sintética de 27 tabelas e uma imagem | XML backend e `versoes.json` no módulo 11; commits de ORIGENS.json |
| Relatório v1.3, revisão 25/11 | DEV: Django 5.2.18, Python 3.12, PostgreSQL 16.2 isolado; Node 24.22.3 e pytest 9.1.1 | 255 backend aprovados em 6,42 s; 30 frontend; 20 exemplos CPF/CNPJ; schema validado | PDF pp. 2 e 6; mesmos commits declarados; não somamos execuções repetidas |
| Relatório v1.3 — PROD | Chrome e celular Android; ambiente STG indisponível | Fluxo principal, vitrine, perfis, instalação/offline e amostras de acessibilidade aprovados; push reprovado | PDF pp. 4–8 e figuras 1–33 |
| Edição 4.1 — local | Ambiente disponível, Linux | Consultamos os logs e resultados novos em `evidencias/edicao_4.1/`; não presumimos regressão Django ou nova homologação de produção | `VALIDACAO_PACOTE.json` |

Os tempos de execução e versões de PostgreSQL diferem entre os registros; não os confundimos. O XML da rodada de 17/11 contém 255 testes, zero falhas, erros e ignorados, tempo de suíte registrado 16,503 s. O tempo 6,42 s pertence ao relatório revisado de 25/11, não ao XML. O relatório declara commits backend `e2093451db2893da1ceda861584b6fdc2cd0f3b3` e frontend `14855eb5719f78cb9c4e37f1fb28173b7f841e01`; não comprovamos que o deploy atual corresponde ao código corrigido da edição 4.1.

#### Casos e critérios
Relacionamos os casos CT-PUB-01 a 09, CT-01 a CT-10 e CT-AUTO-01/02 à matriz `matriz_testes_25nov.csv`. O critério do plano exige 100% dos casos de alta prioridade, pelo menos 95% geral, nenhum defeito alto/bloqueante em aberto e assinatura da liderança. Não calculamos taxa global a partir de linhas agregadas, retestes e suítes de granularidade diferente. Registramos a ausência de STG e de assinatura como restrições de fechamento. O plano não comprova pagamento, chat, auditoria financeira, recuperação de senha, editais ou anexos de documentos.

#### Desempenho exploratório e acessibilidade
Em DEV, na rodada de 60 requisições com até 10 simultâneas, registramos zero erros e p95 de 30,4 ms (inicial), 37,6 ms (feed) e 34,2 ms (ranking). Na rajada de 300, houve 82 respostas 429 (27,3%), 41 no feed e 41 no ranking; p95 de 32,6/45,1/40,1 ms inclui respostas limitadas. No reteste de 60, registramos p95 de 28,7/42,1/39,6 ms. Não extrapolamos a carga para produção nem para 50 mil usuários. Não certificamos SLA. Em PROD, medimos contraste de 14,94:1, 9,20:1, 8,73:1, 15,71:1, 16,18:1 e 9,29:1 nos pares especificados no PDF p. 6; verificamos foco, teclado e movimento reduzido. Isso não configura auditoria WCAG completa, nem comprova leitor de tela, todos os navegadores ou usuários externos.

#### Evidências visuais
Conservamos as 33 figuras no PDF, pp. 9–16, e indexamos suas legendas e vínculos em `indice_33_figuras.csv`. As figuras 10–17 sustentam o fluxo da demanda QA-CT02 até avaliação 3/5 persistida; as figuras 18–20 sustentam a consulta do investidor; 23–29 ilustram PWA e modo offline; 30–31 demonstram somente a permissão de notificações, não entrega; 32 mostra recusa do login após exclusão; 33 registra movimento reduzido. Mantemos a fonte em ambiente privado porque há dados e imagens de contas e dispositivos. Não publicamos o PDF integral em repositório público sem revisão e autorização.

#### Defeito e decisão de release
Registramos BUG-CT09-01 aberto, severidade média preliminar. A PWA solicitou permissão; dois aceites não produziram aviso no aparelho da startup. Quatro testes locais de Web Push passaram, mas não substituem entrega real. A autenticação no Render foi rejeitada na última tentativa. Não declaramos causa confirmada: verificaremos configuração VAPID, inscrição, consentimento, outbox, worker, resposta do provedor e dispositivo. Definimos reteste e critérios em `05_Roteiro_de_fechamento_operacional.md`. Preservamos o relato de que não houve reteste posterior a pedido do responsável. A nossa recomendação documental é apresentar o MVP com ressalva explícita; não emitimos aceite formal nem encerramos o bug sem evidência.

#### Validação de pessoas e pesquisa
Registramos, conforme nosso relato, entrevistas com uma startup e um investidor. Consolidamos a pesquisa secundária, as personas e o JTBD já disponíveis; não atribuímos respostas específicas sem registros. As seis simulações da edição 3.3 permanecem propostas não executadas. O teste funcional executado em sistema real com dados fictícios é evidência legítima de qualidade técnica, mas não substitui validação de mercado, satisfação ou teste com participantes externos. Não recebemos feedback adicional dos professores conforme relato da equipe.

Fonte principal: nosso PDF v1.3, pp. 1–8 (método, critérios, defeitos e resultados), pp. 9–16 (figuras). Fonte independente dentro da nossa documentação: `../edicao_2.0/11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/` (rodada histórica).

### Roteiro operacional de homologação — a executar em ambiente autorizado

> Fonte interna: `documentacao/edicao_4.4/03_Roteiro_de_homologacao.md`. Registro de referência. Os resultados locais de 01/12 na seção 1 prevalecem; roteiros não executados não representam evidências.

Usamos banco isolado ou homologação aprovada; dados fictícios, contas exclusivas, sem segredos em logs. Identificamos commit, ambiente, data, responsável, evidência e resultado por caso. Não usamos produção para carga, migração destrutiva ou restauração.

#### Backend / PostgreSQL
Executamos `scripts/validar_local.ps1` após configurar Python 3.12, uv, PostgreSQL isolado e `PWA_ROOT` conforme `GUIA_GIT.md`. Confirmamos dependências, check do Django, migrações sem divergências, suíte completa, esquema, lint e auditoria. Guardamos logs e XML. Verificamos restauração isolada conforme módulo 12. Critério: sem falhas bloqueantes e resultado registrado; não consideramos a base histórica uma execução desta edição.

#### Testes ponta a ponta
| Caso | Passos e resultado esperado | Resultado atual |
|---|---|---|
| E2E-01 | Visitante abre página, vitrine, busca, filtros, perfil público e privacidade; nenhuma escrita privada. | A executar no navegador real |
| E2E-02 | Criar/entrar como contratante CPF/CNPJ de teste, publicar demanda com campos válidos, confirmar visibilidade. | A executar |
| E2E-03 | Criar/entrar como startup, localizar demanda pública compatível, enviar proposta única; tentativa duplicada não cria outro registro. | A executar |
| E2E-04 | Contratante aceita uma proposta; concorrentes ficam rejeitadas, estado consistente; outro usuário não altera demanda. | A executar |
| E2E-05 | Startup aceita no fluxo já selecionado: inicia execução e registra entrega; transições inválidas negadas pelo backend. | A executar |
| E2E-06 | Contratante avalia 1–5 e conclui; avaliação única, vitrine pública conforme visibilidade. | A executar |
| E2E-07 | Investidor entra e consulta ranking/perfis; não publica demanda nem acessa workspace privado, não expõe identidade. | A executar |
| E2E-08 | Logout, login inválido, expiração, cancelamento/retirada/rejeição e exclusão em contas de teste; respostas coerentes. | A executar |
| E2E-09 | Desktop e celular, teclado, foco, zoom, estados de erro e offline; registro de acessibilidade. | A executar |
| E2E-10 | Conferir versões reais de frontend/API e consistência de contrato, sem enviar dados reais. | A executar |

#### Web Push em produção controlada
Com autorização do mantenedor, identificamos SHA implantado, HTTPS, browser com suporte, permissão e inscrição voluntária de conta exclusiva. Ativamos notificações; registramos aceite de uma proposta de teste. Conferimos fila e worker pelo mantenedor, sem expor endpoints/chaves. Esperamos aviso genérico e abertura na origem correta; repetimos com a PWA em segundo plano. Revogamos consentimento; novo evento não deve gerar envio a essa inscrição. Verificamos tratamento de falha de ativação, sem travar o botão. Guardamos capturas anonimizadas e logs mínimos. Critério: aviso recebido e revogação comprovada, ou defeito permanece aberto. Não executado neste ambiente.

#### Registro de execução
Usamos `registro_homologacao.csv`. Se um teste falhar, registramos falha, gravidade, reprodução, versão corrigida e reteste. Não alteramos status sem evidência. Para liberar publicação, responsável confirma risco residual e escopo; aceite acadêmico é decisão dos docentes.
