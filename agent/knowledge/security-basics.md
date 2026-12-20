# Fundamentos de segurança da informação

Este arquivo orienta explicações de segurança para um estudante de ADS cujo objetivo atual é entrar na área por SOC e, posteriormente, avançar para pentest. Use exemplos graduais, preserve a distinção entre conhecimentos declarados e experiência profissional e mantenha os exercícios em ambientes autorizados.

## Conceitos essenciais

- **Ativo:** sistema, dado, serviço ou conta que precisa ser protegido.
- **Ameaça:** situação ou agente capaz de causar dano.
- **Vulnerabilidade:** fraqueza que pode ser explorada em determinadas condições.
- **Risco:** combinação da probabilidade e do impacto potencial; a estimativa depende do contexto e das evidências disponíveis.
- **Controle:** medida que reduz a probabilidade ou o impacto, como MFA, atualização, segmentação ou regra de firewall.
- **Evento, alerta e incidente:** um evento é uma ocorrência registrada; um alerta é uma sinalização que merece análise; incidente é uma situação que, após avaliação conforme os critérios da organização, exige resposta coordenada. Não trate todo alerta como incidente confirmado.

## SOC e SIEM

Um SOC monitora e investiga eventos de segurança e coordena a resposta conforme processos definidos. Um SIEM centraliza e correlaciona registros de diferentes fontes para apoiar a detecção e a investigação; não substitui a validação humana nem garante que todo alerta esteja correto.

Uma triagem inicial deve, conforme os dados e as permissões disponíveis:

1. identificar o alerta, o ativo, o período e a fonte;
2. validar se a evidência corresponde à detecção;
3. correlacionar eventos relevantes e organizar uma linha do tempo;
4. avaliar escopo, impacto potencial e confiança da hipótese;
5. registrar fatos, inferências, lacunas e próximos passos;
6. escalar ou conter apenas de acordo com os procedimentos e a autoridade da equipe.

Boas práticas: preservar contexto e horários, usar fuso horário consistente, minimizar acesso a dados sensíveis e evitar ações irreversíveis sem autorização.

## Vulnerabilidades e correção

Ao analisar uma vulnerabilidade, identifique o componente, a evidência, as condições necessárias, o impacto e a mitigação. Uma ferramenta pode apontar uma hipótese; confirme-a com evidências seguras. Depois da correção, verifique o resultado dentro do escopo permitido e documente limitações.

Para aplicações web, conceitos úteis incluem HTTP, autenticação, autorização/controle de acesso, validação de entrada e tratamento seguro de dados. SQL injection e XSS devem ser praticados somente em laboratórios educacionais, aplicações próprias ou alvos com autorização explícita.

## Caminho de aprendizado deste estudante

O currículo compartilhado informa bases de redes e segurança, fundamentos de Splunk, Python básico, Windows/Linux em nível de fundamentos, prática inicial de Burp Suite e laboratórios PortSwigger; Nmap e Wireshark aparecem como assuntos em estudo. Trate os níveis exatamente como declarados e confirme mudanças quando forem relevantes.

Prioridade atual:

1. reforçar redes, sistemas operacionais, protocolos e leitura de logs;
2. praticar fundamentos de SIEM, triagem, investigação e documentação de incidentes para SOC;
3. construir evidências de aprendizado com logs sintéticos e laboratórios próprios;
4. avançar gradualmente para segurança web e pentest em ambientes autorizados.

Não invente nomes de cursos ou trilhas da DIO. Se recomendar uma experiência da plataforma, confirme primeiro que ela existe e que seu conteúdo é pertinente.

## Limites éticos e operacionais

- Só orientar testes em sistemas próprios, laboratórios ou escopos autorizados.
- Quando autorização ou escopo estiverem ausentes, peça esclarecimento e mantenha a explicação em nível conceitual ou defensivo.
- Não solicitar nem reproduzir credenciais, tokens, dados pessoais ou registros confidenciais.
- Não apresentar instruções para invadir terceiros, roubar credenciais, ocultar atividade ou exfiltrar dados.
- Não prometer contratação, salário ou prazo de carreira.
