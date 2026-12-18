# edsystems IA — Portal de IA

Portal de inteligência artificial da **edsystems**: uma área única, estilo ChatGPT, alimentada por modelos gratuitos de vários provedores através de um gateway próprio compatível com a API da OpenAI (FreeLLMAPI).

> Projeto de portfólio e uso real: chat, geração de imagem, agentes, base de conhecimento e automações em uma só interface, sem depender de assinatura de um único provedor.

## O que tem aqui

- **Interface:** [Open WebUI](https://github.com/open-webui/open-webui) (open source), multiusuário, com permissões por usuário/grupo
- **Modelos de chat:** cadeias de fallback de LLMs gratuitas (`auto:padrao`, `auto:leve`, `auto:forte`) servidas pelo gateway FreeLLMAPI
- **Imagem:** modelos FLUX, Qwen Image, RealVisXL e outros pelo endpoint `/v1/images/generations` do gateway
- **Vídeo:** CogVideoX Flash pelo endpoint `/v1/videos/generations` (ferramenta em `tools/`)
- **Automações:** integração com n8n via webhooks e ferramentas Python do Open WebUI

## Arquitetura

```
Usuário
   │
   ▼
Open WebUI (este projeto, Docker na VPS)
   │  API compatível com OpenAI
   ▼
FreeLLMAPI (gateway próprio)
   ├── Chat: Groq, NVIDIA, OpenRouter, Cloudflare, Cohere... (tiers gratuitos, com failover)
   ├── Imagem: Cloudflare Workers AI, ElectronHub, Pollinations...
   └── Vídeo: CogVideoX Flash (NovAI)
```

Detalhes em [docs/arquitetura.md](docs/arquitetura.md).

## Como rodar

Pré-requisitos: Docker + Docker Compose e um gateway compatível com OpenAI (ou uma chave da OpenAI/OpenRouter).

```bash
git clone https://github.com/Eduardrj/edsystems-ia-portal.git
cd edsystems-ia-portal
cp .env.example .env   # preencha OPENAI_API_KEY e ajuste a URL do gateway
docker compose up -d
```

A interface sobe em `http://localhost:3002`. O primeiro usuário cadastrado vira administrador.

Na VPS, o script [scripts/instalar-vps.sh](scripts/instalar-vps.sh) faz o clone, gera o `.env` a partir do arquivo de conexão do gateway e sobe o container.

## Estrutura

| Pasta | Conteúdo |
|---|---|
| `docker-compose.yml` | Serviço do Open WebUI |
| `.env.example` | Variáveis de ambiente (sem segredos) |
| `docs/` | Arquitetura, decisões e roadmap |
| `tools/` | Ferramentas Python para o Open WebUI (ex.: geração de vídeo) |
| `scripts/` | Instalação e manutenção na VPS |

## Roadmap

- [x] Portal no ar ligado ao gateway de LLMs gratuitas
- [x] Publicado em https://ia.edsystems.com.br (Traefik + Let's Encrypt)
- [x] Geração de imagem dentro do chat (12 ferramentas, 17/12/2026)
- [x] Ferramenta de vídeo (CogVideoX Flash via NovAI, testada 17/12/2026)
- [ ] Agentes prontos: atendimento WhatsApp, conteúdo para redes sociais, EAD
- [ ] Base de conhecimento (RAG) por cliente
- [ ] Planos e controle de acesso por cliente

## Licenças

Este repositório é MIT. O Open WebUI tem licença própria (BSD-3 com cláusula de marca: acima de 50 usuários, manter a marca ou licenciar). Os modelos são dos respectivos provedores, usados nos tiers gratuitos.
