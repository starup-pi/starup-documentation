---
document_id: "DOC-PI-05-STARUP-2760AE53FECC"
title: "1. Síntese executiva e resultados vigentes"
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

# 1. Síntese executiva e resultados vigentes

<!-- STARUP-PARTE-2-2026-12-02 -->
> **Atualização de 02/12/2026:** [Relatório atualizado — revisão 01/12](../entrega-parte-2/qualidade/relatorio-de-execucao-dos-testes.md) · [37 evidências](../entrega-parte-2/qualidade/indice-de-evidencias.md). Mantemos 302/302 testes locais aprovados; [registro vigente](../entrega-parte-2/atualizacao-vigente.md) separa ML e pagamentos informados pela equipe de homologação comprovada.
<!-- /STARUP-PARTE-2-2026-12-02 -->

[← Índice mestre](../README.md) · [Resultados vigentes](README.md) · [Matriz acadêmica](../academico/avaliacao.md)

> **Versão 2.0 — 01/12/2026.** Os estados históricos são preservados como procedência. O relatório de resultados vigentes prevalece para a rodada local atual. Os caminhos históricos entre crases identificam fontes sob guarda da equipe, não arquivos necessariamente publicados.

Desenvolvemos uma plataforma web responsiva/PWA para conectar startups em validação, contratantes PF/PJ e investidores. O contratante publica uma demanda, recebe propostas, seleciona uma solução, acompanha a execução e confirma a entrega por avaliação. A startup propõe e entrega; o investidor consulta histórico público e ranking sem expor seu perfil publicamente. A lógica de matching usa regras explicáveis de pontuação; Machine Learning treinado, pagamentos, assinaturas financeiras e intermediação de investimentos não são funções homologadas do MVP.

### Resultado atualizado da execução Windows

| Verificação | Resultado vigente | Evidência observada |
|---|---|---|
| PostgreSQL 17.12 | Serviço ativo; autenticação e conexão com base local exclusiva de testes confirmadas | Captura 14:39 (Recife) com consulta current_database/current_user |
| Backend / pytest | **257 aprovados de 257**, 0 falhas, 17,36 s na rodada final observada | Captura 15:01; backend-junit.xml informado pelo terminal |
| Frontend / Node | **45 aprovados de 45**, 0 falhas, 0 ignorados, 465,3193 ms | Captura 15:02; log final do script |
| Soma de casos nas duas suítes | **302/302 (100% dos casos executados)** | Não é taxa de homologação global, nem cobertura de linhas de código |
| Django / migrações | Etapas superadas na execução integral | Script com interrupção por código de erro; conclusão observada |
| OpenAPI | Etapa de geração e validação superada | Script com validação e falha em avisos |
| Ruff | All checks passed; zero ocorrências | Captura 15:01 |
| Black | 118 arquivos sem necessidade de reformatação | Captura 15:01 |
| Dependências | Black 26.10.0 → 26.10.1; certifi 2026.7.22 → 2026.10.18; DRF 3.16.1 → 3.18.2 | Captura 14:59; resolução de 61 pacotes |
| pip-audit | Etapa superada após atualização de três dependências; anteriormente 8 alertas em 3 pacotes | Conclusão do script confirma ausência de erro nessa etapa; JSON final não foi recebido para conferência independente |
| Matching | Testes backend de matching e frontend aprovados na suíte final | Não comprova precisão de ML treinado |
| Três perfis | Permissões, navegação e ações testadas automaticamente | Backend real em ambiente local e frontend com DOM/API simulados; não equivale a sessão humana em produção |
| Web Push | Testes automatizados aprovados | Não comprova entrega real em dispositivo publicado |

Ambiente observado: Windows; Python gerenciado pelo UV 3.12.15; Django 5.2.18; pytest 9.1.1; Node.js 26.14.0; PostgreSQL 17.12. A versão do backend exibida na coleta é de software/dependência, não substitui a versão oficial 2.0.

### Registro das mudanças e incidentes desta rodada

