# DIO Agent — Mentor de Cibersegurança SOC e Pentest

> **Projeto educacional de personalização de agente de IA**, desenvolvido para apoiar estudantes da [DIO](https://dio.me) em uma trajetória inicial em cibersegurança.

## Objetivo

Este projeto personaliza um agente de IA para atuar como mentor de tecnologia e cibersegurança, com uma trilha voltada ao seguinte objetivo:

1. **Construir fundamentos** em redes, sistemas operacionais, segurança da informação e Python.
2. **Preparar-se para uma oportunidade inicial em SOC**, praticando leitura de logs, triagem de alertas e documentação de incidentes.
3. **Avançar para pentest ético** somente depois da consolidação da base, em laboratórios educacionais ou ambientes autorizados.

A personalização usa o currículo declarado pelo estudante como ponto de partida. Por isso, redes, segurança, Cisco, Fortinet, Splunk, Windows, Linux e fundamentos de segurança web são considerados conhecimentos estudados, não experiência profissional comprovada.

## Estrutura do repositório

```text
.
├── AGENTS.md
├── CLAUDE.md
├── README.md
├── agent/
│   ├── persona.md
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md
├── skills/
│   ├── README.md
│   ├── ai-builder-path/
│   ├── explain-concept/
│   ├── portfolio-review/
│   ├── study-plan/
│   ├── unblock-challenge/
│   └── vulnerability-analysis/
└── app.py
```

---

## Parte 1 — Personalização do agente

### O que foi personalizado

O projeto adapta a identidade, o comportamento e a base de conhecimento do agente para acompanhar uma formação em Segurança da Informação com foco em SOC.

O agente foi orientado a:

- começar pelo nível declarado no currículo;
- explicar o raciocínio antes de apresentar ferramentas;
- conduzir desafios com dicas graduais, não com respostas prontas;
- separar fatos observados de hipóteses em triagens;
- diferenciar conhecimento estudado, prática de laboratório e experiência profissional;
- manter testes de segurança em ambientes próprios ou autorizados;
- não solicitar ou repetir senhas, tokens, dados pessoais ou logs confidenciais.

### Por que esta ordem é importante

Uma vaga inicial em SOC exige mais do que conhecer ferramentas isoladas. Os fundamentos de redes, sistemas operacionais, autenticação, logs e SIEM ajudam o estudante a entender o que aconteceu antes de executar ações técnicas.

Pentest é tratado como evolução posterior porque exige boa capacidade de análise, controle de escopo e prática responsável. Os conteúdos de HTTP, autenticação, controle de acesso e validação de entrada podem ser estudados em PortSwigger, DVWA ou outros laboratórios explicitamente destinados ao aprendizado.

---

## Parte 2 — Arquivos principais

### Personalidade e instruções

| Arquivo | Função |
|---|---|
| `AGENTS.md` | Fonte central de identidade, contexto do estudante, regras e skills do agente |
| `CLAUDE.md` | Importação de `AGENTS.md` para o Claude Code |
| `agent/persona.md` | Define o tom de mentor, os valores e o foco da orientação |
| `agent/knowledge/security-basics.md` | Reúne fundamentos de segurança, triagem SOC, SIEM, vulnerabilidades e limites éticos |

### Conhecimento da DIO

| Arquivo | Conteúdo |
|---|---|
| `agent/knowledge/dio-platform.md` | Como a DIO funciona e como organiza suas Carreiras |
| `agent/knowledge/learning-experiences.md` | Tipos de experiência educacional disponíveis na DIO |

### Skills disponíveis

| Skill | Quando usar |
|---|---|
| Plano de estudos | Definir o que estudar, em que ordem e em quanto tempo |
| Explicar conceito | Entender um termo, tecnologia ou fundamento |
| Destravar desafio | Receber dicas graduais em desafios de código, projeto ou criativos |
| Revisão de portfólio | Avaliar portfólio ou GitHub antes de processos seletivos |
| Pesquisa na web | Buscar informação atual ou verificável |
| Caminho AI Builder | Escolher o próximo passo em uma Carreira ou Formação AI Builder |
| Análise de segurança | Triar alertas, estudar vulnerabilidades ou praticar em laboratório autorizado |

---

## Parte 3 — Trajetória SOC → Pentest

### 1. Consolidar fundamentos

- Redes: TCP/IP, DNS, HTTP/HTTPS e diagnóstico básico;
- Sistemas: fundamentos de Windows e Linux;
- Segurança: autenticação, autorização, permissões e princípios de controle;
- Dados e automação: Python básico para organizar evidências e tarefas simples;
- Ferramentas em estudo: Nmap e Wireshark.

### 2. Preparar-se para o SOC

- Ler eventos e logs com atenção à linha do tempo;
- Diferenciar evidência, hipótese e conclusão;
- Investigar autenticações, processos, conexões e arquivos de forma responsável;
- Correlacionar dados em um SIEM, como o Splunk;
- Documentar impacto provável, nível de confiança e próximos passos;
- Reconhecer possíveis falsos positivos antes de escalar um alerta.

### 3. Criar evidências de aprendizado

Exemplos seguros de prática:

- análise de logs sintéticos;
- relatório de triagem de alertas;
- regra simples de detecção e seus possíveis falsos positivos;
- laboratório de segurança web em aplicação de treino;
- documentação de Nmap e Wireshark usando dados próprios;
- relatório de correção para uma vulnerabilidade estudada em ambiente autorizado.

### 4. Avançar para pentest

Depois de consolidar redes, sistemas, HTTP e análise de riscos, aprofunde:

- segurança de autenticação e controle de acesso;
- SQL injection em bancos e aplicações de laboratório;
- XSS em laboratórios educacionais;
- uso de Burp Suite dentro de um escopo autorizado;
- documentação de evidências, impacto e correção.

---

## Como executar

O DIO Agent não é um servidor independente e não utiliza `python app.py` para conversar. Ele funciona dentro de um harness compatível com instruções de projeto.

1. Abra a pasta raiz do projeto em um harness de sua preferência.
2. Confirme que o harness carregou o arquivo `AGENTS.md`.
3. No Claude Code, o `CLAUDE.md` importa o `AGENTS.md` automaticamente.
4. Inicie uma conversa descrevendo o que deseja estudar ou o desafio que está tentando resolver.

```bash
# Dentro da pasta do projeto
code .
```

Não compartilhe senhas, tokens ou dados confidenciais durante a conversa. Os exemplos devem usar informações sintéticas ou dados próprios.

---

## Demonstração local de SQL injection

O arquivo `app.py` é uma demonstração separada de login SQLite criada para fins educacionais. Ele contém uma consulta vulnerável de propósito e uma versão corrigida com parâmetros.

```bash
python app.py
```

| Recurso | Orientação |
|---|---|
| `verificar_login()` | Consulta vulnerável usada apenas para demonstração |
| `verificar_login_seguro()` | Versão corrigida com placeholders |
| `usuarios.db` | Banco local criado pela aplicação |
| Credencial de teste | `aluno` / `dio123` |

**Não use `app.py` como sistema de login real.** Em aplicações reais, use consultas parametrizadas e armazenamentos seguros de senha, como Argon2id ou bcrypt.

---

## Boas práticas de segurança

| Prática | Por quê |
|---|---|
| Usar laboratório próprio ou autorizado | Evita impactos contra sistemas e pessoas sem permissão |
| Não divulgar credenciais reais | Reduz o risco de exposição de dados pessoais ou corporativos |
| Separar fatos de hipóteses | Diminui conclusões incorretas durante a triagem |
| Documentar evidências | Permite revisão, correlação e comunicação clara |
| Validar resultados manualmente | Uma ferramenta pode gerar falsos positivos |
| Diferenciar aprendizado e experiência | Mantém currículo e respostas profissionais honestos |

## Aprendizados

- A personalização é mais eficiente quando identidade, base de conhecimento e skills apontam para o mesmo objetivo.
- SOC exige prática de leitura de evidências e comunicação, além do domínio de ferramentas.
- Ferramentas não confirmam um incidente sozinhas: os resultados precisam ser investigados e validados.
- Pentest deve ser estudado em contexto autorizado e com documentação clara de impacto e correção.
- Exercícios com dados sintéticos podem produzir evidências de aprendizado sem expor sistemas ou pessoas reais.

## Conclusão

Com esta personalização, o DIO Agent passa a acompanhar uma trajetória mais concreta em cibersegurança. A prioridade é desenvolver fundamentos sólidos, preparar para atividades de SOC e, depois, evoluir para pentest ético em ambientes controlados.

O objetivo não é prometer vaga, salário ou prazo de contratação. O projeto busca transformar conhecimento declarado em prática documentada, autonomia de estudo e decisões técnicas responsáveis.
