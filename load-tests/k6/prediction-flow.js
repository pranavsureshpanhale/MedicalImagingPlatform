import http from "k6/http";
import { check, sleep } from "k6";

export const options = {
  stages: [
    { duration: "30s", target: 20 },
    { duration: "1m", target: 50 },
    { duration: "30s", target: 0 },
  ],
  thresholds: {
    http_req_failed: ["rate<0.05"],
    http_req_duration: ["p(95)<1200"],
  },
};

export default function () {
  const gateway = __ENV.GATEWAY_URL || "http://localhost:8080";
  const response = http.get(`${gateway}/actuator/health`);
  check(response, {
    "gateway healthy": (res) => res.status === 200,
  });
  sleep(1);
}

