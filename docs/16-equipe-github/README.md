---
document_id: "DOC-PI-05-STARUP-39FA8D89A182"
title: "Módulo 16 — Equipe de Desenvolvimento e GitHub"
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

# Módulo 16 — Equipe de Desenvolvimento e GitHub

> **Leitura vigente (02/12/2026):** [Atualização consolidada](../../entrega-parte-2/atualizacao-vigente.md) · [Inspeção da main](../../entrega-parte-2/tecnica/inspecao-github.md). As informações históricas abaixo são preservadas; o ranking por regras e a simulação de contratação são os recursos verificados na main.

<!-- STARUP-PARTE-2-2026-12-02 -->
> **Atualização de 02/12/2026 — versão 2.0.** Consulte a [entrega consolidada](../../entrega-parte-2/README.md) e o [registro vigente](../../entrega-parte-2/atualizacao-vigente.md). Preservamos a análise histórica abaixo. Machine Learning e pagamentos são informados como implementados pela equipe; homologação específica não comprovada. Os valores de mercado vigentes constam em [TAM/SAM/SOM](../../entrega-parte-2/negocio/tam-sam-som.md).
<!-- /STARUP-PARTE-2-2026-12-02 -->

**StarUP 2.0 | Projeto Integrador | Faculdade Senac Pernambuco**

[← Índice mestre](../../README.md) · [Matriz acadêmica](../../academico/avaliacao.md) · [Resultados dos testes](../../evidencias-publicas/README.md)

---

## 16.1. Controle documental e metadados

| Campo | Identificação |
|---|---|
| Identificador | DOC-16-001 |
| Projeto | StarUP |
| Versão | 2.0 |
| Data de atualização | 01/12/2026 |
| Instituição | Faculdade Senac Pernambuco |
| Curso | Análise e Desenvolvimento de Sistemas |
| Período | 5º período |
| Turma | 39 |
| Semestre | 2026.2 |
| Autoria | Equipe StarUP |
| Responsável documental | Marlio Ramos — Líder de Documentação |
| Coordenação técnica | João Pedro — CTO e Líder Técnico |
| Classificação | Documentação acadêmica e técnica |
| Visibilidade | Pública |
| Formato | Markdown UTF-8 |
| Idioma | Português do Brasil |
| Escopo | Equipe, responsabilidades, GitHub, colaboração, governança e rastreabilidade |
| Situação documental | Cadastro da equipe consolidado |
| Validação técnica local | 302/302 testes aprovados |
| Aceite institucional | Sujeito à avaliação acadêmica |

## 16.2. Objetivo

Organizamos nossa equipe de forma multidisciplinar, integrando competências técnicas, estratégicas, criativas e acadêmicas para o desenvolvimento da plataforma StarUP.

Este módulo apresenta nossa estrutura organizacional, a composição da equipe, os perfis GitHub, as responsabilidades individuais, os procedimentos de colaboração e as práticas de controle de versões adotadas como referência para o projeto.

Nossa organização busca assegurar a integração entre desenvolvimento frontend, desenvolvimento backend, arquitetura de software, experiência do usuário, governança documental e comunicação acadêmica.

Adotamos como princípios:

- Trabalho colaborativo.
- Responsabilidade compartilhada.
- Comunicação entre os integrantes.
- Qualidade técnica.
- Organização documental.
- Segurança da informação.
- Rastreabilidade das alterações.
- Integração entre teoria e prática.
- Melhoria contínua.
- Sustentabilidade tecnológica.

## 16.3. Composição da equipe

Nossa equipe é constituída por seis integrantes, com funções complementares e responsabilidades relacionadas às necessidades técnicas e acadêmicas da StarUP.

### 16.3.1. Integrantes e perfis GitHub

