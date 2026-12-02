---
document_id: "DOC-PI-05-STARUP-B14426184B19"
title: "7. Metadados documentais"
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

# 7. Metadados documentais

<!-- STARUP-PARTE-2-2026-12-02 -->
> **Atualização de 02/12/2026:** [Inventário de artefatos da Parte 2](../entrega-parte-2/inventario.md). O manifesto SHA-256 foi atualizado para os arquivos efetivamente preparados no Git, excluindo o próprio manifesto.
<!-- /STARUP-PARTE-2-2026-12-02 -->

[← Índice mestre](../README.md) · [Resultados vigentes](../evidencias-publicas/README.md) · [Matriz acadêmica](../academico/avaliacao.md)

> **Versão 2.0 — 01/12/2026.** Os estados históricos são preservados como procedência. O relatório de resultados vigentes prevalece para a rodada local atual. Os caminhos históricos entre crases identificam fontes sob guarda da equipe, não arquivos necessariamente publicados.

Os registros abaixo são a transcrição dos catálogos originais. Os identificadores, tamanho e SHA-256 caracterizam a versão de origem, não este Markdown, nem o código local alterado em 01/12. Campos de pendência registram referências históricas, não o estado vigente. Os hashes não são recalculados como se os arquivos locais do usuário tivessem sido recebidos.

### 7.1. Estrutura dos metadados

- **id**: Identificador estável calculado a partir do caminho
- **modulo**: Número do módulo, de 00 a 16
- **area**: Tema principal
- **titulo**: Nome apresentado no documento ou nome do arquivo
- **tipo**: Categoria do conteúdo
- **palavras_chave**: Termos usados para localizar o assunto
- **pendencias_relacionadas**: Identificadores GAP citados; citação não indica situação de conclusão
- **edicao_do_pacote**: Versão desta entrega, sem substituir versões de software ou rodadas de execução
- **arquivo**: Localização relativa à pasta principal
- **formato**: Tipo de arquivo
- **tamanho_bytes**: Tamanho do arquivo
- **sha256**: Código para conferir a integridade do conteúdo

<a id="modulo-00"></a>

### 7.2. Metadados — módulo 00 (31 registros)

| ID | Título / área / tipo | Palavras-chave / GAP | Versão / formato / bytes | Caminho original | SHA-256 |
|---|---|---|---|---|---|
| DOC-A3D4E8C3C2 | Auditoria documental atualizada — 29/10/2026 / Governança documental / Documento de apoio | índice;metadados;versão;pendências;GAP;aceite;fontes;controle / GAP-001;GAP-002;GAP-012 | 2.0 / MD / 1380 | 00_Governanca_Documental/auditoria.md | 5be06d864486da7063449bacd3eccb1a9b2c5a6ea40a3c280313a6dfd1cf7391 |
| DOC-B42B4B460A | baseline / Governança documental / Tabela ou cadastro | índice;metadados;versão;pendências;GAP;aceite;fontes;controle / Não identificadas neste arquivo | 2.0 / JSON / 1123 | 00_Governanca_Documental/baseline.json | f686bbd8e782eae570551fa5ba16d5633a818b274949c8b3251dc76dfe23b41e |
| DOC-C579AB5B31 | canal atendimento confirmado / Governança documental / Tabela ou cadastro | índice;metadados;versão;pendências;GAP;aceite;fontes;controle / Não identificadas neste arquivo | 2.0 / JSON / 578 | 00_Governanca_Documental/canal_atendimento_confirmado.json | b034b135b8b44809a93b007b5000b9b64a69d35a291c7dac6d4f708409d86e2d |
| DOC-E620A121B4 | catalogo entregaveis / Governança documental / Tabela ou cadastro | índice;metadados;versão;pendências;GAP;aceite;fontes;controle / Não identificadas neste arquivo | 2.0 / CSV / 87877 | 00_Governanca_Documental/catalogo_entregaveis.csv | 815a5853f51e4b947d47a3c4bc9d20d377caa0f5059d7131f9de3f4491316316 |
| DOC-F8FA053597 | catalogo evidencias / Governança documental / Tabela ou cadastro | índice;metadados;versão;pendências;GAP;aceite;fontes;controle / Não identificadas neste arquivo | 2.0 / CSV / 44517 | 00_Governanca_Documental/catalogo_evidencias.csv | 2b419db3ae00525f628b7bd18a3d37a6999c29a1d9783ded0c4698418870cb57 |
| DOC-1B190D7C95 | Controle de versão documental / Governança documental / Documento de apoio | índice;metadados;versão;pendências;GAP;aceite;fontes;controle / Não identificadas neste arquivo | 2.0 / MD / 1008 | 00_Governanca_Documental/CONTROLE_DE_VERSAO.md | 877fd38c76b3cd7781d94d12358d303b1749f0b4283598d310d270ff89f1a21c |
| DOC-A9F6D187F4 | dados academicos e referencias / Governança documental / Tabela ou cadastro | índice;metadados;versão;pendências;GAP;aceite;fontes;controle / Não identificadas neste arquivo | 2.0 / JSON / 285 | 00_Governanca_Documental/dados_academicos_e_referencias.json | e249160713d6ce4553f57e726dc7b750481bc0d0dcb6106b62fc86ab3a3e1845 |
| DOC-79B2D722F9 | Dados reais necessários para conclusão / Governança documental / Documento de apoio | índice;metadados;versão;pendências;GAP;aceite;fontes;controle / Não identificadas neste arquivo | 2.0 / MD / 1324 | 00_Governanca_Documental/DADOS_REAIS_PARA_CONCLUSAO.md | f81724133063278b2af55a3ec334791def74072ebf92c1da02c72e1c6fc5ee0f |
| DOC-46223655A2 | 00 — Governanca Documental: explicação detalhada / Governança documental / Detalhamento do módulo | índice;metadados;versão;pendências;GAP;aceite;fontes;controle / Não identificadas neste arquivo | 2.0 / MD / 4858 | 00_Governanca_Documental/DETALHAMENTO.md | 52aa29afb36ae20152c431dabbe69f3f37f810c71e3ff94b173b83502254a451 |
| DOC-E653D128C7 | Diagnóstico inicial — 29/10/2026 / Governança documental / Documento de apoio | índice;metadados;versão;pendências;GAP;aceite;fontes;controle / Não identificadas neste arquivo | 2.0 / MD / 2959 | 00_Governanca_Documental/diagnostico.md | 7d855c6e3b6875356f309f841ef89a7b6ffa687c58d1c43920a04126adfac068 |
| DOC-9056A5C091 | evidencia conferencia / Governança documental / Tabela ou cadastro | índice;metadados;versão;pendências;GAP;aceite;fontes;controle / Não identificadas neste arquivo | 2.0 / JSON / 786 | 00_Governanca_Documental/evidencia_conferencia.json | d7ba22a46acfc938868ba44345e88c6b012f6be3cafbb4d5f2386f7df844059f |
| DOC-EAC528E938 | Execução técnica e dependências reais / Governança documental / Documento de apoio | índice;metadados;versão;pendências;GAP;aceite;fontes;controle / Não identificadas neste arquivo | 2.0 / MD / 1532 | 00_Governanca_Documental/EXECUCAO_E_DEPENDENCIAS.md | 37256b4937b8be10cb29ff307d94d836720cc319cd5f244a8924a5ca9152b80e |
| DOC-FD35E51DE6 | fechamento 17 modulos / Governança documental / Tabela ou cadastro | índice;metadados;versão;pendências;GAP;aceite;fontes;controle / GAP-001;GAP-002;GAP-003;GAP-004;GAP-005;GAP-006;GAP-007;GAP-008;GAP-009;GAP-010;GAP-011 | 2.0 / CSV / 3253 | 00_Governanca_Documental/fechamento_17_modulos.csv | 6087ea54e205b94c69e302c4b84d45f6d5d34771847e3d4d22c54dd3fdc1b270 |
| DOC-99BC35F59E | Glossário técnico em linguagem simples / Governança documental / Documento de apoio | índice;metadados;versão;pendências;GAP;aceite;fontes;controle / Não identificadas neste arquivo | 2.0 / MD / 5857 | 00_Governanca_Documental/GLOSSARIO_SIMPLES.md | eafb33d428466e04a59dc1ec63dab5a8fa38fa7d14da223676bd39f068857be9 |
| DOC-687BE1F498 | baseline / Governança documental / Documento de apoio | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / JSON / 520 | 00_Governanca_Documental/historico/baseline.json | f9731127c30a1a8b6005d9063ffc120ba608d4774c18be1e9a5453c921ebd86c |
| DOC-FC79BFC7E5 | evidencia conferencia / Governança documental / Documento de apoio | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / JSON / 1257 | 00_Governanca_Documental/historico/evidencia_conferencia.json | 5a6753847e2270a5417cf5693351659e9fb8ad79da0e30b2427706050c8ce11e |
| DOC-2779D2F813 | resumo documentacao / Governança documental / Documento de apoio | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / JSON / 561 | 00_Governanca_Documental/historico/resumo_documentacao.json | 50279a10c64ca314e958185a277b850ccf89e5a7260117d303e46302933db633 |
| DOC-0B787E9308 | inconsistencias e alinhamentos / Governança documental / Tabela ou cadastro | índice;metadados;versão;pendências;GAP;aceite;fontes;controle / Não identificadas neste arquivo | 2.0 / CSV / 3767 | 00_Governanca_Documental/inconsistencias_e_alinhamentos.csv | 2871e2dba1f6b1a104102c73ee80b8414f23f0fce95dc7eac08081fd690c2dbb |
| DOC-2D72B07590 | Índice de metadados e localização / Governança documental / Documento de apoio | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / MD / 5827 | 00_Governanca_Documental/INDICE_DE_METADADOS.md | c67f0e0eebd2bc31c34025d7a4ef24f15388e7e46030c36fc4b6e3e12536a592 |
| DOC-EC27E2F423 | matriz revisao 17 modulos / Governança documental / Tabela ou cadastro | índice;metadados;versão;pendências;GAP;aceite;fontes;controle / Não identificadas neste arquivo | 2.0 / CSV / 2980 | 00_Governanca_Documental/matriz_revisao_17_modulos.csv | 26397ee509f99d5e709fb651733d208886f148469881d4d01cc5c393ad11d25a |
| DOC-E19A971C68 | Parecer de revisão documental / Governança documental / Documento de apoio | índice;metadados;versão;pendências;GAP;aceite;fontes;controle / Não identificadas neste arquivo | 2.0 / MD / 1202 | 00_Governanca_Documental/PARECER_REVISAO_DOCUMENTAL.md | 814cb5b47237b8466f3d4c461fbcbc44c0a1345738f433fc5ad2830785a572f0 |
| DOC-D8DE580911 | pendencias / Governança documental / Tabela ou cadastro | índice;metadados;versão;pendências;GAP;aceite;fontes;controle / GAP-001;GAP-002;GAP-003;GAP-004;GAP-005;GAP-006;GAP-007;GAP-008;GAP-009;GAP-010;GAP-011;GAP-012 | 2.0 / CSV / 6230 | 00_Governanca_Documental/pendencias.csv | 2c8c293ad7073b407ac743da4a60c601f531a17284957d90627cbdb29205a36c |
| DOC-6BEF126567 | StarUP — Plano de fechamento dos 17 módulos / Governança documental / Documento de apoio | índice;metadados;versão;pendências;GAP;aceite;fontes;controle / GAP-001;GAP-002;GAP-003;GAP-004;GAP-005;GAP-006;GAP-007;GAP-008;GAP-009;GAP-010;GAP-011 | 2.0 / MD / 2647 | 00_Governanca_Documental/PLANO_FECHAMENTO_17_MODULOS.md | ed00301cebe5110b2b1933ec1b38b9386694d36964752ce1469e94df6d2c565d |
| DOC-91F9D3408A | rastreabilidade / Governança documental / Tabela ou cadastro | índice;metadados;versão;pendências;GAP;aceite;fontes;controle / Não identificadas neste arquivo | 2.0 / CSV / 5036 | 00_Governanca_Documental/rastreabilidade.csv | f06dc98fb2af76b6024472fe8a12a76100c860dbd0585edbe66c7ce45494330b |
| DOC-422B0E2B8F | 00 — Governança documental / Governança documental / Resumo do módulo | índice;metadados;versão;pendências;GAP;aceite;fontes;controle / GAP-001;GAP-002 | 2.0 / MD / 6669 | 00_Governanca_Documental/README.md | 737021bb37da3042e2353d1d47cb7b1d34f7b5ca6095ba7662aa3b7f83a3916c |
| DOC-69EA506612 | Registro de decisões de escopo e organização / Governança documental / Documento de apoio | índice;metadados;versão;pendências;GAP;aceite;fontes;controle / Não identificadas neste arquivo | 2.0 / MD / 2274 | 00_Governanca_Documental/REGISTRO_ESCOPO_E_ORGANIZACAO.md | 252e05e7bc8ca1e071ce4afe2ea49e8ac978c8fc9019844ab65688e8eef3abfe |
| DOC-08513B2800 | Situação atual da entrega / Governança documental / Documento de apoio | índice;metadados;versão;pendências;GAP;aceite;fontes;controle / Não identificadas neste arquivo | 2.0 / MD / 3163 | 00_Governanca_Documental/SITUACAO_ATUAL_DA_ENTREGA.md | 57fbdc979387518d89bd88d378e0819be00887e230e4588a1ed34aeee229a004 |
| DOC-F3A267080B | [ID] — [Título] / Governança documental / Documento de apoio | índice;metadados;versão;pendências;GAP;aceite;fontes;controle / Não identificadas neste arquivo | 2.0 / MD / 706 | 00_Governanca_Documental/template_documento.md | ca5bf18a2384d4f59e0e67727e6e2592ef9704df9507f6e4090ea635a42f1b0e |
| DOC-D43B870BC5 | Validação de consistência e alinhamento / Governança documental / Documento de apoio | índice;metadados;versão;pendências;GAP;aceite;fontes;controle / GAP-012 | 2.0 / MD / 1516 | 00_Governanca_Documental/VALIDACAO_CONSISTENCIA.md | 8aed0e2a06d136ad21216f44a1a6e0a8821b34c98d97f2c500e30148c3f0d132 |
| DOC-BB9775737E | Validação de todas as pendências / Governança documental / Documento de apoio | índice;metadados;versão;pendências;GAP;aceite;fontes;controle / GAP-001;GAP-002;GAP-003;GAP-004;GAP-005;GAP-006;GAP-007;GAP-008;GAP-009;GAP-010;GAP-011;GAP-012 | 2.0 / MD / 4843 | 00_Governanca_Documental/VALIDACAO_DE_TODAS_AS_PENDENCIAS.md | 1bcea2c0e95b73fba584b1bee4ef1f6abe29052886d879d24db0a6cd8ab1c916 |
| DOC-09C1894D58 | validacao pendencias / Governança documental / Tabela ou cadastro | índice;metadados;versão;pendências;GAP;aceite;fontes;controle / GAP-001;GAP-002;GAP-003;GAP-004;GAP-005;GAP-006;GAP-007;GAP-008;GAP-009;GAP-010;GAP-011;GAP-012 | 2.0 / CSV / 7552 | 00_Governanca_Documental/validacao_pendencias.csv | 46366a7d9cf2ba55f047d50bfb0ce72d04e7cec8e7b2e8274b6002083563d7ca |

