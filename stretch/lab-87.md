# Lab 87, Stretch: which workflow is the slowest one?

```text
(
  sum by (workflow_id) (n8n_workflow_execution_duration_seconds_sum)
  / sum by (workflow_id) (n8n_workflow_execution_duration_seconds_count)
)
* on (workflow_id) group_left(workflow_name) n8n_workflow_info
```

`n8n_workflow_info` always has the value 1. So multiplying by it changes nothing about the time. It's only there to hang
a name on the number: `on (workflow_id)` says how the two fit together, and `group_left(workflow_name)` says what is
carried over.

For once, a bare counter is fine here. Sum and count begin at 0 together, so their quotient is an honest average since
the last start. If you only want the last hour, put `increase(…[1h])` around both of them.
