"""Modelos de respuesta del servicio AI Financial Report Analyzer."""
from pydantic import BaseModel, Field


class FinancialAnalysisResponse(BaseModel):
    """Respuesta del endpoint principal."""

    analysis: str = Field(..., description="Métricas, tendencias y resumen estructurado.")