<a id="modulo-01"></a>

### 7.2. Metadados — módulo 01 (2 registros)

| ID | Título / área / tipo | Palavras-chave / GAP | Versão / formato / bytes | Caminho original | SHA-256 |
|---|---|---|---|---|---|
| DOC-7F4DB802BB | 01 — Visao e Estrategia de Negocio: explicação detalhada / Visão e estratégia de negócio / Detalhamento do módulo | problema;público;proposta de valor;negócio;receita;hipóteses / Não identificadas neste arquivo | 2.0 / MD / 5130 | 01_Visao_e_Estrategia_de_Negocio/DETALHAMENTO.md | b87f8e415f29731049fd23eb7c7deb8a89051e57b54ed936e797784658fc55a6 |
| DOC-BCAD837156 | 01 — Visão e estratégia de negócio / Visão e estratégia de negócio / Resumo do módulo | problema;público;proposta de valor;negócio;receita;hipóteses / Não identificadas neste arquivo | 2.0 / MD / 4239 | 01_Visao_e_Estrategia_de_Negocio/README.md | 6bb846b46631326f6c799e6cfd97ad1df912660e6ae049f6288ffb1d74ec40ec |

<a id="modulo-02"></a>

### 7.2. Metadados — módulo 02 (3 registros)

| ID | Título / área / tipo | Palavras-chave / GAP | Versão / formato / bytes | Caminho original | SHA-256 |
|---|---|---|---|---|---|
| DOC-975AEBF08F | 02 — Gestao do Projeto: explicação detalhada / Gestão do projeto / Detalhamento do módulo | equipe;responsabilidades;planejamento;cronograma;entregas / Não identificadas neste arquivo | 2.0 / MD / 5079 | 02_Gestao_do_Projeto/DETALHAMENTO.md | e70eb69c4543739b99a783e69e43c9035c49955aaee919181fb1e2f0358d240a |
| DOC-BB3EEE9327 | Organização do trabalho — proposta pronta para revisão / Gestão do projeto / Documento de apoio | equipe;responsabilidades;planejamento;cronograma;entregas / Não identificadas neste arquivo | 2.0 / MD / 2438 | 02_Gestao_do_Projeto/ORGANIZACAO_DO_TRABALHO.md | 4cfd82737aec99ca9fe4db1fe24a7f6bdc93a2e5dd0ffe2e49547f0b5e29e552 |
| DOC-869C007E8C | 02 — Gestão do projeto / Gestão do projeto / Resumo do módulo | equipe;responsabilidades;planejamento;cronograma;entregas / Não identificadas neste arquivo | 2.0 / MD / 4688 | 02_Gestao_do_Projeto/README.md | 2fca7095013fe801910573310f616b1a782ad2721c97b1d45d68cad1fc919c6d |

