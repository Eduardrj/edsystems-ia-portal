#!/usr/bin/env bash
# Instala/atualiza o edsystems IA Portal na VPS.
# Uso: bash scripts/instalar-vps.sh
set -euo pipefail

DIR="${PORTAL_DIR:-$HOME/edsystems-ia-portal}"
REPO="https://github.com/Eduardrj/edsystems-ia-portal.git"

if [ -d "$DIR/.git" ]; then
  git -C "$DIR" pull --ff-only
else
  git clone "$REPO" "$DIR"
fi
cd "$DIR"

if [ ! -f .env ]; then
  cp .env.example .env
  # Aproveita a chave unificada do gateway já guardada na VPS, sem imprimir o valor
  if [ -f "$HOME/freellm-conexao.txt" ]; then
    KEY="$(grep -o 'freellmapi-[A-Za-z0-9_-]*' "$HOME/freellm-conexao.txt" | head -n1 || true)"
    if [ -n "${KEY:-}" ]; then
      sed -i "s|^OPENAI_API_KEY=.*|OPENAI_API_KEY=$KEY|" .env
      echo "Chave do gateway aplicada ao .env (valor não exibido)."
    fi
  fi
  chmod 600 .env
fi

docker compose up -d
docker compose ps
echo "Portal subindo em http://127.0.0.1:${WEBUI_PORT:-3002} (proxy reverso publica o subdomínio)."
