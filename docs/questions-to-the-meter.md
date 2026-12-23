# Five questions to the meter

Prometheus, http://localhost:9090. It estimates between two readings: good for trends, wrong for exact numbers. Those
are in n8n's book and in the tray `dlq/`.

**1. Is anything coming in at all?**

    sum(increase(n8n_webhook_request_duration_seconds_count{webhook_path="alert"}[1h]))

**2. What does the door answer?** 202 accepted, 200 duplicate, 422 refused.

    sum by (status_code) (increase(n8n_webhook_request_duration_seconds_count{webhook_path="alert"}[1h]))

**3. How long do 95 out of 100 have to wait at the door?**

    histogram_quantile(0.95, sum by (le) (rate(n8n_webhook_request_duration_seconds_bucket{webhook_path="alert"}[15m])))

**4. How many runs break?**

    sum by (status) (increase(n8n_workflow_execution_duration_seconds_count[1h]))

**5. Has n8n been restarted?**

    changes(n8n_process_start_time_seconds[1d])

| Question | Worth a look when | Then we |
|---|---|---|
| 1 | 0 for an hour during the day | check the messenger with `tools/reconcile.py` |
| 2 | many 422 | look into the tray: has a rule changed its form? |
| 2 | many 200 | look for a rule that has gone wild (Lab 20) |
| 3 | three times as long as last month | see what else is running on this computer |
| 4 | any `error` | open the run in n8n |
| 5 | more than 0, and nobody did it | `docker compose logs n8n` around that time |
