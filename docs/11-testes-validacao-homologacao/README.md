---
document_id: "DOC-PI-05-STARUP-9D35638DFFDD"
title: "Módulo 11 — Qualidade, testes, validação e homologação"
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

# Módulo 11 — Qualidade, testes, validação e homologação

> **Leitura vigente (02/12/2026):** [Atualização consolidada](../../entrega-parte-2/atualizacao-vigente.md) · [Inspeção da main](../../entrega-parte-2/tecnica/inspecao-github.md). As informações históricas abaixo são preservadas; o ranking por regras e a simulação de contratação são os recursos verificados na main.

<!-- STARUP-PARTE-2-2026-12-02 -->
> **Atualização de 02/12/2026 — versão 2.0.** Consulte a [entrega consolidada](../../entrega-parte-2/README.md) e o [registro vigente](../../entrega-parte-2/atualizacao-vigente.md). Preservamos a análise histórica abaixo. Machine Learning e pagamentos são informados como implementados pela equipe; homologação específica não comprovada. Os valores de mercado vigentes constam em [TAM/SAM/SOM](../../entrega-parte-2/negocio/tam-sam-som.md).
<!-- /STARUP-PARTE-2-2026-12-02 -->

[← Índice mestre](../../README.md) · [Resultados vigentes](../../evidencias-publicas/README.md) · [Matriz acadêmica](../../academico/avaliacao.md)

> **Versão 2.0 — 01/12/2026.** Os estados históricos são preservados como procedência. O relatório de resultados vigentes prevalece para a rodada local atual. Os caminhos históricos entre crases identificam fontes sob guarda da equipe, não arquivos necessariamente publicados.

#### 11 — Qualidade, testes, validação e homologação

> Fonte interna: `documentacao/edicao_2.0/11_Qualidade_Testes_Validacao_e_Homologacao/README.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


| Controle | Valor |
|---|---|
| Identificador | DOC-11-001 |
| Versão / data | 2.0 / 17/11/2026 |
| Referências técnicas | João Pedro, Victor Torres e Luís Augusto |
| Referência documental | Marlio Ramos |
| Aceite formal | Não registrado |

##### Resultado atual

255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Django check, migrações, OpenAPI, pip check, Ruff e Black passaram no alcance descrito no relatório. A rodada foi repetida por roteiro em novo banco isolado.

Os 234 casos com banco antes não selecionados agora integram os 255 aprovados. Os 257 casos mencionados nos relatórios antigos pertencem ao patch de contrato com dois casos adicionais, que não foi aplicado nesta execução.

##### Interpretação

Testes backend exercitam PostgreSQL e substituem cache, e-mail e transporte push conforme config.test_settings. Frontend usa DOM/rede/cache simulados, com adaptação externa de CRLF/LF para Windows. O roteiro HTTP usa servidor e sessões reais em localhost; não é jornada em navegador real. Os números não devem ser somados como casos independentes ou cobertura de código.

Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal.

##### Leitura e evidências

- Relatório da execução local (`RELATORIO_TESTES_LOCAIS_2026_11_17.md`).
- Evidências de novembro (`evidencias_2026_11_17/README.md`).
- Matriz técnica atual (`matriz_validacao_2026_11_17.csv`).
- Roteiro de reprodução (`../12_DevOps_Infraestrutura_e_Configuracoes/REPRODUZIR_TESTES_LOCAIS.md`).
- Roteiro integrado (`ROTEIRO_INTEGRADO_DE_TESTES.md`).
- Registro de aceite — minuta (`REGISTRO_DE_ACEITE_DOS_RESULTADOS.md`).

##### Homologação

Os cenários de homologação registram a evidência técnica disponível sem atribuir aprovação de usuário. RF-011 permanece com push real não executado. A decisão final deve identificar pessoa, data, versão, ambiente, alcance e evidências.

##### Histórico de outubro

- Testes públicos (`RELATORIO_TESTES_PUBLICADOS_2026_10_29.md`).
- Cliente autenticado (`RELATORIO_CLIENTE_AUTENTICADO_2026_10_29.md`).
- Revisão técnica (`PARECER_REVISAO_TECNICA.md`).
- Patch de contrato (`RELATORIO_CORRECAO_CONTRATO.md`).
- Dependências propostas e testes parciais (`RELATORIO_DEPENDENCIAS_E_TESTES.md`).

Esses registros mantêm suas contagens, condições e limites originais. Suas pendências antigas não substituem a situação atual (`../00_Governanca_Documental/SITUACAO_ATUAL_DA_ENTREGA.md`).

##### Histórico documental

| Versão | Data | Descrição |
|---|---|---|
| 1.0 | 29/10/2026 | Primeira edição. |
| 2.0 | 17/11/2026 | Testes locais completos e consolidação das evidências. |

Voltar ao índice (`../README.md`).

#### 11 — Qualidade Testes Validacao e Homologacao: explicação detalhada

> Fonte interna: `documentacao/edicao_2.0/11_Qualidade_Testes_Validacao_e_Homologacao/DETALHAMENTO.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