<a id="modulo-03"></a>

### 7.2. Metadados — módulo 03 (3 registros)

| ID | Título / área / tipo | Palavras-chave / GAP | Versão / formato / bytes | Caminho original | SHA-256 |
|---|---|---|---|---|---|
| DOC-9FF787566B | 03 — Engenharia de Requisitos: explicação detalhada / Engenharia de requisitos / Detalhamento do módulo | MVP;escopo;requisito;critério de aceite;funções / Não identificadas neste arquivo | 2.0 / MD / 4879 | 03_Engenharia_de_Requisitos/DETALHAMENTO.md | 6326aa9ce69adce95839b55d182eee0cc3b4a5a834b7b14cdaadbcdf73f61ff3 |
| DOC-6B9FE7A72E | Escopo técnico e critérios de aceite do MVP / Engenharia de requisitos / Documento de apoio | MVP;escopo;requisito;critério de aceite;funções / Não identificadas neste arquivo | 2.0 / MD / 3843 | 03_Engenharia_de_Requisitos/ESCOPO_E_ACEITE_DO_MVP.md | f3ac1ec7d06f332eac4a95dc67f77974c44abb9514e6d3e640eda2a2033ff5bb |
| DOC-74C27F6A67 | 03 — Engenharia de requisitos / Engenharia de requisitos / Resumo do módulo | MVP;escopo;requisito;critério de aceite;funções / Não identificadas neste arquivo | 2.0 / MD / 6957 | 03_Engenharia_de_Requisitos/README.md | bc444a16024f266abd5506a5420172f5c52e429b72bba6d73a0db76f2a125f1f |

<a id="modulo-04"></a>

### 7.2. Metadados — módulo 04 (3 registros)

| ID | Título / área / tipo | Palavras-chave / GAP | Versão / formato / bytes | Caminho original | SHA-256 |
|---|---|---|---|---|---|
| DOC-746998A128 | 04 — Processos de Negocio: explicação detalhada / Processos de negócio / Detalhamento do módulo | Cliente;Startup;Investidor;fluxo;proposta;entrega;avaliação / Não identificadas neste arquivo | 2.0 / MD / 4248 | 04_Processos_de_Negocio/DETALHAMENTO.md | b37e00bae0f3666e2c031fb3db7f19664179c574a2638a771148577daca1f42e |
| DOC-B334FFA805 | Fluxos completos por perfil e regras do StarUP / Processos de negócio / Documento de apoio | Cliente;Startup;Investidor;fluxo;proposta;entrega;avaliação / Não identificadas neste arquivo | 2.0 / MD / 8668 | 04_Processos_de_Negocio/FLUXOS_COMPLETOS_POR_PERFIL.md | 3374b1c8719b24b361f5de63d42576248be36e1307f9bfa6622cb3ad00bc35b0 |
| DOC-6F5B219D4C | 04 — Processos de negócio / Processos de negócio / Resumo do módulo | Cliente;Startup;Investidor;fluxo;proposta;entrega;avaliação / Não identificadas neste arquivo | 2.0 / MD / 3833 | 04_Processos_de_Negocio/README.md | 7b9ab0594fd54e6133546316f1ae9a71c9632ebc570c8bc965cbfc63a01441a1 |

<a id="modulo-05"></a>

### 7.2. Metadados — módulo 05 (3 registros)

| ID | Título / área / tipo | Palavras-chave / GAP | Versão / formato / bytes | Caminho original | SHA-256 |
|---|---|---|---|---|---|
| DOC-6D445CCCCD | 05 — UX UI e Acessibilidade: explicação detalhada / UX/UI e acessibilidade / Detalhamento do módulo | Figma;interface;teclado;contraste;leitor de tela;telas / Não identificadas neste arquivo | 2.0 / MD / 4570 | 05_UX_UI_e_Acessibilidade/DETALHAMENTO.md | 231bdd3b7126b67e29a5829f8607ef32f703cd03311dab14e294a3fcca8238a5 |
| DOC-5803CB5AD2 | 05 — UX/UI e acessibilidade / UX/UI e acessibilidade / Resumo do módulo | Figma;interface;teclado;contraste;leitor de tela;telas / Não identificadas neste arquivo | 2.0 / MD / 4223 | 05_UX_UI_e_Acessibilidade/README.md | 70f909a2b1582631ea0201fb0af24c5e10378b504fd61fd4f0ff56b11a3942d8 |
| DOC-76AF7EE0F8 | REFERENCIA FIGMA / UX/UI e acessibilidade / Documento de apoio | Figma;interface;teclado;contraste;leitor de tela;telas / Não identificadas neste arquivo | 2.0 / MD / 268 | 05_UX_UI_e_Acessibilidade/REFERENCIA_FIGMA.md | e3b800c676c488f71ca90ca865218013f3d6c81cc7aab9c5cbebad631129857a |

<a id="modulo-06"></a>

### 7.2. Metadados — módulo 06 (6 registros)

| ID | Título / área / tipo | Palavras-chave / GAP | Versão / formato / bytes | Caminho original | SHA-256 |
|---|---|---|---|---|---|
| DOC-E575D72250 | arquitetura / Modelagem de software / Diagrama editável | diagrama;modelo;sequência;estados;relacionamentos / Não identificadas neste arquivo | 2.0 / MMD / 262 | 06_Modelagem_de_Software/arquitetura.mmd | d6d02106eb104458caea4a7c989127c2de5ed95452f35ad7bcbd7d97a0ab0dc4 |
| DOC-FE3D13ACB1 | dados / Modelagem de software / Diagrama editável | diagrama;modelo;sequência;estados;relacionamentos / Não identificadas neste arquivo | 2.0 / MMD / 404 | 06_Modelagem_de_Software/dados.mmd | 232ac246e46821c30b236a9ebd61fdf76a892a4ef6160f4f80a9820d5152a58e |
| DOC-E958132725 | 06 — Modelagem de Software: explicação detalhada / Modelagem de software / Detalhamento do módulo | diagrama;modelo;sequência;estados;relacionamentos / Não identificadas neste arquivo | 2.0 / MD / 3985 | 06_Modelagem_de_Software/DETALHAMENTO.md | 7a5c001c8e33ad772119f1d35e0578143c952f1b994d872cfad45ea95841d069 |
| DOC-F0A2D93A73 | estados solucao / Modelagem de software / Diagrama editável | diagrama;modelo;sequência;estados;relacionamentos / Não identificadas neste arquivo | 2.0 / MMD / 362 | 06_Modelagem_de_Software/estados_solucao.mmd | 06ee704265e04d201e5335141acf5016303253bd5519b335c4afc82f5a04f064 |
| DOC-519C3E0927 | 06 — Modelagem de software / Modelagem de software / Resumo do módulo | diagrama;modelo;sequência;estados;relacionamentos / Não identificadas neste arquivo | 2.0 / MD / 3178 | 06_Modelagem_de_Software/README.md | 4c480c7cb54e42dcce5b602c13170237ddad3d1e0d6c9df6987de424e79e3cd7 |
| DOC-7FCE0C6F92 | sequencia aceite / Modelagem de software / Diagrama editável | diagrama;modelo;sequência;estados;relacionamentos / Não identificadas neste arquivo | 2.0 / MMD / 475 | 06_Modelagem_de_Software/sequencia_aceite.mmd | 9b402e9a2175fedf295968cf02c6322feef9064348a3d40cbd605b4882bb33b2 |

<a id="modulo-07"></a>

### 7.2. Metadados — módulo 07 (2 registros)

| ID | Título / área / tipo | Palavras-chave / GAP | Versão / formato / bytes | Caminho original | SHA-256 |
|---|---|---|---|---|---|
| DOC-DC5ADCD704 | 07 — Arquitetura de Software: explicação detalhada / Arquitetura de software / Detalhamento do módulo | camadas;Django;navegador;PostgreSQL;Redis;componentes / Não identificadas neste arquivo | 2.0 / MD / 4327 | 07_Arquitetura_de_Software/DETALHAMENTO.md | e7a2b36994c9c02f6b750ea4352277a3b55d1dba1b9d39ee25ac170daa520c27 |
| DOC-FC167A4418 | 07 — Arquitetura de software / Arquitetura de software / Resumo do módulo | camadas;Django;navegador;PostgreSQL;Redis;componentes / Não identificadas neste arquivo | 2.0 / MD / 6161 | 07_Arquitetura_de_Software/README.md | 81079614919d87900af484e35a2664288d2d1a5edd193c63444edcc3ad077c3d |

<a id="modulo-08"></a>

### 7.2. Metadados — módulo 08 (5 registros)

