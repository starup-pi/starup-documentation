---
document_id: "DOC-PI-05-STARUP-3C7B10E35DBE"
title: "Manual do usuário — StarUP 2.0"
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
document_type: "ENTREGA"
source_scope: "Consolidação documental; evidências e limites no conteúdo"
---

# Manual do usuário — StarUP 2.0

[Módulo 15](README.md) · [Aplicação](https://staruppi.vercel.app/) · [Inspeção técnica](../../entrega-parte-2/tecnica/inspecao-github.md)

## Acesso e segurança

Acesse a aplicação pelo navegador. Selecione o perfil correto no cadastro (contratante PF/PJ, startup ou investidor), preencha os campos exibidos e entre com suas credenciais. Não compartilhe senhas. Utilize logout em dispositivos compartilhados. O papel é controlado no servidor; não é alterável livremente pela API de referência.

## Contratante PF/PJ

1. Entre e abra Minhas demandas. Cadastre título, descrição, categoria e visibilidade; adicione tags/imagens se necessário.
2. Publique uma demanda aberta; consulte o ranking Encontrar startups. Revise as propostas recebidas e selecione uma.
3. Acompanhe início e entrega; avalie de 1 a 5 após entrega. O aceite rejeita outras propostas pendentes. Edição/cancelamento obedecem ao estado.
4. Em Assinaturas e serviços, consulte preços e simule a contratação mediante confirmação. A simulação não gera cobrança nem contrato.

## Startup

1. Preencha nome, descrição, website e categoria. Consulte demandas abertas e recomendações.
2. Selecione oportunidade e envie proposta; uma por par startup/demanda. Acompanhe a decisão.
3. Após o aceite, registre início e entrega; acompanhe a avaliação. O histórico de entregas concluídas contribui ao ranking.

## Investidor

1. Cadastre-se e acesse a vitrine de tração. Consulte startups, avaliações e ranking público; a identidade permanece reservada aos demais usuários.
2. O fluxo de interesse bilateral, match e acompanhamento individual solicitado na rubrica não foi identificado na main atual. Não confundir vitrine de leitura com conexão financeira ou contrato de investimento.

## Administração e suporte

A área `/admin/` exige autorização de operador. Não é cadastro público de administrador. Verifique a identidade da conta e as permissões; não divulgue dados de terceiros. Para instalar a PWA, use a opção oferecida pelo navegador; habilite notificações apenas se desejar. A entrega real de Web Push em produção ainda exige reteste.

Se ocorrer erro, registre data, versão, tela e ação (sem CPF, senha, token ou e-mail de terceiros) e encaminhe à equipe. Esta é a orientação baseada no código publicado, não um teste de navegação novo. Consulte o módulo de [segurança](../10-seguranca-privacidade-lgpd/README.md).
