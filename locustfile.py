
        # Token JWT fornecido através de uma variável de ambiente

import os
from dotenv import load_dotenv
from locust import HttpUser, task, between

load_dotenv()


class APIUser(HttpUser):

    # Intervalo entre requisições de cada utilizador
    wait_time = between(1, 3)

    def on_start(self):
        """Inicializa os headers de autenticação."""
        token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIiwidHlwZSI6ImFjY2VzcyIsImV4cCI6MTc5NTUzOTcxMSwiaWF0IjoxNzk1NTIxNzExfQ.Y9EXGzECOs5cL9sc1Fsxa5pogQKr5j2vGpuiBvWx0OE"

        if not token:
            raise RuntimeError(
                "LOCUST_TOKEN não foi definido no ficheiro .env"
            )

        self.headers = {
            "Accept": "application/json",
            "Authorization": f"Bearer {token}",
        }

    def make_request(self, path: str, name: str):
        """Executa uma requisição GET e valida a resposta."""

        with self.client.get(
            path,
            headers=self.headers,
            name=name,
            catch_response=True,
        ) as response:

            if response.status_code == 200:
                response.success()

            elif response.status_code == 401:
                response.failure(
                    "401: Token ausente, inválido ou expirado"
                )

            elif response.status_code == 403:
                response.failure(
                    "403: Utilizador sem permissões suficientes"
                )

            else:
                response.failure(
                    f"Resposta inesperada: HTTP {response.status_code}"
                )

    @task
    def get_building(self):
        self.make_request(
            "/master/building/get/1",
            "GET /master/building/get/1"
        )

    @task
    def list_apartments(self):
        self.make_request(
            "/api/apartment/list?database_name=building",
            "GET /api/apartment/list"
        )

    @task
    def list_categories(self):
        self.make_request(
            "/api/category/list?database_name=building",
            "GET /api/category/list"
        )

    @task
    def list_clients(self):
        self.make_request(
            "/api/client/list?database_name=building",
            "GET /api/client/list"
        )

    @task
    def list_members(self):
        self.make_request(
            "/api/member/list?database_name=building",
            "GET /api/member/list"
        )

    @task
    def list_visitors(self):
        self.make_request(
            "/api/visitor/list?database_name=building",
            "GET /api/visitor/list"
        )