| ID | Título / área / tipo | Palavras-chave / GAP | Versão / formato / bytes | Caminho original | SHA-256 |
|---|---|---|---|---|---|
| DOC-4D373A4F39 | 08 — Banco de Dados e Engenharia de Dados: explicação detalhada / Banco de dados e engenharia de dados / Detalhamento do módulo | tabelas;campos;SQL;PostgreSQL;restrições;migrações;dicionário / Não identificadas neste arquivo | 2.0 / MD / 4342 | 08_Banco_de_Dados_e_Engenharia_de_Dados/DETALHAMENTO.md | 0a8cf9d5400cc81274dbc92d2caceeaa7e37ca35e2b8b476bab7a8ac37d1d07e |
| DOC-81F03E659A | dicionario campos / Banco de dados e engenharia de dados / Tabela ou cadastro | tabelas;campos;SQL;PostgreSQL;restrições;migrações;dicionário / Não identificadas neste arquivo | 2.0 / CSV / 16336 | 08_Banco_de_Dados_e_Engenharia_de_Dados/dicionario_campos.csv | c0d640bedbf3068b055fdee4ec8ce32119323fbffa3039df0ce0083a26d1ba4e |
| DOC-43B375C74C | StarUP — Dicionário de dados detalhado / Banco de dados e engenharia de dados / Documento de apoio | tabelas;campos;SQL;PostgreSQL;restrições;migrações;dicionário / Não identificadas neste arquivo | 2.0 / MD / 32218 | 08_Banco_de_Dados_e_Engenharia_de_Dados/DICIONARIO_DADOS_DETALHADO.md | f0b193a64110de27894a2a49fd6fff5b6553d6c63acbe61cfe5aabcdeb37548a |
| DOC-019B168306 | Migrações inventariadas / Banco de dados e engenharia de dados / Documento de apoio | tabelas;campos;SQL;PostgreSQL;restrições;migrações;dicionário / Não identificadas neste arquivo | 2.0 / MD / 1107 | 08_Banco_de_Dados_e_Engenharia_de_Dados/migracoes.md | a9b32106b52b0424dab4f4b8c2368bfd6aa581d8c58824b4e767e6dd5d79e696 |
| DOC-09175A0649 | 08 — Banco de dados e engenharia de dados / Banco de dados e engenharia de dados / Resumo do módulo | tabelas;campos;SQL;PostgreSQL;restrições;migrações;dicionário / Não identificadas neste arquivo | 2.0 / MD / 4797 | 08_Banco_de_Dados_e_Engenharia_de_Dados/README.md | 73e50070941d4df5e5cd52204414dbe1aff161749e10d35322129e71b153baea |

<a id="modulo-09"></a>

### 7.2. Metadados — módulo 09 (13 registros)

| ID | Título / área / tipo | Palavras-chave / GAP | Versão / formato / bytes | Caminho original | SHA-256 |
|---|---|---|---|---|---|
| DOC-848BE39DCA | StarUP — API detalhada em linguagem simples / Frontend, backend, APIs e integrações / Documento de apoio | API;OpenAPI;rota;contrato;autenticação;dependências;integração / Não identificadas neste arquivo | 2.0 / MD / 40317 | 09_Frontend_Backend_APIs_e_Integracoes/API_DETALHADA.md | 5b0b28df07aba22fc6035ad44aed16faaff4184a8082d4f01ddef41e3d8dea9c |
| DOC-E7F5D09CCB | API — contrato de referência / Frontend, backend, APIs e integrações / Documento de apoio | API;OpenAPI;rota;contrato;autenticação;dependências;integração / Não identificadas neste arquivo | 2.0 / MD / 3900 | 09_Frontend_Backend_APIs_e_Integracoes/catalogo_api.md | 881fa8d989e8160d7f6c37abc61d66c7ee536c7e908fc7eecb1bf9afe35d8829 |
| DOC-F3EEF980E8 | correcao contrato api / Frontend, backend, APIs e integrações / Correção pronta para revisão | API;OpenAPI;rota;contrato;autenticação;dependências;integração / Não identificadas neste arquivo | 2.0 / PATCH / 4014 | 09_Frontend_Backend_APIs_e_Integracoes/correcao_contrato_api.patch | 5df34cb7e63124c83538c29a1220ad0d477ca203c7340e57e399b811b4f4b625 |
| DOC-AF4810B071 | Correção local do contrato / Frontend, backend, APIs e integrações / Documento de apoio | API;OpenAPI;rota;contrato;autenticação;dependências;integração / Não identificadas neste arquivo | 2.0 / MD / 1507 | 09_Frontend_Backend_APIs_e_Integracoes/CORRECAO_CONTRATO_LOCAL.md | d54453d07f1fb86146a6c9ce4bb21a4b8509bf595a43107d35dce2cd727763a7 |
| DOC-FFB67A746D | corrigido pyproject / Frontend, backend, APIs e integrações / Contrato ou configuração técnica | API;OpenAPI;rota;contrato;autenticação;dependências;integração / Não identificadas neste arquivo | 2.0 / TOML / 1192 | 09_Frontend_Backend_APIs_e_Integracoes/corrigido_pyproject.toml | 499a402837f04513ae901ef4d67fcde48ca4283d114651f99e6b795510a74f4a |
| DOC-984F56B2A0 | corrigido requirements / Frontend, backend, APIs e integrações / Contrato ou configuração técnica | API;OpenAPI;rota;contrato;autenticação;dependências;integração / Não identificadas neste arquivo | 2.0 / LOCK / 3402 | 09_Frontend_Backend_APIs_e_Integracoes/corrigido_requirements.lock | 20d0bfa1e551e8837351bcb788c269c31f742e90bdb87ccc17281ca6c0c6e546 |
| DOC-BAB720A1E6 | corrigido uv / Frontend, backend, APIs e integrações / Contrato ou configuração técnica | API;OpenAPI;rota;contrato;autenticação;dependências;integração / Não identificadas neste arquivo | 2.0 / LOCK / 438435 | 09_Frontend_Backend_APIs_e_Integracoes/corrigido_uv.lock | a3c185aa257448e69a9bc7bb92064d3c97ace25cfe75893ff6e3bc3d43380ca7 |
| DOC-4F998AEA3C | dependencias declaradas / Frontend, backend, APIs e integrações / Contrato ou configuração técnica | API;OpenAPI;rota;contrato;autenticação;dependências;integração / Não identificadas neste arquivo | 2.0 / TOML / 1185 | 09_Frontend_Backend_APIs_e_Integracoes/dependencias_declaradas.toml | 3f054caafe8326fb4cd9227baf3a88c78c0cda9f9973be005b42d2a860066abd |
| DOC-FDB3EA5CC1 | dependencias lock baseline / Frontend, backend, APIs e integrações / Documento de apoio | API;OpenAPI;rota;contrato;autenticação;dependências;integração / Não identificadas neste arquivo | 2.0 / TXT / 1148 | 09_Frontend_Backend_APIs_e_Integracoes/dependencias_lock_baseline.txt | b6973bfa49045a1f06a7d54d63c36b966ea23b91a2302c9e1b11e0d3c3be86ce |
| DOC-71B59A408A | 09 — Frontend Backend APIs e Integracoes: explicação detalhada / Frontend, backend, APIs e integrações / Detalhamento do módulo | API;OpenAPI;rota;contrato;autenticação;dependências;integração / Não identificadas neste arquivo | 2.0 / MD / 5245 | 09_Frontend_Backend_APIs_e_Integracoes/DETALHAMENTO.md | c18f0c5678a0ec1f51bcbde3ca35ed246dfc61a9290ed7aac4f9df0d387898f1 |
| DOC-60883D24EB | openapi baseline / Frontend, backend, APIs e integrações / Contrato ou configuração técnica | API;OpenAPI;rota;contrato;autenticação;dependências;integração / Não identificadas neste arquivo | 2.0 / YAML / 41145 | 09_Frontend_Backend_APIs_e_Integracoes/openapi_baseline.yaml | 61535e35555300a5a6076ac4941b767dc9420768350ab7072246c972ca839e2e |
| DOC-C69BCA45EC | openapi corrigido local / Frontend, backend, APIs e integrações / Contrato ou configuração técnica | API;OpenAPI;rota;contrato;autenticação;dependências;integração / Não identificadas neste arquivo | 2.0 / YAML / 41067 | 09_Frontend_Backend_APIs_e_Integracoes/openapi_corrigido_local.yaml | 8a8a4e14d621a4d59f52501e50f8b1409c84de92360cc45481af422e93b54fe6 |
| DOC-81C3829345 | 09 — Frontend, backend, APIs e integrações / Frontend, backend, APIs e integrações / Resumo do módulo | API;OpenAPI;rota;contrato;autenticação;dependências;integração / GAP-001;GAP-002 | 2.0 / MD / 6564 | 09_Frontend_Backend_APIs_e_Integracoes/README.md | 42fdafeef80fc84551d27d3ba40a7ccf86a6ace818ca66a7e6bf5d9651b6a8d6 |