Equipe StarUP · Versão 2.0 · 17/11/2026 · Em revisão

Neste módulo, apresentamos os conceitos, as regras e os procedimentos que utilizamos no StarUP. Registramos os resultados disponíveis e as verificações necessárias para concluir a entrega.

##### Diferença entre verificar e homologar

Verificar significa conferir um comportamento ou artefato. Homologar significa confirmar com responsáveis que o conjunto atende ao uso esperado. Testes automatizados ajudam a detectar regressões, mas não substituem todo o uso no navegador nem decisões sobre privacidade e operação.

##### Situação comprovada na rodada registrada

255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Não houve falha ou caso não selecionado na suíte backend da baseline. Os relatórios de outubro preservam as rodadas de 21/23 casos sem banco; os dois testes adicionais do patch não foram executados nesta baseline sem alterações. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal.

##### Como preparar um caso de teste

Registrar identificador, requisito, pré-condições, ambiente, dados fictícios, passos, resultado esperado, observado, situação e evidência. O resultado observado deve descrever o que aconteceu. Evitar “funcionou” sem dizer qual ação e qual informação foram verificadas.

Exemplo: criar demanda com título, descrição e categoria; enviar; verificar confirmação e registro em Minhas demandas; recarregar; confirmar os dados. Se a gravação falhar, guardar resposta e contexto sem segredo. Se o ambiente estiver indisponível, marcar BLOQUEADO, não REPROVADO por defeito da regra.

##### Fluxo integrado a concluir

