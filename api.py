# CLASS API TOOLKIT
# DEV NAME: SAULO YAMADE
# DATE: 20260527
# - CLASS: ApiToolkit
# -- Methods API: 
#   --- get
#   --- post
#   --- put
#   --- delete

import requests

class ApiToolkit:
    """Ferramenta para facilitar requisições HTTP (GET, POST, PUT)"""

    def __init__(self, base_url: str = "", headers: dict = None):
        self.base_url = base_url
        self.headers = headers or {}
        # Exemplo: Já deixa configurado que aceitamos JSON
        if "Content-Type" not in self.headers:
            self.headers["Content-Type"] = "application/json"
        
    def _get_full_url(self, endpoint: str):
        """Une a base_url com o endpoint"""
        return f"{self.base_url.rstrip('/')}/{endpoint.lstrip('/')}"

    def get(self, endpoint: str, params: dict = None):
        """Realiza uma requisição GET"""
        url = self._get_full_url(endpoint)
        try:
            response = requests.get(url, headers=self.headers, params=params)
            response.raise_for_status() # Levanta erro se o status for 4xx ou 5xx
            return response.json()
        except requests.exceptions.RequestException as e:
            return {"error": str(e), "status_code": getattr(e.response, 'status_code', None)}
    
    def post(self, endpoint: str, data: dict = None):
        """Realiza uma requisição POST"""
        url = self._get_full_url(endpoint)
        try:
            response = requests.post(url, headers=self.headers, json=data)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            return {"error": str(e)}
    
    def put(self, endpoint: str, data: dict = None):
        """Realiza uma requisição PUT"""
        url = self._get_full_url(endpoint)
        try:
            response = requests.put(url, headers=self.headers, json=data)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            return {"error": str(e)}
    
    def delete(self, endpoint: str, params: dict = None):
        """Realiza uma requisição DELETE"""
        url = self._get_full_url(endpoint)
        try:
            response = requests.delete(url, headers=self.headers, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            return {"error": str(e), "status_code": getattr(e.response, 'status_code', None)}