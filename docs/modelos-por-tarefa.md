# Modelos por tarefa

O seletor do portal não mostra a lista crua do gateway: mostra modelos
prontos por tarefa (25 modelos configurados em 17/12/2026), com os
modelos base ocultos.

## Imagem (12 modelos, 12 ferramentas ativas)

| Modelo | Ferramenta / provedor no gateway |
|---|---|
| Imagem FLUX Rapido | FLUX.1 schnell (Cloudflare) |
| Imagem FLUX Klein | FLUX.2 Klein (Cloudflare) |
| Imagem FLUX Klein 4B | FLUX.2 Klein 4B (Cloudflare) |
| Imagem FLUX Qualidade | FLUX.2 dev (Cloudflare) |
| Imagem FLUX Flex | FLUX.2 Flex (ElectronHub) |
| Imagem RealVisXL | RealVisXL 5.0 (ElectronHub) |
| Imagem Qwen Image | Qwen Image (ElectronHub) |
| Imagem FLUX Klein Base | FLUX.2 Klein Base (ElectronHub) |
| Imagem CogView | CogView (NovAI) |
| Imagem Lucid Origin | Leonardo Lucid Origin (Cloudflare) |
| Imagem Phoenix | Leonardo Phoenix 1.0 (Cloudflare) |
| Imagem DreamShaper | DreamShaper 8 LCM (Pollinations) |

As ferramentas chamam `POST {OPENAI_API_BASE_URL}/images/generations`
com a chave em `OPENAI_API_KEY` (variáveis de ambiente, sem chave no
código). ElectronHub e NovAI entraram no gateway em 17/12/2026 com
contas gratuitas, sem cartão.

## Chat e código

- Chat Gemini 3.8 Flash, Chat Qwen 3.8 27B, Chat GLM 5.3 Flash
- Código Sonnet, Código Gemini
- Personas mantidas: Conversa, Chat Forte, Código, Conteúdo, Rapido

## Vídeo

- **Video CogVideoX**: geração de verdade pela ferramenta
  `video_cogvideox` (`POST /videos/generations`, modelo
  `cogvideox-flash` via NovAI), testada em 17/12/2026. Limite
  gratuito do provedor: 5 vídeos/dia (429 ao estourar).
- Video Roteiro e Video Prompt Flow: roteiros e prompts.
