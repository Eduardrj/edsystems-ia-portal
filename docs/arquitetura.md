# Arquitetura

## Por que Open WebUI

- Interface estilo ChatGPT pronta, multiusuário, com permissões por modelo/ferramenta
- Aceita qualquer API compatível com OpenAI — no nosso caso, o gateway FreeLLMAPI
- Agentes, base de conhecimento (RAG), busca web, voz e ferramentas Python/MCP
- Alternativa avaliada: LibreChat (mais forte em agentes/artefatos, mais pesado de manter)

## Por que um gateway de LLMs gratuitas

- Nenhum provedor gratuito sozinho é confiável: cota acaba, modelo some, API cai
- O FreeLLMAPI agrega dezenas de provedores atrás de um endpoint `/v1` só, com failover
- Cadeias nomeadas por tarefa: `auto:leve` (rápido), `auto:padrao` (equilibrado), `auto:forte` (melhor modelo disponível)
- O mesmo gateway serve imagem (`/v1/images/generations`) e vídeo (`/v1/videos/generations`)

## Decisões

- **Porta só em localhost** atrás do proxy reverso da VPS, com HTTPS no subdomínio público
- **Cadastro com aprovação** (`DEFAULT_USER_ROLE=pending`): ninguém entra sem o admin aprovar
- **Sem Ollama local** por padrão: a VPS não tem GPU; modelos locais pequenos podem entrar depois via Ollama em outra máquina
- **Segredos fora do Git**: a chave do gateway vive só no `.env` da VPS

## Limites conhecidos

- Cotas gratuitas dos provedores variam e podem mudar sem aviso
- Vídeo depende de chave do provedor NovAI cadastrada no gateway
- Licença do Open WebUI: acima de 50 usuários em 30 dias, manter a marca ou licenciar