<a id="modulo-10"></a>

### 7.2. Metadados — módulo 10 (3 registros)

| ID | Título / área / tipo | Palavras-chave / GAP | Versão / formato / bytes | Caminho original | SHA-256 |
|---|---|---|---|---|---|
| DOC-34D0CB98C8 | 10 — Seguranca Privacidade e LGPD: explicação detalhada / Segurança, privacidade e LGPD / Detalhamento do módulo | dados pessoais;LGPD;retenção;CSRF;cookies;canal de atendimento / Não identificadas neste arquivo | 2.0 / MD / 5421 | 10_Seguranca_Privacidade_e_LGPD/DETALHAMENTO.md | b0285645580fdbaa41a3b92e5d0d1c3b373a5d608483b4082a1b53e971d28503 |
| DOC-3EDCF8B41B | Inventário técnico de dados e controles / Segurança, privacidade e LGPD / Documento de apoio | dados pessoais;LGPD;retenção;CSRF;cookies;canal de atendimento / Não identificadas neste arquivo | 2.0 / MD / 2299 | 10_Seguranca_Privacidade_e_LGPD/INVENTARIO_DE_DADOS_E_CONTROLES.md | 38bcb52eeaff92dbbf1b7933e9c8cbdd718d1ac9a0090e6dc846e3065221de6e |
| DOC-861F965678 | 10 — Segurança, privacidade e LGPD / Segurança, privacidade e LGPD / Resumo do módulo | dados pessoais;LGPD;retenção;CSRF;cookies;canal de atendimento / Não identificadas neste arquivo | 2.0 / MD / 5975 | 10_Seguranca_Privacidade_e_LGPD/README.md | 4461d7a2d1229466082dde641fee1943f69050c351d22873b8d3f2cb5735373f |

<a id="modulo-11"></a>

### 7.2. Metadados — módulo 11 (75 registros)

