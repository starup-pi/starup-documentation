---
document_id: "DOC-PI-05-STARUP-2E46908D264F"
title: "Módulo 05 — UX/UI e acessibilidade"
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

# Módulo 05 — UX/UI e acessibilidade

> **Leitura vigente (02/12/2026):** [Atualização consolidada](../../entrega-parte-2/atualizacao-vigente.md) · [Inspeção da main](../../entrega-parte-2/tecnica/inspecao-github.md). As informações históricas abaixo são preservadas; o ranking por regras e a simulação de contratação são os recursos verificados na main.

<!-- STARUP-PARTE-2-2026-12-02 -->
> **Atualização de 02/12/2026 — versão 2.0.** Consulte a [entrega consolidada](../../entrega-parte-2/README.md) e o [registro vigente](../../entrega-parte-2/atualizacao-vigente.md). Preservamos a análise histórica abaixo. Machine Learning e pagamentos são informados como implementados pela equipe; homologação específica não comprovada. Os valores de mercado vigentes constam em [TAM/SAM/SOM](../../entrega-parte-2/negocio/tam-sam-som.md).
<!-- /STARUP-PARTE-2-2026-12-02 -->

[← Índice mestre](../../README.md) · [Resultados vigentes](../../evidencias-publicas/README.md) · [Matriz acadêmica](../../academico/avaliacao.md)

> **Versão 2.0 — 01/12/2026.** Os estados históricos são preservados como procedência. O relatório de resultados vigentes prevalece para a rodada local atual. Os caminhos históricos entre crases identificam fontes sob guarda da equipe, não arquivos necessariamente publicados.

#### 05 — UX/UI e acessibilidade

> Fonte interna: `documentacao/edicao_2.0/05_UX_UI_e_Acessibilidade/README.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

| Controle | Valor |
|---|---|
| Identificador | DOC-05-001 |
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
| PWA | Aplicação web que pode ser instalada e oferecer recursos limitados sem conexão. |
| JSON | Formato de texto usado para organizar e trocar dados. |
| WCAG | Diretrizes usadas para avaliar a acessibilidade de conteúdo web. |

##### Leitura aprofundada

Explicação detalhada deste módulo (`DETALHAMENTO.md`): conceitos, funcionamento, exemplos, procedimentos e limites.

##### Objetivo e escopo

Apresentamos a organização da interface e os pontos de acessibilidade que precisamos avaliar.

Documentar a interface observada nos arquivos, sem presumir resultados de inspeção visual ou testes com usuários.

##### Inventário de experiência

`index.html`: estrutura semântica, páginas e diálogos. `app.js`: roteamento por hash, estado da conta, formulário de demanda, propostas, recomendações, ranking e perfis. `app.css`: componentes e regras responsivas. `privacy.html`: página de privacidade. `manifest.json`: instalação da PWA.

##### Interação e estados

Código contém carregamento, erro, estados vazios, modo offline, confirmação de ações e atualização explícita do worker. Rascunhos de demanda ficam na memória da aba. Logout remove estado privado e rascunhos. Imagens da galeria são limitadas a URLs esperadas.

##### Verificação necessária

Percorrer todos os caminhos com teclado, conferir foco dos diálogos e retorno ao acionador; testar leitor de tela, rótulos, avisos dinâmicos, zoom, contraste e tamanhos de toque em resoluções móveis. Definir versão e nível WCAG a adotar com fontes oficiais atuais antes da auditoria. Nenhuma conformidade foi certificada.

##### Personas e usabilidade — propostas

Cliente com necessidade concreta; startup com solução em validação; investidor interessado em histórico. São hipóteses de persona, não pesquisa realizada. Teste proposto: cada perfil completa sua tarefa principal sem intervenção; registrar tempo, erros e comentários, mediante consentimento. Protótipos, wireframes e pesquisa real ainda não foram incorporados ao acervo do projeto.

##### Fontes, evidências e dependências

Frontend: `index.html`, `app.css`, `app.js`, testes de feed e matchmaking. A estrutura visual de referência organiza os módulos de documentação; os protótipos do produto ainda precisam ser catalogados.

##### Riscos e pendências

Mantemos os pontos de validação deste módulo no controle de pendências. A revisão do código identifica as regras implementadas; a confirmação do funcionamento depende dos testes e das evidências do ambiente de entrega.

##### Histórico documental

| Versão | Data | Descrição |
|---|---|---|
| 1.0 | 29/10/2026 | Primeira edição da documentação do StarUP. |
| 2.0 | 17/11/2026 | Revisão de consistência e incorporação dos testes locais completos. |

Voltar ao índice mestre (`../README.md`)

##### Referência cadastrada

Professores e/ou protótipo (`REFERENCIA_FIGMA.md`).

#### 05 — UX UI e Acessibilidade: explicação detalhada

> Fonte interna: `documentacao/edicao_2.0/05_UX_UI_e_Acessibilidade/DETALHAMENTO.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.


