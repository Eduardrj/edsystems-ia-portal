"""
title: Gerador de Vídeo (FreeLLMAPI)
author: edsystems
description: Gera vídeo a partir de texto usando o endpoint /v1/videos/generations do gateway FreeLLMAPI (modelo CogVideoX Flash).
version: 0.1.0
requirements: requests
"""

import base64

import requests
from pydantic import BaseModel, Field


class Tools:
    class Valves(BaseModel):
        GATEWAY_BASE_URL: str = Field(
            default="https://freellmapi.srv1767970.hstgr.cloud/v1",
            description="Base do gateway compatível com OpenAI",
        )
        GATEWAY_API_KEY: str = Field(
            default="",
            description="Chave unificada do gateway (preencher nas configurações da ferramenta)",
        )
        VIDEO_MODEL: str = Field(
            default="cogvideox-flash",
            description="Modelo de vídeo do gateway",
        )

    def __init__(self):
        self.valves = self.Valves()

    def gerar_video(self, prompt: str) -> str:
        """
        Gera um vídeo curto a partir de uma descrição em texto.

        :param prompt: Descrição da cena do vídeo, em inglês de preferência.
        :return: Mensagem com o resultado da geração.
        """
        if not self.valves.GATEWAY_API_KEY:
            return "Configure a chave do gateway nas configurações desta ferramenta."
        resp = requests.post(
            f"{self.valves.GATEWAY_BASE_URL}/videos/generations",
            headers={
                "Authorization": f"Bearer {self.valves.GATEWAY_API_KEY}",
                "Content-Type": "application/json",
            },
            json={"model": self.valves.VIDEO_MODEL, "prompt": prompt},
            timeout=900,
        )
        if resp.status_code >= 400:
            return f"Erro {resp.status_code} do gateway: {resp.text[:500]}"
        ctype = resp.headers.get("Content-Type", "")
        if "video" in ctype or "octet-stream" in ctype:
            b64 = base64.b64encode(resp.content).decode()
            return f"Vídeo gerado ({len(resp.content)} bytes). Data URI: data:video/mp4;base64,{b64[:80]}..."
        return f"Resposta do gateway: {resp.text[:1000]}"