| ID | Título / área / tipo | Palavras-chave / GAP | Versão / formato / bytes | Caminho original | SHA-256 |
|---|---|---|---|---|---|
| DOC-DBF47EABF7 | casos homologacao / Qualidade, testes e homologação / Tabela ou cadastro | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / CSV / 7316 | 11_Qualidade_Testes_Validacao_e_Homologacao/casos_homologacao.csv | 2f047210942310332f0f9525d1524daf72c03200e808eec95458a1072e9e0fa6 |
| DOC-E764BC48D5 | cenarios complementares por perfil / Qualidade, testes e homologação / Tabela ou cadastro | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / CSV / 3585 | 11_Qualidade_Testes_Validacao_e_Homologacao/cenarios_complementares_por_perfil.csv | a5b176316b8d7b24d093fdc679612cb3afb6121db574f6ea7f7a461671cb42f1 |
| DOC-A31C878FC6 | 11 — Qualidade Testes Validacao e Homologacao: explicação detalhada / Qualidade, testes e homologação / Detalhamento do módulo | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / MD / 4465 | 11_Qualidade_Testes_Validacao_e_Homologacao/DETALHAMENTO.md | c57a3e1d9f1052b4010f30b3c68dc09a08ed556b04f2372b325d78c2a4b60215 |
| DOC-A4DC195D98 | evidencia testes frontend / Qualidade, testes e homologação / Documento de apoio | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / TXT / 2589 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencia_testes_frontend.txt | 56ceb9ca0afff24c162ad5952c2a86d67299d31ad60caf15d27311e8717e71b9 |
| DOC-E323483D98 | bloqueio postgresql / Qualidade, testes e homologação / Evidência técnica | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / TXT / 20738 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_10_29/bloqueio_postgresql.txt | 5f337937cb521faa82bd1c72572577e939331fdaaad0525e6d417347493dfc3d |
| DOC-0FAB634A8F | http publico / Qualidade, testes e homologação / Evidência técnica | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / JSON / 9781 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_10_29/http_publico.json | 2b364012c4c813e85d96fb6f2abfcb15258abdda1a695a6d57538796a54408e9 |
| DOC-CDD6AEBDA8 | inventario testes backend / Qualidade, testes e homologação / Evidência técnica | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / TXT / 19835 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_10_29/inventario_testes_backend.txt | 0a4dba5a6e75824e95875271e35adb21d354e6b7958de3cf9ddf4445b89e48bd |
| DOC-933C7DC7DC | testes backend sem banco / Qualidade, testes e homologação / Evidência técnica | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / TXT / 115 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_10_29/testes_backend_sem_banco.txt | 266d1f4bcc0db9e2a33f8d58d4c4978760bea84e67539d624f06cedce0b2f59a |
| DOC-2CB4837540 | testes backend sem banco / Qualidade, testes e homologação / Evidência técnica | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / XML / 2505 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_10_29/testes_backend_sem_banco.xml | ccb6d8ce9b44c0c3a268b713764229215ebd2a69e503fc9f7ea13df8f7c966d3 |
| DOC-0A684463BA | testes frontend / Qualidade, testes e homologação / Evidência técnica | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / TXT / 2592 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_10_29/testes_frontend.txt | 1003859e90cdbec0cad161a7ae99b9fdcb61c9ca022ee846befedabaeea593a4 |
| DOC-C5220D73BF | backend-testes / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / TXT / 2239 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/backend-testes.txt | c2f46d9cb4718f017014b6b6f58ae540a8a6ca542021355755af32b4f0ef955d |
| DOC-6BD418FFE7 | backend / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / XML / 30299 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/backend.xml | 035056b15b68259faf82dfdd31bfaf91aae210cb07befc7671570e7903ac3f0f |
| DOC-F1B1D792E7 | backup-pg-dump / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / TXT / 0 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/backup-pg-dump.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| DOC-7D42A39596 | black / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / TXT / 59 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/black.txt | 35fe49135aec05f7c204dae9f2ea50c36eb1e8ee6f545ba1634870699e0bb12d |
| DOC-65C42F489D | createdb / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / TXT / 0 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/createdb.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| DOC-380DB1DC42 | django-check / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / TXT / 49 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/django-check.txt | f87ceb15410bde28ff826ce26228e0576558258fa64d145847921a593a61ee63 |
| DOC-FE122FCA20 | fluxo-http / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / JSON / 12411 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/fluxo-http.json | 92982af24281551ea535e8fb805515b6c354a7088eaff80fd895efb73752ee5b |
| DOC-2658587E98 | fluxo-http / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / TXT / 12413 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/fluxo-http.txt | b5d930f5f55e56c5648b6a31edb9825a10d18fa0b8b63e84c1ac4ceccddf2b6a |
| DOC-334C51CE07 | frontend-original-windows / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / TXT / 19927 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/frontend-original-windows.txt | a08143403622664beba6f49a2ff38b656f8840de29acb6892666f8b8d310f617 |
| DOC-EA429C1AA8 | frontend-resultado / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / JSON / 272 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/frontend-resultado.json | b9d7725e66f440ee0eacfc1c598b6d98fd75516e1d29d790540a23b708e826df |
| DOC-7450C7281A | frontend-sintaxe-app / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / TXT / 0 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/frontend-sintaxe-app.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| DOC-7552478999 | frontend-sintaxe-worker / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / TXT / 0 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/frontend-sintaxe-worker.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| DOC-7A68CD79C6 | frontend-testes / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / TXT / 2569 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/frontend-testes.txt | 01489b29503abb452fd16e396e5f594bc2b95867b2f9e14b82c7e4c1af813412 |
| DOC-5873FC13B7 | migracoes-aplicadas / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / TXT / 1720 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/migracoes-aplicadas.txt | 74dc99c7e80a167a2abc1d92b81072425d04bab4db67d56ef6282cb3f1df8df2 |
| DOC-0C4B927121 | migrations-check / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / TXT / 21 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/migrations-check.txt | 93e6e2d5be3c054add80c0f19101608803f7ca8a7df1fa41f76bbb9a1f570f4a |
| DOC-871E618667 | openapi-check / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / TXT / 0 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/openapi-check.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| DOC-EDD0435000 | openapi-gerado / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / YAML / 41145 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/openapi-gerado.yaml | 61535e35555300a5a6076ac4941b767dc9420768350ab7072246c972ca839e2e |
| DOC-3BCB78A470 | pip-check / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / TXT / 31 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/pip-check.txt | 672aec65a45bed50e70229c70934a7eebf0462595c459b83023027645d57cccf |
| DOC-84C08CB065 | pip-freeze / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / TXT / 1262 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/pip-freeze.txt | 6a44a608caf854b91a7780b2ab90e623a744221b6c46d13bf4f9a2de54ea4e66 |
| DOC-D54E3FE9C8 | Evidências de execução local — 17/11/2026 / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / MD / 845 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/README.md | 79765dd9f428501e3d84d7ddb91c351d48b0af4bb9ba4d228a17b396836dd42d |
| DOC-F37D30E94A | restauracao-resultado / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / JSON / 4355 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/restauracao-resultado.json | 1d6a2c3ac5275d7e80ad7c85c8a8f061de5b9bcf56718489b54d557f8f517bc6 |
| DOC-2D5BDD4AF6 | restauracao / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / TXT / 352 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/restauracao.txt | f35ee6988ea011c3d0e60923fc930ac109d102e76dc993e2eec480f18cb24fd2 |
| DOC-DF6D5FDE78 | restore-createdb / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / TXT / 0 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/restore-createdb.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| DOC-CB2691A358 | restore-pg-restore / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / TXT / 0 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/restore-pg-restore.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| DOC-70DC78F395 | resultado-rodada / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / JSON / 196 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/resultado-rodada.json | 3af114d2a4e5e74544ff4eb2d291a821f9e2b341a36245cc86c3b5b31f056fd0 |
| DOC-70E5362E37 | ruff / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / TXT / 20 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/ruff.txt | a4443afdcfb6d7363adb285762515ccf7cf50473b1a05c20c1a50f6bed4d26b0 |
| DOC-755D07F41F | servidor-http / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / TXT / 6701 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/servidor-http.txt | 9ffd753969e148535a2bd9cb57370102fbac3945011edc82747f492b554739cc |
| DOC-7F9C297705 | verificacoes-resultado / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / JSON / 181 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/verificacoes-resultado.json | d28e05d5e16d64283977f2a344d94ab2d0acbea97dc79b614daea484a926f7be |
| DOC-84D9791BF2 | verificacoes / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / TXT / 322 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/verificacoes.txt | 160a94b77d9057a12557ca5460ee2d878bfc1e56870dc3cf64b7968aae1fbed2 |
| DOC-F79328D81A | versoes / Qualidade, testes e homologação / Evidência de execução | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / JSON / 347 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_2026_11_17/versoes.json | 72e5fc3dff8864b62efc8e429fe770561d092e51caf7fe08b4cd4aa365275593 |
| DOC-81D2878590 | backend sem banco / Qualidade, testes e homologação / Evidência técnica | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / TXT / 115 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_correcao_contrato/backend_sem_banco.txt | 11b7b30f519fa2d8757884492b52446e2ab267d089b6a0f15415edf24745d2a6 |
| DOC-AC2BD0ACF9 | backend sem banco / Qualidade, testes e homologação / Evidência técnica | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / XML / 2740 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_correcao_contrato/backend_sem_banco.xml | 66a49577e505239dc9b3207a9a41ba7270e16c6fe133c135723bd4448a2555fa |
| DOC-0E20F1D027 | bloqueio postgresql / Qualidade, testes e homologação / Evidência técnica | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / TXT / 428 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_correcao_contrato/bloqueio_postgresql.txt | 463954f19a42a6a1e2d5f7823abb29a3161b2e4f2afccd7be0fa4afd5c93213a |
| DOC-AB77CFE947 | situacao execucao / Qualidade, testes e homologação / Evidência técnica | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / JSON / 598 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_correcao_contrato/situacao_execucao.json | 265a6a273583127edab5ae13a287612de534018573f06df73d6bbaf621044c78 |
| DOC-79D6A5BF4A | verificacoes estaticas / Qualidade, testes e homologação / Evidência técnica | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / TXT / 217 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_correcao_contrato/verificacoes_estaticas.txt | a28d91dfb9d582c4fa504e5ea5394f88f72bfd6a2bdbfeafea3f03ae694da3cb |
| DOC-400B6E8329 | backend sem banco / Qualidade, testes e homologação / Evidência técnica | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / XML / 2740 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_execucao_0_4_2/backend_sem_banco.xml | 0d6ba9ae5d39de0455ea5dbf488c12179631304e574e874cd221f7a7da9b5837 |
| DOC-51233E78DB | black / Qualidade, testes e homologação / Evidência técnica | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / TXT / 69 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_execucao_0_4_2/black.txt | 1f3a8eddc0a7fce9eb20ab08c25515d20afb7987019c1d4545a432441cda1c78 |
| DOC-FAB57B4D70 | checks / Qualidade, testes e homologação / Evidência técnica | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / JSON / 369 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_execucao_0_4_2/checks.json | a1858c8a447fbb5e12d4f21b5fd1ea96f6a13924035a95c4b7f4389ab516b56e |
| DOC-E5E30F8370 | dependencias audit / Qualidade, testes e homologação / Evidência técnica | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / JSON / 48214 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_execucao_0_4_2/dependencias_audit.json | b2f59dac5b028a83980ce6e01ac122716741fc770fc68669ed08d220f7a20c0e |
| DOC-A7B2937114 | dependencias audit corrigido / Qualidade, testes e homologação / Evidência técnica | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / JSON / 3350 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_execucao_0_4_2/dependencias_audit_corrigido.json | 7ea48f15ebdec1f6d8b41c2531d2d68db324c3d03b46584336c0d82dd3796286 |
| DOC-10A43BA85A | diagnostico login simulado / Qualidade, testes e homologação / Evidência técnica | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / TXT / 208 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_execucao_0_4_2/diagnostico_login_simulado.txt | 336e5645373726930ab29bae84227e699cd25852e6161363a78d806ae943f872 |
| DOC-7EDA276376 | django deploy configuracao local / Qualidade, testes e homologação / Evidência técnica | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / TXT / 267 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_execucao_0_4_2/django_deploy_configuracao_local.txt | 96bb85dfd93b3cb26dd913d35a647f80fae62e22337e145056c2b548f80b5028 |
| DOC-E01B2A291D | openapi / Qualidade, testes e homologação / Evidência técnica | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / YAML / 41067 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_execucao_0_4_2/openapi.yaml | 8a8a4e14d621a4d59f52501e50f8b1409c84de92360cc45481af422e93b54fe6 |
| DOC-7D9A8A4696 | resultado / Qualidade, testes e homologação / Evidência técnica | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / JSON / 633 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_execucao_0_4_2/resultado.json | 0c58bf649e7641ed3ff1cb1a61b4d69cde161eae2f041b56b5dc50ed47b5f532 |
| DOC-BCEFDC491B | ruff / Qualidade, testes e homologação / Evidência técnica | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / TXT / 32 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_execucao_0_4_2/ruff.txt | e4712fee68731e9c783fbaf7179c8c99a37038b9a3801337b2a29a8af3520aef |
| DOC-9895F57BB0 | schema / Qualidade, testes e homologação / Evidência técnica | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / TXT / 13 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_execucao_0_4_2/schema.txt | 9fa3b6ead7afc298499f30c5b70014c78b6686a8269611537606fa5a7c02b6a2 |
| DOC-519CA3511E | uv lock / Qualidade, testes e homologação / Evidência técnica | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / TXT / 156 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_execucao_0_4_2/uv_lock.txt | e749a248a093c32501a21be90484d04bfd8f1091b849da278fe2654a7259bf56 |
| DOC-B77F4660A9 | backend sem banco / Qualidade, testes e homologação / Evidência técnica | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / TXT / 115 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_revisao_tecnica/backend_sem_banco.txt | 7a71c8f463ac9b6903dad10fb44d3c70dd6018ebce27f14b7f70a3d6b189f407 |
| DOC-D186093A29 | backend sem banco / Qualidade, testes e homologação / Evidência técnica | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / XML / 2505 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_revisao_tecnica/backend_sem_banco.xml | 1a367717071894a0358092abd4e126c58a112cec5e74f3a95ff7fe1246eafc88 |
| DOC-28D1CE1769 | confronto tecnico / Qualidade, testes e homologação / Evidência técnica | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / JSON / 712 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_revisao_tecnica/confronto_tecnico.json | ca00ba231abb6e6af204f5c261c5cc1e6bce9da0254d0d59863a79a9b2bd64b6 |
| DOC-C4C350C5B6 | django check / Qualidade, testes e homologação / Evidência técnica | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / TXT / 48 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_revisao_tecnica/django_check.txt | 1e3e63f221bde88816c4a4ef7367691607b20cc1d194028a02ec9ae0586cf9b1 |
| DOC-19489882E5 | frontend / Qualidade, testes e homologação / Evidência técnica | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / TXT / 2590 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_revisao_tecnica/frontend.txt | e8a8512a44753c317c2dbcca156afeff55711e918f777fad5d97425ae5850b28 |
| DOC-66B7310340 | openapi / Qualidade, testes e homologação / Evidência técnica | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / TXT / 0 | 11_Qualidade_Testes_Validacao_e_Homologacao/evidencias_revisao_tecnica/openapi.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| DOC-BCB903BA2A | matriz cliente autenticado 2026 10 29 / Qualidade, testes e homologação / Tabela ou cadastro | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / CSV / 2258 | 11_Qualidade_Testes_Validacao_e_Homologacao/matriz_cliente_autenticado_2026_10_29.csv | 56db20d020e99d460376cff7a59c688e50f9fefcc350803f2ee815486b7a1272 |
| DOC-1D815DA293 | matriz testes publicados 2026 10 29 / Qualidade, testes e homologação / Tabela ou cadastro | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / CSV / 2811 | 11_Qualidade_Testes_Validacao_e_Homologacao/matriz_testes_publicados_2026_10_29.csv | 8b7c41049cb595c95472ef158bf5a990bafe0f45dc0d09a4b46e09151dca6b9a |
| DOC-1B3C382AAA | matriz validacao 2026 11 17 / Qualidade, testes e homologação / Documento de apoio | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / CSV / 872 | 11_Qualidade_Testes_Validacao_e_Homologacao/matriz_validacao_2026_11_17.csv | 40fcf74a38cd91e385c32c88b76ef43830079a83d8640d7ad070ca87324804bb |
| DOC-607DE22B23 | Parecer de revisão técnica dos testes e evidências / Qualidade, testes e homologação / Documento de apoio | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / MD / 3989 | 11_Qualidade_Testes_Validacao_e_Homologacao/PARECER_REVISAO_TECNICA.md | b363c1054147072521a361add24a8481b880940977ad92e3fcfb0d1d27c0cd5a |
| DOC-191112C607 | 11 — Qualidade, testes, validação e homologação / Qualidade, testes e homologação / Resumo do módulo | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / GAP-001;GAP-002 | 2.0 / MD / 3008 | 11_Qualidade_Testes_Validacao_e_Homologacao/README.md | 8fcfcb4f03485d98451183290b734e01ebfd0bd4ef147ff9ac37a1ccf5b7051d |
| DOC-39B02E7ECF | Registro de aceite dos resultados — minuta para decisão real / Qualidade, testes e homologação / Documento de apoio | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / MD / 1224 | 11_Qualidade_Testes_Validacao_e_Homologacao/REGISTRO_DE_ACEITE_DOS_RESULTADOS.md | b0bc3c33641990adb8abd8fb6616f996c0774f433db3686498887d48bcca2edd |
| DOC-DEA02F66C6 | StarUP — Verificação autenticada do perfil Cliente / Qualidade, testes e homologação / Documento de apoio | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / GAP-001;GAP-002 | 2.0 / MD / 3037 | 11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_CLIENTE_AUTENTICADO_2026_10_29.md | f9882b44aa98e4f63e144547a80b9649df99908c66df1e8d526d02dd3edb51e8 |
| DOC-DAD06F8D88 | Execução das quatro ações — correção de contrato e limites restantes / Qualidade, testes e homologação / Documento de apoio | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / MD / 3333 | 11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_CORRECAO_CONTRATO.md | 469bcd5f2060fe0d63dc51e51c7b7d16b428bef1fcddf49fbc7bc88a813b9f75 |
| DOC-AD9F4C9045 | Execução das pendências / Qualidade, testes e homologação / Documento de apoio | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / GAP-001;GAP-002;GAP-003;GAP-004;GAP-005;GAP-006;GAP-007;GAP-008;GAP-009;GAP-010;GAP-011;GAP-012 | 2.0 / MD / 7199 | 11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_DEPENDENCIAS_E_TESTES.md | 571b4fe11024d666c21e62b96ccab405675458e96c392d2747962f27dd603c57 |
| DOC-55E97D390A | Relatório de testes locais — StarUP, edição documental 2.0 / Qualidade, testes e homologação / Documento de apoio | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / MD / 8871 | 11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_LOCAIS_2026_11_17.md | 429385f79fa6943f74819ca3e76b14fd0185a316e33c7cd3f1e90606cc0c0d8d |
| DOC-80E9533890 | StarUP — Relatório de testes da plataforma publicada / Qualidade, testes e homologação / Documento de apoio | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / GAP-001;GAP-002;GAP-003 | 2.0 / MD / 5254 | 11_Qualidade_Testes_Validacao_e_Homologacao/RELATORIO_TESTES_PUBLICADOS_2026_10_29.md | d0ce3c0d927c724f36a7b92d71e18b4424ccc21102c70ed3bd34c864aba6d5ca |
| DOC-04A7B55313 | Roteiro integrado de testes do StarUP / Qualidade, testes e homologação / Documento de apoio | teste;evidência;resultado;PostgreSQL;permissões;homologação;aceite / Não identificadas neste arquivo | 2.0 / MD / 3538 | 11_Qualidade_Testes_Validacao_e_Homologacao/ROTEIRO_INTEGRADO_DE_TESTES.md | 3c0f8b66b95e86cebd830dac9ae10c14694a4dcdb62be1bdbd86c6ff3b864426 |