> Atualização da edição 2.0: 255 testes backend em PostgreSQL e 30 testes frontend com adaptação de leitura CRLF/LF para Windows aprovados; 94 verificações HTTP locais aprovadas; restauração de 27 tabelas e uma imagem conferida. Site publicado, acessibilidade completa, carga/desempenho e push real não foram testados nesta rodada. A restauração cobre somente dados fictícios locais. Não há aceite formal. Resultados e limites (`../11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md`).

Equipe StarUP · Versão 2.0 · 17/11/2026 · Em revisão

Neste módulo, apresentamos os conceitos, as regras e os procedimentos que utilizamos no StarUP. Registramos os resultados disponíveis e as verificações necessárias para concluir a entrega.

##### Como a interface organiza a experiência

A interface do StarUP apresenta os caminhos conforme a situação da conta. Quem não entrou pode conhecer a plataforma e consultar conteúdos públicos. O cliente possui atalhos para suas demandas e propostas recebidas. A startup trabalha com oportunidades, propostas e entregas. O investidor consulta o ecossistema sem publicar nesses fluxos.

Navegação por hash significa que a parte depois de # indica a tela, como #vitrine. Isso permite mudar de seção sem abrir outro documento HTML em cada passo. A função de roteamento precisa manter coerentes o título, o conteúdo visível e as permissões da conta.

##### Estados que cada tela precisa explicar

| Estado | Exemplo no StarUP | Cuidados de texto e interação |
|---|---|---|
| Carregando | Consulta do ranking | Informar andamento sem permitir envios repetidos. |
| Vazio | Cliente sem demandas | Explicar como iniciar; não tratar como erro. |
| Erro | Falha de comunicação | Informar a falha e oferecer tentativa segura. |
| Sucesso | Demanda publicada | Confirmar gravação e mostrar o registro. |
| Sem permissão | Visitante tenta publicar | Orientar o acesso adequado sem expor dados privados. |
| Sem conexão | Feed salvo disponível | Avisar que os dados podem estar desatualizados. |

##### Formulário de demanda

O formulário reúne título, descrição, categoria, tags, imagens e visibilidade. A descrição deve explicar o problema, o resultado esperado e as limitações da necessidade. O contador de caracteres ajuda a entender o limite. Tags organizam descoberta; não substituem uma descrição compreensível.

A interface mantém um rascunho durante a navegação na mesma aba. Isso foi verificado com a demanda de teste. Não é correto prometer que o rascunho será preservado após fechar o navegador, sair da conta ou trocar de dispositivo. A documentação deve explicar esse limite para evitar perda de trabalho.

##### Acessibilidade em linguagem simples

Acessibilidade é permitir que pessoas com diferentes necessidades consigam utilizar a interface. Isso inclui operar sem mouse, reconhecer o foco, entender os rótulos, ampliar o conteúdo e usar tecnologias de leitura. Um HTML com elementos semânticos ajuda, mas não comprova sozinho que o uso real funciona.

O roteiro de verificação deve percorrer menu, formulários, diálogos, mensagens e ações. Conferir se o foco entra no diálogo, fica previsível e retorna ao controle anterior ao fechar. Mensagens de sucesso e erro precisam ser percebidas sem depender apenas de cor.

##### Avaliação visual e de uso

Testar em telas menores para conferir quebra de texto, rolagem e alcance dos botões. Avaliar zoom e contraste com ferramentas adequadas. Testes com participantes devem registrar tarefa, dificuldade e observação, sem inventar resultados de pesquisa. Não há avaliação completa de acessibilidade ou usabilidade concluída nesta documentação.

##### Melhoria de linguagem

Preferir “Sua demanda foi atualizada” a uma mensagem genérica de operação. Explicar o que significa uma nota e de onde ela vem. No matching, informar que impacto é estimado por entregas; o usuário não deve interpretar o score como dinheiro economizado ou certificação.

##### Referências e continuidade

Consultar o resumo do módulo (`README.md`), o glossário (`../00_Governanca_Documental/GLOSSARIO_SIMPLES.md`) e o índice geral (`../README.md`). As descrições técnicas consideram o backend no commit `e2093451db2893da1ceda861584b6fdc2cd0f3b3` e o frontend no commit `14855eb5719f78cb9c4e37f1fb28173b7f841e01`, conforme o catálogo de evidências. Contexto, propostas e procedimentos são diferenciados de execução comprovada.

#### REFERENCIA FIGMA

> Fonte interna: `documentacao/edicao_2.0/05_UX_UI_e_Acessibilidade/REFERENCIA_FIGMA.md`. Material de referência da documentação-base; estados e versões de execução são históricos. O quadro de resultados vigente no início deste documento prevalece.

##### Figma

Equipe StarUP

Protótipo StarUP (referência privada sob guarda da equipe).

Link registrado; conteúdo e correspondência com a implementação não foram analisados nesta atualização.

## Rastreabilidade e metadados

- [Catálogo de entregáveis do módulo](../../rastreabilidade/README.md#modulo-05)
- [Metadados históricos do módulo](../../metadados/README.md#modulo-05)
