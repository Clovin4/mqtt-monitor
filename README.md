# 🛰 MQTT Monitor Stack (Telegraf + Prometheus + Loki + Grafana)

This project is a lightweight MQTT monitoring setup using:

- **Mosquitto** – MQTT broker
- **Telegraf** – Ingests MQTT, converts to metrics and logs
- **Prometheus** – Scrapes metrics from Telegraf
- **Loki** – Ingests raw logs from Telegraf
- **Grafana** – Central UI for querying/logging/visualization

---

## 🚀 Localhost Links

| Service     | URL                                 | Description                        |
|-------------|--------------------------------------|------------------------------------|
| **Grafana** | [http://localhost:3000](http://localhost:3000) | Dashboards & Logs viewer           |
| **Prometheus** | [http://localhost:9090](http://localhost:9090) | Raw metrics exploration             |
| **Loki API** | [http://localhost:3100](http://localhost:3100) | Loki log ingestion (API only)      |
| **Telegraf Metrics** | [http://localhost:9273/metrics](http://localhost:9273/metrics) | Prometheus scrape target |
| **Mosquitto** | MQTT at `tcp://localhost:1883`     | Broker for MQTT messages           |

---

## 🔧 Usage

### 1. 🔌 Start the stack

```bash
docker-compose up -d
