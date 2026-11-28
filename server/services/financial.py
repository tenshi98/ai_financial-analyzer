"""Lógica de dominio: Analizador de reportes financieros asistido por IA local (DeepSeek)."""
from server.services.ollama import OllamaClient


class FinancialService:
    """Servicio que construye el prompt y delega la generación en Ollama."""

    FALLBACK = "No analysis available."

    def __init__(self, client: OllamaClient) -> None:
        """Guarda el cliente de Ollama inyectado.

        :param client: Cliente configurado para el modelo local.
        :type client: server.services.ollama.OllamaClient
        """
        self._client = client

    def analyze(self, report: str) -> str:
        """Construye el prompt de dominio y devuelve el texto generado.

        :returns: Respuesta del modelo o el texto de reserva.
        :rtype: str
        """
        full_prompt = (
            f"Analyze the following financial report:\n\n{report}\n\n"
            "Extract key financial metrics, detect trends, and provide a structured summary."
        )
        return self._client.generate(full_prompt, self.FALLBACK)
