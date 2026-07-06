from locust import HttpUser, task, between


class GEXUser(HttpUser):
    """
    Simulates a user browsing the GEX dashboard APIs.
    """

    wait_time = between(1, 3)

    @task(4)
    def health(self):
        self.client.get("/api/health")

    @task(3)
    def dashboard(self):
        self.client.get("/")

    @task(2)
    def gex_latest(self):
        self.client.get("/api/gex/latest")

    @task(2)
    def trade_ideas(self):
        self.client.get("/api/trade-ideas")

    @task(1)
    def healthz(self):
        self.client.get("/healthz")