<a id="modulo-12"></a>

### 7.2. Metadados — módulo 12 (7 registros)

| ID | Título / área / tipo | Palavras-chave / GAP | Versão / formato / bytes | Caminho original | SHA-256 |
|---|---|---|---|---|---|
| DOC-D2F8CFD20D | correcoes e testes / DevOps, infraestrutura e configurações / Correção pronta para revisão | hospedagem;publicação;backup;restauração;Docker;CI;workflow / Não identificadas neste arquivo | 2.0 / PATCH / 90391 | 12_DevOps_Infraestrutura_e_Configuracoes/correcoes_e_testes.patch | 302c40235d4df559764d1a23796ee996ec8519f4d7bacd220703d829cde45108 |
| DOC-E5AA29B093 | 12 — DevOps Infraestrutura e Configuracoes: explicação detalhada / DevOps, infraestrutura e configurações / Detalhamento do módulo | hospedagem;publicação;backup;restauração;Docker;CI;workflow / Não identificadas neste arquivo | 2.0 / MD / 4591 | 12_DevOps_Infraestrutura_e_Configuracoes/DETALHAMENTO.md | 1f38656285936bc74ed31b1a0c5a746a49e14b5f6329d78de6bbc65c2acdeffa |
| DOC-DB8836954D | Procedimento de backup e restauração — pronto para execução autorizada / DevOps, infraestrutura e configurações / Documento de apoio | hospedagem;publicação;backup;restauração;Docker;CI;workflow / Não identificadas neste arquivo | 2.0 / MD / 2803 | 12_DevOps_Infraestrutura_e_Configuracoes/PROCEDIMENTO_BACKUP_E_RESTAURACAO.md | 4196c01245a580e4dd87895082b56d5a8ba57a1562b08c1e9deec1b1e771e684 |
| DOC-7176E8C6B9 | 12 — DevOps, infraestrutura e configurações / DevOps, infraestrutura e configurações / Resumo do módulo | hospedagem;publicação;backup;restauração;Docker;CI;workflow / GAP-001;GAP-002 | 2.0 / MD / 6709 | 12_DevOps_Infraestrutura_e_Configuracoes/README.md | 827a3731ebd626aa7814b342635e7dfc5a239dc8743f844d7c439688514eb7d8 |
| DOC-1E5DA172F3 | Como reproduzir os testes locais / DevOps, infraestrutura e configurações / Documento de apoio | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / MD / 3460 | 12_DevOps_Infraestrutura_e_Configuracoes/REPRODUZIR_TESTES_LOCAIS.md | 2fca51df9382c8c3c2fb43b88af67c3c25707462b039b691ba43b0daa81630b6 |
| DOC-0AC953A5B5 | normalizar-crlf / DevOps, infraestrutura e configurações / Documento de apoio | edição 2.0;testes;histórico;pendências;integridade / Conferir controle de pendências | 2.0 / CJS / 582 | 12_DevOps_Infraestrutura_e_Configuracoes/suporte_testes/normalizar-crlf.cjs | dc99d09a9e612cb054713ac9ab6bf6276d3835d5ee2b7884cd03d7e396bce3a1 |
| DOC-EC5A28868B | testes-postgresql / DevOps, infraestrutura e configurações / Documento de apoio | hospedagem;publicação;backup;restauração;Docker;CI;workflow / Não identificadas neste arquivo | 2.0 / YML / 3045 | 12_DevOps_Infraestrutura_e_Configuracoes/testes-postgresql.yml | b6dca5a7fe47b6bd8260c676a3162237c775bbf3f6b70637dd993066eb0f8a39 |

<a id="modulo-13"></a>

### 7.2. Metadados — módulo 13 (2 registros)

| ID | Título / área / tipo | Palavras-chave / GAP | Versão / formato / bytes | Caminho original | SHA-256 |
|---|---|---|---|---|---|
| DOC-802BB3C0B6 | 13 — Operacao Suporte e Manutencao: explicação detalhada / Operação, suporte e manutenção / Detalhamento do módulo | contato;suporte;incidente;manutenção;responsável;atendimento / Não identificadas neste arquivo | 2.0 / MD / 5205 | 13_Operacao_Suporte_e_Manutencao/DETALHAMENTO.md | 8847d9624066b9ca8f1cdcd58a90107e937c35f02d89c302850891cf6994b0e2 |
| DOC-6FD04ECC99 | 13 — Operação, suporte e manutenção / Operação, suporte e manutenção / Resumo do módulo | contato;suporte;incidente;manutenção;responsável;atendimento / Não identificadas neste arquivo | 2.0 / MD / 5518 | 13_Operacao_Suporte_e_Manutencao/README.md | 00530a2e6f8e1ec9949529c5d08f692645b395dc4e5fbcb59cc996422f4d70fc |

