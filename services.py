from typing import Optional, Dict, Any
import pandas as pd
import requests
from config import API_BASE_URL


class ApiService:
    @staticmethod
    def upload_excel(file_bytes: bytes, filename: str) -> Dict[str, Any]:
        """Envía el archivo Excel al endpoint de carga masiva."""
        url = f"{API_BASE_URL}/sales/upload-excel"
        files = {
            "file": (
                filename,
                file_bytes,
                "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            )
        }
        response = requests.post(url, files=files)
        response.raise_for_status()
        return response.json()

    @staticmethod
    def get_monthly_flow(
        min_neto: Optional[float] = None, max_neto: Optional[float] = None
    ) -> pd.DataFrame:
        """Obtiene las métricas del Idiom 1 (Flujo de caja y brecha)[cite: 1]."""
        url = f"{API_BASE_URL}/metrics/monthly-flow"
        params = {}
        if min_neto is not None:
            params["min_neto"] = min_neto
        if max_neto is not None:
            params["max_neto"] = max_neto

        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        return pd.DataFrame(data) if data else pd.DataFrame()

    @staticmethod
    def get_client_risk_matrix(
        min_neto: Optional[float] = None, max_neto: Optional[float] = None
    ) -> pd.DataFrame:
        """Obtiene las métricas del Idiom 2 (Scatterplot de Riesgo)[cite: 1]."""
        url = f"{API_BASE_URL}/clients/risk-matrix"
        params = {}
        if min_neto is not None:
            params["min_neto"] = min_neto
        if max_neto is not None:
            params["max_neto"] = max_neto

        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        return pd.DataFrame(data) if data else pd.DataFrame()

    @staticmethod
    def get_operational_density(
        min_neto: Optional[float] = None, max_neto: Optional[float] = None
    ) -> pd.DataFrame:
        """Obtiene las métricas del Idiom 3 (Densidad operacional)[cite: 1]."""
        url = f"{API_BASE_URL}/metrics/operational-density"
        params = {}
        if min_neto is not None:
            params["min_neto"] = min_neto
        if max_neto is not None:
            params["max_neto"] = max_neto

        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        return pd.DataFrame(data) if data else pd.DataFrame()