1. Configuramos Python, Git, UV, Node.js e PostgreSQL local; utilizamos base exclusiva de testes e variáveis de sessão, sem publicar credenciais. A senha de administrador foi recuperada; a igualdade de hash do arquivo de autenticação restaurado foi conferida antes de testar a conexão.
2. Ajustamos o tratamento de saída de programas externos do script PowerShell para evitar interrupção por mensagens informativas e configuramos UV_LINK_MODE=copy para contornar bloqueio de arquivo no Windows.
3. O primeiro pytest retornou 256 aprovados e uma falha de ordenação de demandas recentes. Ajustamos a preparação temporal do teste sem mudar o resultado esperado. Na rodada seguinte houve falha na ordem de eventos de proposta. Fornecemos um corretor de desempate determinístico de histórico; a suíte posterior passou. Não recebemos os arquivos alterados para inspecionar o diff final nem confirmar o novo caso parametrizado: a contagem efetivamente observada permaneceu 257, não 258.
4. Corrigimos formatação e organização de importações com Ruff/Black; de 91 ocorrências para zero. Dividimos duas strings de ajuda longas em migração histórica sem mudança pretendida no conteúdo.
5. Após oito alertas de auditoria em três pacotes, atualizamos as três versões identificadas, ajustamos as restrições e regeneramos o lock de requisitos. A validação integral posterior alcançou os 302 testes aprovados e a mensagem de conclusão.

### Estado de fechamento (não confundir com aprovação dos 302 testes)

| Portão | Decisão documental |
|---|---|
| Regressão local backend e PostgreSQL | Concluída conforme capturas de tela |
| Frontend automatizado | Concluído conforme captura de tela |
| Qualidade e auditoria de dependências | Etapas superadas; relatório bruto atualizado permanece no computador da equipe |
| Backup/restauração | Há registro histórico de restauração sintética de 27 tabelas e uma imagem (17/11); nova restauração desta cópia não comprovada |
| Navegador real e site publicado | Há relatório histórico v1.3; reteste da cópia atual não comprovado |
| Web Push em produção | BUG-CT09-01 histórico; correção local testada; entrega real não comprovada |
| 521 itens | Todos localizados na matriz; suficiência/aceite individual não se deduz de localização |
| Entrevistas | Realização com startup e investidor informada pela equipe; sem transcrições; respostas do projeto sintetizadas neste documento |
| Publicação e aceite | Este arquivo preparado para GitHub; publicação, aceite e assinaturas não realizados nesta consolidação |

A mensagem final observada é: “Verificacoes locais concluidas. Homologacao externa permanece separada.” A versão oficial permanece 2.0; 4.1–4.4 são revisões históricas de trabalho. O código local modificado não foi reenviado. Não atribuímos hashes ou commits novos a esses arquivos. A evidência bruta em `evidencias/execucao-local/` permanece no computador de execução; neste documento transcrevemos apenas os resultados comprováveis pelas capturas, não fabricamos XML ou JSON.

### Repositórios e procedência

| Componente | Repositório | Commit de origem (histórico, não o commit das correções locais) |
|---|---|---|
| Backend | https://github.com/starup-pi/starup-backend | `e2093451db2893da1ceda861584b6fdc2cd0f3b3` |
| Frontend | https://github.com/starup-pi/starup-frontend | `14855eb5719f78cb9c4e37f1fb28173b7f841e01` |
| Documentação | https://github.com/starup-pi/starup-documentation | Arquivo único preparado; push não executado |
| Plataforma | https://staruppi.vercel.app/ | Commit implantado não confirmado |

## Inventário de evidências

- [Resumo estruturado dos resultados](resultados-locais.json)
- [Catálogo de código, figuras e fontes históricas](../metadados/inventario-evidencias.md)
- [Protocolo e relatório integrado de qualidade](../diagramas/complementos.md)

## Inspeção de 02/12/2026

[Revisão da main e fontes](../entrega-parte-2/tecnica/inspecao-github.md) confirma que o PR #2 adicionou uma simulação de contratação, sem cobrança ou persistência. O score publicado é determinístico. Nenhum novo resultado integrado foi atribuído ao produto.