A cadeia demanda → proposta → aceite → início → entrega → avaliação foi concluída pela API HTTP local. Os testes também cobriram recusas, concorrência na suíte PostgreSQL e isolamento. Ainda falta repetir a jornada pela interface em navegador real e conferir o ambiente publicado. Evidências (`RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

##### Entrada e saída de uma rodada

Entrada: ambiente autorizado, versões identificadas, contas de teste e banco separado. Saída: resultados registrados, falhas classificadas, impedimentos descritos e decisão sobre riscos restantes. Os critérios de aceite do MVP precisam ser confirmados pelos responsáveis; testes aprovados não produzem uma assinatura automática.

##### Criticidade

Falha que expõe dado privado ou permite alteração indevida merece prioridade alta de investigação. Um texto desalinhado pode ter impacto menor, mas ainda prejudicar uso. Severidade mede o efeito; prioridade mede a ordem de correção. Ambas devem ser justificadas pelo cenário.

##### Relatórios e evidências

Os relatórios públicos e autenticados preservam resultados históricos. Uma rodada nova deve informar data, alterações desde a anterior e testes repetidos. Não apagar falhas ou limites antigos para parecer que todos os cenários foram cobertos. Registrar a correção e o teste que comprovou o novo comportamento.

##### Referências e continuidade

Consultar o resumo do módulo (`README.md`), o glossário (`../00_Governanca_Documental/GLOSSARIO_SIMPLES.md`) e o índice geral (`../README.md`). As descrições técnicas consideram o backend no commit `e2093451db2893da1ceda861584b6fdc2cd0f3b3` e o frontend no commit `14855eb5719f78cb9c4e37f1fb28173b7f841e01`, conforme o catálogo de evidências. Contexto, propostas e procedimentos são diferenciados de execução comprovada.

Material operacional adicional: ROTEIRO INTEGRADO DE TESTES (`ROTEIRO_INTEGRADO_DE_TESTES.md`).

#### Roteiro integrado de testes do StarUP

> Fonte interna: `documentacao/edicao_2.0/11_Qualidade_Testes_Validacao_e_Homologacao/ROTEIRO_INTEGRADO_DE_TESTES.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


Equipe StarUP · 2.0 · 17/11/2026

##### Preparação

Usar cliente A, cliente B, startup A, startup B e investidor de teste, com registros claramente fictícios. Ter a versão do sistema e um ambiente autorizado. Para cenários de concorrência e migrações, usar PostgreSQL separado. Não usar documento de uma empresa real para simular identidade.

##### Caminho principal

1. Entrar como cliente A e confirmar os menus correspondentes.
2. Criar demanda fictícia com título, descrição, categoria e tag.
3. Recarregar e conferir dados salvos.
4. Consultar a demanda publicamente e registrar identificação do cenário.
5. Entrar como startup A, localizar a demanda e enviar uma proposta fictícia.
6. Repetir envio para a mesma demanda e verificar recusa de duplicidade.
7. Voltar ao cliente A, abrir propostas recebidas e aceitar a escolhida.
8. Confirmar que demanda passa a IN_PROGRESS e solução a ACCEPTED.
9. Entrar como startup A, iniciar e conferir IN_PROGRESS na solução.
10. Registrar entrega com texto fictício e conferir DELIVERED.
11. Voltar ao cliente A, atribuir nota válida e confirmar COMPLETED em demanda e solução.
12. Conferir estatísticas e resultados públicos conforme visibilidade.

##### Permissões e exceções

| Cenário | Ação | Resultado esperado |
|---|---|---|
| Outro proprietário | Cliente B tenta alterar demanda de A | Recusa sem alterar o registro |
| Outra startup | Startup B tenta iniciar ou entregar solução de A | Recusa |
| Investidor | Tenta publicar/propor/avaliar | Recusa pela API, além de ausência da ação na interface |
| Transição inválida | Entregar antes de iniciar | Recusa por conflito de estado |
| Nota inválida | Enviar 0, 6 ou valor não inteiro | Recusa |
| Nota repetida | Avaliar de novo a mesma solução | Recusa sem duplicação |
| Demanda privada | Consultar anonimamente | Sem acesso ao conteúdo privado |
| Demanda cancelada | Enviar nova proposta | Recusa |
| Duplo aceite | Duas solicitações simultâneas | Uma única solução selecionada |
| Sem CSRF | Escrita autenticada sem proteção válida | Recusa |

##### Publicação enriquecida

Enviar uma imagem válida; conferir preview, gravação e leitura. Repetir com limite excedido de quantidade/tamanho e tipo inválido em ambiente controlado. Remover imagem do próprio registro de teste e conferir o efeito. Tentar usar ID de imagem de outra demanda deve ser recusado. Não confundir limpeza de cache com exclusão de arquivo do servidor.

##### Sessão e offline

Recarregar com sessão ativa; sair e confirmar limpeza de estado privado; verificar respostas tardias sem restaurar dados da conta anterior. Testar modo sem conexão usando ferramentas adequadas: shell e feed público conforme regras, sem fila de escritas privadas. Registrar ambiente e versão do worker.

##### Evidência e encerramento

Para cada passo, registrar esperado, observado, situação, responsável e evidência sem segredos. Os resultados atuais estão no relatório de 17/11/2026. O fluxo foi executado por HTTP local; a jornada em navegador real e a versão publicada continuam pendentes. Uma rodada sem execução mantém a situação NÃO EXECUTADO; usar BLOQUEADO apenas quando uma tentativa ou pré-condição concreta impedir o teste.

##### Cenários complementares

O arquivo `cenarios_complementares_por_perfil.csv` adiciona 14 verificações ligadas às ações complementares dos perfis. São cenários planejados; não se somam às contagens de testes aprovados.

## Rastreabilidade e metadados

- [Catálogo de entregáveis do módulo](../../rastreabilidade/README.md#modulo-11)
- [Metadados históricos do módulo](../../metadados/README.md#modulo-11)

## Consolidação final

[Relatório V&V](../../entrega-parte-2/qualidade/relatorio-verificacao-validacao.md) · [Termo de homologação](../../entrega-parte-2/qualidade/termo-de-homologacao.md).
