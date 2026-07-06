import http from "k6/http";
import { check, sleep } from "k6";

export const options = {
  vus: 10,
  duration: "30s",
};

const BASE_URL =
  __ENV.BASE_URL ||
  "https://gex-sample-cloud-972892691668.us-central1.run.app";

export default function () {
  const res = http.get(`${BASE_URL}/api/gex/latest`);

  check(res, {
    "status is 200": (r) => r.status === 200,
    "response time < 2000ms": (r) => r.timings.duration < 2000,
  });

  sleep(1);
}