<a id="modulo-14"></a>

### 7.2. Metadados — módulo 14 (2 registros)

| ID | Título / área / tipo | Palavras-chave / GAP | Versão / formato / bytes | Caminho original | SHA-256 |
|---|---|---|---|---|---|
| DOC-8C055AA182 | 14 — Gestao do Produto e Evolucao: explicação detalhada / Gestão do produto e evolução / Detalhamento do módulo | matching;ranking;métrica;KPI;prioridade;roadmap;evolução / Não identificadas neste arquivo | 2.0 / MD / 6385 | 14_Gestao_do_Produto_e_Evolucao/DETALHAMENTO.md | 8d32010cf748d1d31ada64211f4c39ac4a97ab7457ec7696a68604b2e82110f5 |
| DOC-4932CA33BC | 14 — Gestão do produto e evolução / Gestão do produto e evolução / Resumo do módulo | matching;ranking;métrica;KPI;prioridade;roadmap;evolução / Não identificadas neste arquivo | 2.0 / MD / 5613 | 14_Gestao_do_Produto_e_Evolucao/README.md | a4fadba32ef918ca501d7e5a4b01a15cc1e9a86fb68080ed9ef17d16e2d942c9 |

<a id="modulo-15"></a>

### 7.2. Metadados — módulo 15 (5 registros)

| ID | Título / área / tipo | Palavras-chave / GAP | Versão / formato / bytes | Caminho original | SHA-256 |
|---|---|---|---|---|---|
| DOC-6C7E5586DB | 15 — Manuais Entrega e Documentacao Academica: explicação detalhada / Manuais, entrega e documentação acadêmica / Detalhamento do módulo | manual;professores;Senac;rubrica;referências;entrega acadêmica / Não identificadas neste arquivo | 2.0 / MD / 5039 | 15_Manuais_Entrega_e_Documentacao_Academica/DETALHAMENTO.md | 08e7417c451144a063121b71b72f5d96d6e2090a16802b688dc6527751b9e521 |
| DOC-3D68813DA5 | Pré-avaliação da entrega acadêmica / Manuais, entrega e documentação acadêmica / Documento de apoio | manual;professores;Senac;rubrica;referências;entrega acadêmica / Não identificadas neste arquivo | 2.0 / MD / 2190 | 15_Manuais_Entrega_e_Documentacao_Academica/PRE_AVALIACAO_ACADEMICA.md | 539f4b76aff38b59a4920928922f98bcbe15ff925bbd359805b0372bbdf6e221 |
| DOC-A489780DE2 | 15 — Manuais, entrega e documentação acadêmica / Manuais, entrega e documentação acadêmica / Resumo do módulo | manual;professores;Senac;rubrica;referências;entrega acadêmica / Não identificadas neste arquivo | 2.0 / MD / 6000 | 15_Manuais_Entrega_e_Documentacao_Academica/README.md | 656377ea141477ac9ea25a83806ea4d8c8e35595fb747bd1163fb6dd9174dc6e |
| DOC-CC4D73B746 | Referências acadêmicas e protótipo / Manuais, entrega e documentação acadêmica / Documento de apoio | manual;professores;Senac;rubrica;referências;entrega acadêmica / Não identificadas neste arquivo | 2.0 / MD / 454 | 15_Manuais_Entrega_e_Documentacao_Academica/REFERENCIAS_ACADEMICAS.md | df027d836f40adaf6c78dc8bcf3fad4188f6f984d3b6eca75e1c3a8883c359dd |
| DOC-FE5F27CADB | StarUP — Relatório técnico acadêmico / Manuais, entrega e documentação acadêmica / Documento de apoio | manual;professores;Senac;rubrica;referências;entrega acadêmica / Não identificadas neste arquivo | 2.0 / MD / 8543 | 15_Manuais_Entrega_e_Documentacao_Academica/RELATORIO_TECNICO_ACADEMICO.md | 923e87ce409217ad01284a2937f66d70dee84190565fd412f43a041379fb8317 |

<a id="modulo-16"></a>

### 7.2. Metadados — módulo 16 (7 registros)

| ID | Título / área / tipo | Palavras-chave / GAP | Versão / formato / bytes | Caminho original | SHA-256 |
|---|---|---|---|---|---|
| DOC-C5BF082245 | autores git / Equipe de desenvolvimento e GitHub / Tabela ou cadastro | integrantes;GitHub;funções;Líder de Documentação;cadastro / Não identificadas neste arquivo | 2.0 / CSV / 813 | 16_Equipe_de_Desenvolvimento_e_GitHub/autores_git.csv | f303a8946cad329e31b74c814b6310374b424d4372787c52ac6baeca0a301253 |
| DOC-82E138502F | Equipe e responsabilidades / Equipe de desenvolvimento e GitHub / Documento de apoio | integrantes;GitHub;funções;Líder de Documentação;cadastro / Não identificadas neste arquivo | 2.0 / MD / 2070 | 16_Equipe_de_Desenvolvimento_e_GitHub/CONFIRMACAO_DE_RESPONSABILIDADES.md | b31f424083b84876e305904ea947e451882b41d02899d356bdbf4d4c2a1e543b |
| DOC-49FEBD56EF | consulta contribuidores / Equipe de desenvolvimento e GitHub / Tabela ou cadastro | integrantes;GitHub;funções;Líder de Documentação;cadastro / Não identificadas neste arquivo | 2.0 / JSON / 834 | 16_Equipe_de_Desenvolvimento_e_GitHub/consulta_contribuidores.json | fc17f733b734321baafdeb8095ed1d186541137c1b3a2b4989932ca54b3d17a0 |
| DOC-749F74C6EA | 16 — Equipe de Desenvolvimento e GitHub: explicação detalhada / Equipe de desenvolvimento e GitHub / Detalhamento do módulo | integrantes;GitHub;funções;Líder de Documentação;cadastro / Não identificadas neste arquivo | 2.0 / MD / 4725 | 16_Equipe_de_Desenvolvimento_e_GitHub/DETALHAMENTO.md | 00c9fadcfe4d156662ae131dd00c8554c7b8e1c2f4fbf3df06b0872542f2f240 |
| DOC-CEBAC7982E | equipe / Equipe de desenvolvimento e GitHub / Página de consulta | integrantes;GitHub;funções;Líder de Documentação;cadastro / Não identificadas neste arquivo | 2.0 / HTML / 2278 | 16_Equipe_de_Desenvolvimento_e_GitHub/equipe.html | 9e62c8672a4792ef2fec9c390459cdd28ccaf6dbe3e1e5b7d73cf041979ddf3a |
| DOC-8A479A5F87 | equipe confirmada / Equipe de desenvolvimento e GitHub / Tabela ou cadastro | integrantes;GitHub;funções;Líder de Documentação;cadastro / Não identificadas neste arquivo | 2.0 / JSON / 2271 | 16_Equipe_de_Desenvolvimento_e_GitHub/equipe_confirmada.json | c33e25ba396ac751aba45903491a2e4e45f21a3e838183123fb0abe6346e3cbd |
| DOC-57605681AB | 16 — Equipe de desenvolvimento e GitHub / Equipe de desenvolvimento e GitHub / Resumo do módulo | integrantes;GitHub;funções;Líder de Documentação;cadastro / Não identificadas neste arquivo | 2.0 / MD / 5528 | 16_Equipe_de_Desenvolvimento_e_GitHub/README.md | 01be8461523c1942558f4a7cdfd55bd0dca2022c425668be2d47719412333f9c |



- [Catálogo histórico CSV](catalogo-historico.csv)
- [Catálogo histórico JSON](catalogo-historico.json)
- [Metadados da entrega 2.0](projeto.json)
- [Inventário de evidências](inventario-evidencias.md)
- [Manifesto de integridade do pacote atual](manifesto-sha256.csv)

## Metadados gerais — três registros da fonte original

| ID | Título | Caminho histórico | SHA-256 |
|---|---|---|---|
| DOC-A13EFB409C | StarUP — comece aqui | COMECE_AQUI.md | b89d744d8a16333b74310f487d395d6987f8d0ca4482f500ffdf946315ddbf7c |
| DOC-F26D467C0F | Alterações da documentação — versão 2.0 | HISTORICO_ALTERACOES_V2.md | 5fce1daf0f16f750653c7184668a2a3bbb1aeea0aa6fffdc5cfa367202d15b71 |
| DOC-B335630551 | StarUP — Documentação do projeto | README.md | e54bc80fc84c4284847e637fe09bdd2e3318ca29deb0bf0d6268314d17daa842 |
