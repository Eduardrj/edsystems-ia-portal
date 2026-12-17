# Modelos por tarefa

O seletor do portal não mostra a lista crua do gateway: mostra modelos
prontos por tarefa, com etiqueta de categoria para filtrar.

| Modelo | Categoria | Base no gateway | Para quê |
|---|---|---|---|
| Chat | Chat | `auto:padrao` | Conversa do dia a dia |
| Chat Forte | Chat | `auto:forte` | Raciocínio e análise |
| Rápido | Chat | `auto:leve` | Respostas curtas |
| Código | Código | `auto:forte` | Programação e automações |
| Conteúdo | Conteúdo | `auto:padrao` | Roteiros, legendas e posts |
| Imagem | Imagem | `auto:padrao` + RealVisXL | Geração de imagem realista |
| Vídeo | Vídeo | `auto:padrao` | Roteiros e prompts de vídeo |

Cada modelo personalizado (Workspace > Modelos) carrega seu prompt de
sistema. Imagem usa o engine de imagem do gateway
(`IMAGE_GENERATION_MODEL=realvisxl-5.0`). Vídeo por ferramenta
(`tools/gerador_video.py`) depende da chave do provedor NovAI no gateway.
