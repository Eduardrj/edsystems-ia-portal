"""
title: Imagem FLUX Rápido
author: edsystems
description: Gera imagem com FLUX.1 schnell pelo gateway FreeLLMAPI (rápido, ~4s).
version: 0.1.0
requirements: requests
"""

import os

import requests


class Tools:
    def __init__(self):
        self.base = os.environ.get(
            "OPENAI_API_BASE_URL", "https://freellmapi.srv1767970.hstgr.cloud/v1"
        )
        self.key = os.environ.get("OPENAI_API_KEY", "")
        self.model = "@cf/black-forest-labs/flux-1-schnell"

    def gerar_imagem(self, prompt: str) -> str:
        """
        Gera uma imagem a partir de uma descrição.

        :param prompt: Descrição da imagem, em inglês de preferência.
        :return: Imagem em markdown ou mensagem de erro.
        """
        resp = requests.post(
            f"{self.base}/images/generations",
            headers={"Authorization": f"Bearer {self.key}"},
            json={"model": self.model, "prompt": prompt},
            timeout=300,
        )
        if resp.status_code >= 400:
            return f"Erro {resp.status_code} do gateway: {resp.text[:400]}"
        data = resp.json().get("data", [{}])[0]
        if data.get("url"):
            return f"![imagem gerada]({data['url']})"
        if data.get("b64_json"):
            return f"![imagem gerada](data:image/jpeg;base64,{data['b64_json']})"
        return "O gateway respondeu sem imagem."