| Integrante | Função | Perfil GitHub |
|---|---|---|
| João Pedro | CTO e Líder Técnico | [@santpedroj](https://github.com/santpedroj) |
| Victor Torres | Desenvolvedor Frontend | [@victorres-syst](https://github.com/victorres-syst) |
| Luís Augusto | Desenvolvedor Backend | [@luisign04](https://github.com/luisign04) |
| Marlio Ramos | Líder de Documentação | [@marlioramos](https://github.com/marlioramos) |
| Guilherme Ramos | Líder de UX/UI e Desenvolvedor Backend | [@GuilhermeHRL](https://github.com/GuilhermeHRL) |
| Giseli Felix | Apresentação, Apoio Geral, Figma e Documentação | [@giseli25](https://github.com/giseli25) |

Os perfis apresentados correspondem aos vínculos informados no cadastro da equipe. As funções foram estabelecidas conforme a organização do projeto, independentemente da quantidade de commits registrados individualmente.

### 16.3.2. Estrutura organizacional

```mermaid
flowchart TD
    A["Equipe StarUP 2.0"]

    A --> B["João Pedro<br/>CTO e Líder Técnico"]
    A --> C["Victor Torres<br/>Desenvolvedor Frontend"]
    A --> D["Luís Augusto<br/>Desenvolvedor Backend"]
    A --> E["Marlio Ramos<br/>Líder de Documentação"]
    A --> F["Guilherme Ramos<br/>Líder de UX/UI e Desenvolvedor Backend"]
    A --> G["Giseli Felix<br/>Apresentação, Apoio Geral,<br/>Figma e Documentação"]
```

A estrutura representa a distribuição funcional das competências da equipe, sem estabelecer uma hierarquia administrativa entre todas as áreas.

## 16.4. Atribuições e responsabilidades

As atribuições descritas nesta seção representam o escopo de atuação associado às funções dos integrantes e orientam nossa organização operacional.

### 16.4.1. João Pedro — CTO e Líder Técnico

**GitHub:** [santpedroj](https://github.com/santpedroj)

**Área de atuação:** Liderança técnica, arquitetura e integração tecnológica.

Responsabilidades:

- Coordenar as decisões técnicas do projeto.
- Orientar a definição da arquitetura de software.
- Acompanhar a integração entre frontend e backend.
- Coordenar as estratégias de desenvolvimento.
- Orientar a resolução de problemas técnicos.
- Acompanhar os procedimentos de publicação.
- Apoiar a gestão de riscos tecnológicos.
- Coordenar a análise de incidentes.
- Orientar a manutenção e evolução da aplicação.
- Acompanhar os procedimentos de recuperação dos serviços.

### 16.4.2. Victor Torres — Desenvolvedor Frontend

**GitHub:** [victorres-syst](https://github.com/victorres-syst)

**Área de atuação:** Desenvolvimento frontend e integração de interfaces.

Responsabilidades:

- Desenvolver e manter as interfaces da aplicação.
- Implementar componentes visuais.
- Trabalhar a responsividade das páginas.
- Implementar os fluxos de navegação.
- Integrar o frontend aos serviços da API.
- Identificar e corrigir problemas de interface.
- Apoiar a execução dos testes de frontend.
- Colaborar com a área de UX/UI.
- Apoiar a publicação e manutenção do frontend.
- Contribuir para a evolução da experiência dos usuários.

### 16.4.3. Luís Augusto — Desenvolvedor Backend

**GitHub:** [luisign04](https://github.com/luisign04)

**Área de atuação:** Desenvolvimento backend, APIs e persistência de dados.

Responsabilidades:

- Desenvolver e manter os serviços backend.
- Implementar regras de negócio.
- Desenvolver e manter endpoints da API REST.
- Trabalhar a integração com PostgreSQL.
- Apoiar a modelagem e persistência dos dados.
- Implementar mecanismos de autenticação e autorização.
- Identificar e corrigir falhas de processamento.
- Apoiar a execução dos testes automatizados.
- Acompanhar migrações e manutenção do banco de dados.
- Executar procedimentos de publicação, backup e recuperação sob coordenação técnica.

### 16.4.4. Marlio Ramos — Líder de Documentação

**GitHub:** [marlioramos](https://github.com/marlioramos)

**Área de atuação:** Governança documental, gestão do conhecimento e documentação acadêmica e técnica.

Responsabilidades:

- Coordenar a estruturação da documentação da StarUP.
- Organizar os 17 módulos especializados do projeto.
- Consolidar os 521 entregáveis catalogados.
- Padronizar a documentação técnica e acadêmica.
- Organizar os requisitos funcionais e não funcionais.
- Estruturar as regras de negócio.
- Consolidar os documentos de planejamento estratégico.
- Organizar os artefatos de modelagem.
- Estruturar e manter os metadados documentais.
- Promover a rastreabilidade entre requisitos e evidências.
- Organizar a matriz de atendimento acadêmico.
- Consolidar os resultados de verificação e validação.
- Registrar alterações e decisões relevantes.
- Coordenar a atualização do repositório documental.
- Apoiar a análise de riscos e oportunidades de melhoria.
- Organizar o histórico de versões.
- Consolidar evidências para apresentação à banca.
- Orientar a conferência da integridade documental.
- Apoiar a continuidade e evolução do conhecimento do projeto.

### 16.4.5. Guilherme Ramos — Líder de UX/UI e Desenvolvedor Backend

**GitHub:** [GuilhermeHRL](https://github.com/GuilhermeHRL)

**Área de atuação:** Experiência do usuário, design de interfaces e desenvolvimento backend.

Responsabilidades:

- Coordenar as atividades relacionadas à experiência do usuário.
- Trabalhar a organização visual da plataforma.
- Apoiar a definição dos fluxos de interação.
- Elaborar e revisar protótipos.
- Contribuir para a consistência visual das interfaces.
- Apoiar a análise de usabilidade.
- Trabalhar a jornada dos usuários.
- Colaborar com o desenvolvimento frontend.
- Participar do desenvolvimento backend.
- Apoiar a implementação das regras de negócio.
- Colaborar na integração das funcionalidades.
- Contribuir para a revisão e evolução da aplicação.
- Apoiar a identificação de oportunidades de melhoria.

### 16.4.6. Giseli Felix — Apresentação, Apoio Geral, Figma e Documentação

**GitHub:** [giseli25](https://github.com/giseli25)

**Área de atuação:** Comunicação acadêmica, prototipação, documentação e apoio multidisciplinar.

Responsabilidades:

- Participar da elaboração das apresentações acadêmicas.
- Apoiar a organização do pitch.
- Colaborar com os materiais de apresentação.
- Apoiar a prototipação utilizando o Figma.
- Contribuir para a organização visual dos artefatos.
- Participar das atividades de documentação.
- Apoiar a revisão dos materiais acadêmicos.
- Colaborar na organização das evidências.
- Apoiar a preparação da defesa do projeto.
- Contribuir para a comunicação das propostas e resultados.
- Prestar apoio geral às atividades desenvolvidas pela equipe.

## 16.5. Matriz de competências

Relacionamos as áreas de atuação dos integrantes às competências necessárias ao desenvolvimento e à continuidade do projeto.

| Competência | Referência principal | Colaboração |
|---|---|---|
| Liderança técnica | João Pedro | Equipe técnica |
| Arquitetura de software | João Pedro | Luís Augusto e Guilherme Ramos |
| Desenvolvimento frontend | Victor Torres | Guilherme Ramos |
| Desenvolvimento backend | Luís Augusto e Guilherme Ramos | João Pedro |
| Banco de dados | Luís Augusto | Equipe backend |
| Integração de sistemas | João Pedro | Equipe de desenvolvimento |
| UX/UI | Guilherme Ramos | Victor Torres e Giseli Felix |
| Prototipação e Figma | Guilherme Ramos | Giseli Felix |
| Governança documental | Marlio Ramos | Equipe StarUP |
| Engenharia de requisitos | Marlio Ramos | Equipe de desenvolvimento |
| Metadados e rastreabilidade | Marlio Ramos | Equipe StarUP |
| Verificação e validação | Equipe de desenvolvimento | Marlio Ramos |
| Apresentações acadêmicas | Giseli Felix | Equipe StarUP |
| Pitch e defesa | Equipe StarUP | Todos os integrantes |
| Controle de versões | Equipe StarUP | Todos os integrantes |

A matriz representa referências de atuação, não uma classificação individual de produtividade.

## 16.6. Matriz RACI

Utilizamos a matriz RACI como proposta de organização das responsabilidades operacionais.

### Legenda

| Sigla | Significado |
|---|---|
| R | Responsável pela execução |
| A | Responsável pela decisão ou aprovação operacional |
| C | Consultado |
| I | Informado |
| A/R | Responsável pela coordenação e execução |

| Atividade | João Pedro | Victor Torres | Luís Augusto | Marlio Ramos | Guilherme Ramos | Giseli Felix |
|---|---|---|---|---|---|---|
| Liderança técnica | A/R | C | C | I | C | I |
| Arquitetura de software | A/R | C | C | C | C | I |
| Desenvolvimento frontend | A | R | C | I | C | C |
| Desenvolvimento backend | A | C | R | I | R | I |
| Banco de dados | A | I | R | C | C | I |
| Integração da aplicação | A | R | R | I | R | I |
| UX/UI | C | C | I | I | A/R | C |
| Prototipação e Figma | I | C | I | I | A/R | R |
| Governança documental | C | C | C | A/R | C | C |
| Metadados e rastreabilidade | I | I | C | A/R | I | C |
| Testes e correções | A | R | R | C | R | I |
| Publicação técnica | A | R | R | C | C | I |
| Documentação acadêmica | C | C | C | A/R | C | R |
| Apresentação e defesa | C | C | C | C | C | A/R |
| Melhoria contínua | A | R | R | R | R | R |

A aplicação desta matriz depende da concordância da equipe e das permissões efetivamente concedidas. A aprovação acadêmica permanece sob responsabilidade dos docentes.

## 16.7. Organização GitHub da StarUP

Utilizamos o GitHub como ambiente de organização dos repositórios, compartilhamento dos artefatos, controle de versões e colaboração técnica.

### Organização oficial

[StarUP — Organização GitHub](https://github.com/starup-pi)

### Repositórios do projeto

| Repositório | Finalidade | Endereço |
|---|---|---|
| starup-frontend | Interfaces e funcionalidades frontend | [Acessar repositório](https://github.com/starup-pi/starup-frontend) |
| starup-backend | API, regras de negócio e persistência | [Acessar repositório](https://github.com/starup-pi/starup-backend) |
| starup-documentation | Documentação técnica e acadêmica | [Acessar repositório](https://github.com/starup-pi/starup-documentation) |

### Ambientes da aplicação

| Ambiente | Serviço | Endereço |
|---|---|---|
| Frontend | Vercel | [Acessar StarUP](https://staruppi.vercel.app/) |
| Backend | Render | [Acessar backend](https://starup-backend.onrender.com/) |
| Código-fonte | GitHub | [Organização StarUP](https://github.com/starup-pi) |
| Documentação | GitHub | [Documentação StarUP](https://github.com/starup-pi/starup-documentation) |

Os endereços representam os recursos cadastrados no projeto. Sua disponibilidade e a versão atualmente implantada dependem de verificação no respectivo ambiente.

## 16.8. Arquitetura dos repositórios

```mermaid
flowchart TD
    A["Organização GitHub - starup-pi"]

    A --> B["starup-frontend"]
    A --> C["starup-backend"]
    A --> D["starup-documentation"]

    B --> E["Interfaces e experiência do usuário"]
    C --> F["API REST e regras de negócio"]
    C --> G["PostgreSQL e persistência"]
    D --> H["Documentação técnica"]
    D --> I["Documentação acadêmica"]
    D --> J["Metadados e rastreabilidade"]

    B --> K["Vercel"]
    C --> L["Render"]
```

## 16.9. Controle de versões e colaboração

Adotamos o Git como ferramenta de controle de versões e o GitHub como ambiente de colaboração e compartilhamento dos artefatos.

O fluxo proposto para nossas alterações permite preservar a estabilidade da branch principal e organizar as revisões antes da integração definitiva.

### 16.9.1. Fluxo de trabalho

```mermaid
flowchart TD
    A["Branch main"] --> B["Criar branch de trabalho"]
    B --> C["Desenvolver ou atualizar"]
    C --> D["Executar verificações locais"]
    D --> E["Git Add"]
    E --> F["Git Commit"]
    F --> G["Git Push"]
    G --> H["Pull Request"]
    H --> I{"Revisão aprovada?"}
    I -->|Não| C
    I -->|Sim| J["Merge autorizado"]
    J --> K["Branch main atualizada"]
```

### 16.9.2. Convenções de branches

| Tipo | Convenção | Finalidade |
|---|---|---|
| Principal | `main` | Versão consolidada |
| Desenvolvimento | `develop` | Integração de desenvolvimento, quando adotada |
| Funcionalidade | `feat/nome` | Desenvolvimento de recursos |
| Correção | `fix/nome` | Correção de problemas |
| Documentação | `docs/nome` | Atualização documental |
| Testes | `test/nome` | Verificações e validações |
| Refatoração | `refactor/nome` | Melhoria da estrutura do código |
| Documentação 2.0 | `docs/starup-2.0` | Consolidação documental |

### 16.9.3. Convenções de commits

| Prefixo | Finalidade |
|---|---|
| feat | Nova funcionalidade |
| fix | Correção de falha |
| docs | Alteração documental |
| test | Inclusão ou alteração de testes |
| refactor | Reestruturação de código |
| style | Ajustes de formatação |
| chore | Atividades auxiliares |
| perf | Melhorias de desempenho |
| ci | Alterações na integração contínua |
| build | Alterações no processo de construção |

### 16.9.4. Exemplo de atualização documental

```powershell
git status --short --branch

git add docs/16-equipe-github/README.md

git diff --cached --check

git diff --cached --stat

git commit -m "docs: atualiza equipe e perfis GitHub"

git push -u origin docs/starup-2.0
```

O procedimento pressupõe a existência da branch, sua seleção e as permissões necessárias.

Alterações no manifesto SHA-256 e nos metadados relacionados devem ser consideradas antes do commit definitivo.

## 16.10. Rastreabilidade das contribuições

Utilizamos os registros de desenvolvimento e documentação para acompanhar a evolução dos artefatos e localizar as alterações realizadas.

| Evidência | Finalidade |
|---|---|
| Commits | Registrar alterações |
| Branches | Organizar linhas de trabalho |
| Pull Requests | Solicitar revisão e integração |
| Issues | Registrar problemas e melhorias |
| Histórico Git | Acompanhar a evolução dos arquivos |
| Documentação | Registrar requisitos e decisões |
| Figma | Documentar protótipos e interfaces |
| Relatórios de testes | Registrar resultados de validação |
| Metadados | Identificar origem, versão e autoria |
| SHA-256 | Conferir integridade dos arquivos |
| Changelog | Registrar mudanças entre versões |

Consideramos que a participação acadêmica envolve diferentes formas de contribuição, incluindo pesquisa, planejamento, desenvolvimento, prototipação, testes, documentação e apresentação.

A quantidade de commits não constitui, isoladamente, medida de produtividade, qualidade ou participação acadêmica.

### Referências técnicas históricas

| Componente | Commit de referência |
|---|---|
| Backend | `e2093451db2893da1ceda861584b6fdc2cd0f3b3` |
| Frontend | `14855eb5719f78cb9c4e37f1fb28173b7f841e01` |

Esses identificadores representam as origens registradas na documentação-base e não necessariamente a versão atualmente publicada.

## 16.11. Resultados de qualidade e validação

Executamos verificações automatizadas em ambiente local para avaliar o comportamento dos componentes e a integração tecnológica da StarUP.

### Resultados vigentes — 01/12/2026

| Verificação | Resultado |
|---|---:|
| Testes backend | 257/257 aprovados |
| Testes frontend | 45/45 aprovados |
| Total de testes | 302 |
| Total de aprovações | 302 |
| Falhas na execução final | 0 |
| Taxa de aprovação da suíte executada | 100% |
| PostgreSQL | Aprovado |
| Verificação Django | Aprovada |
| Migrações | Aprovadas |
| Validação da API | Aprovada |
| Ruff | Zero ocorrências |
| Black | 118 arquivos aprovados |
| Auditoria de dependências | Etapa concluída após atualizações |

### Histórico de verificações

| Verificação histórica — 17/11/2026 | Resultado |
|---|---:|
| Testes backend | 255 aprovados |
| Testes frontend | 30 aprovados |
| Verificações HTTP locais | 94 aprovadas |
| Restauração de tabelas sintéticas | 27 tabelas |
| Restauração de imagem | 1 imagem |

Mantemos os resultados históricos separados dos resultados vigentes, preservando a rastreabilidade das diferentes etapas de desenvolvimento.

Os resultados locais não substituem a homologação externa, os testes reais de Web Push em produção, a restauração atualizada de backups, a avaliação integral de acessibilidade e desempenho ou o aceite formal.

## 16.12. Governança e segurança da informação

Organizamos nossas atividades considerando boas práticas de governança, segurança, privacidade e controle de acesso.

| Princípio | Aplicação |
|---|---|
| Menor privilégio | Concessão apenas dos acessos necessários |
| Controle de versões | Registro das alterações realizadas |
| Segregação de ambientes | Separação entre desenvolvimento, testes e produção |
| Proteção de credenciais | Não publicação de senhas, tokens e chaves |
| Privacidade | Utilização apenas dos dados necessários |
| Integridade documental | Conferência por SHA-256 |
| Rastreabilidade | Associação entre requisitos, alterações e evidências |
| Gestão de mudanças | Organização das revisões |
| Continuidade | Documentação dos procedimentos de manutenção |
| Gestão do conhecimento | Compartilhamento dos conhecimentos entre as áreas |

A identificação de um integrante como responsável por determinada atividade não implica concessão automática de permissões administrativas.

A publicação de fotografias e outras informações pessoais depende de autorização. Os perfis GitHub apresentados correspondem aos endereços informados no cadastro da equipe.

## 16.13. Integração de novos integrantes

Estabelecemos como referência para integração de novos colaboradores os seguintes procedimentos:

1. Apresentar a visão e o propósito da StarUP.
2. Apresentar a arquitetura da aplicação.
3. Disponibilizar a documentação necessária.
4. Orientar a utilização dos repositórios.
5. Configurar o ambiente de desenvolvimento.
6. Conceder os acessos necessários.
7. Apresentar os requisitos e regras de negócio.
8. Orientar os procedimentos de controle de versões.
9. Executar verificações em ambiente local.
10. Realizar alterações em branch separada.
11. Solicitar revisão das alterações.
12. Registrar os resultados e aprendizados.

## 16.14. Indicadores de organização do projeto

| Indicador | Quantidade |
|---|---:|
| Integrantes da equipe | 6 |
| Perfis GitHub cadastrados | 6 |
| Repositórios principais | 3 |
| Módulos documentais | 17 |
| Entregáveis catalogados | 521 |
| Registros históricos de metadados | 175 |
| Testes backend aprovados | 257 |
| Testes frontend aprovados | 45 |
| Total de testes aprovados | 302 |
| Versão consolidada | 2.0 |

Os indicadores documentais representam o inventário consolidado do projeto. A catalogação não substitui a conferência individual da suficiência de cada entregável.

## 16.15. Gestão do conhecimento e continuidade

Buscamos preservar o conhecimento desenvolvido durante o projeto por meio da organização dos documentos, registros técnicos, requisitos, modelos, protótipos e evidências.

Nossa estrutura documental contribui para:

- Reduzir a dependência de conhecimento individual.
- Facilitar a manutenção da aplicação.
- Orientar futuros desenvolvedores.
- Preservar as decisões técnicas.
- Organizar os procedimentos operacionais.
- Apoiar a resolução de problemas.
- Facilitar a evolução das funcionalidades.
- Promover a continuidade do projeto.
- Preservar a memória técnica e acadêmica.
- Apoiar futuras iniciativas de inovação.

## 16.16. Glossário técnico

| Termo | Definição |
|---|---|
| CTO | Responsável pela liderança tecnológica |
| Frontend | Camada de interface e interação com o usuário |
| Backend | Camada de processamento e regras de negócio |
| UX | Experiência do usuário |
| UI | Interface do usuário |
| API | Interface de comunicação entre sistemas |
| Git | Sistema distribuído de controle de versões |
| GitHub | Plataforma de hospedagem e colaboração em repositórios |
| Repositório | Conjunto de arquivos e histórico de versões |
| Branch | Linha independente de desenvolvimento |
| Commit | Registro de um conjunto de alterações |
| Push | Envio de commits ao repositório remoto |
| Pull Request | Solicitação de revisão e integração de alterações |
| Merge | Integração entre branches |
| RACI | Matriz de distribuição de responsabilidades |
| Metadados | Informações utilizadas para identificar e descrever artefatos |
| SHA-256 | Algoritmo utilizado para gerar hashes de integridade |
| CI | Integração contínua |
| Deploy | Publicação de uma aplicação em determinado ambiente |
| Homologação | Verificação da adequação da solução aos requisitos de aceite |
| MVP | Produto mínimo viável |

## 16.17. Histórico documental

| Versão | Data | Descrição |
|---|---|---|
| 1.0 | 29/10/2026 | Primeira edição da documentação |
| 2.0 | 17/11/2026 | Revisão de consistência e registro dos testes históricos |
| 2.0 | 01/12/2026 | Consolidação dos integrantes e perfis GitHub |
| 2.0 | 01/12/2026 | Atualização das responsabilidades e competências |
| 2.0 | 01/12/2026 | Organização das práticas de colaboração e governança |
| 2.0 | 01/12/2026 | Atualização dos resultados técnicos e rastreabilidade |

### Fontes documentais históricas

Preservamos como referência de procedência os seguintes registros da documentação-base:

- `16_Equipe_de_Desenvolvimento_e_GitHub/README.md`
- `DETALHAMENTO.md`
- `CONFIRMACAO_DE_RESPONSABILIDADES.md`
- `autores_git.csv`
- `equipe_confirmada.json`
- `equipe.html`

Essas referências identificam os materiais históricos utilizados na organização documental, não necessariamente arquivos publicados individualmente neste repositório.

## 16.18. Considerações finais

Consolidamos nossa estrutura de trabalho a partir da integração entre desenvolvimento de software, liderança técnica, experiência do usuário, governança documental e comunicação acadêmica.

A distribuição das responsabilidades permite organizar as atividades de acordo com as competências dos integrantes, favorecendo a colaboração e a evolução da plataforma.

A utilização do GitHub contribui para o controle de versões, o compartilhamento do conhecimento, a rastreabilidade das alterações e a organização dos artefatos técnicos e acadêmicos.

A aprovação dos 302 testes automatizados em ambiente local representa um resultado concreto do processo de desenvolvimento, correção e validação da aplicação.

Nossa equipe mantém o compromisso com a qualidade tecnológica, a transparência das informações, a responsabilidade profissional, a organização documental e a melhoria contínua da StarUP.

## 16.19. Referências e navegação

- [Índice mestre](../../README.md)
- [Matriz de avaliação acadêmica](../../academico/avaliacao.md)
- [Resultados vigentes dos testes](../../evidencias-publicas/README.md)
- [Governança documental](../00-governanca-documental/README.md)
- [Gestão do projeto](../02-gestao-projeto/README.md)
- [Arquitetura de software](../07-arquitetura-software/README.md)
- [Segurança, privacidade e LGPD](../10-seguranca-privacidade-lgpd/README.md)
- [Testes, validação e homologação](../11-testes-validacao-homologacao/README.md)
- [DevOps e infraestrutura](../12-devops-infraestrutura/README.md)
- [Documentação acadêmica](../15-documentacao-academica/README.md)
- [Catálogo de entregáveis do módulo](../../rastreabilidade/README.md#modulo-16)
- [Metadados históricos do módulo](../../metadados/README.md#modulo-16)
- [Metadados do projeto](../../metadados/projeto.json)
- [Manifesto de integridade SHA-256](../../metadados/manifesto-sha256.csv)
- [Histórico de alterações](../../CHANGELOG.md)
- [Organização GitHub StarUP](https://github.com/starup-pi)

---

**StarUP 2.0 — Grandes ideias, grandes resultados.**

**Faculdade Senac Pernambuco**

Análise e Desenvolvimento de Sistemas

5º período — Turma 39 — Semestre 2026.2
