# From Sigma to Wazuh

There's no ready-made translator from Sigma to Wazuh's XML, so we translate by hand and check the result with
`tools/logtest.py`. The Sigma file is the original; the Wazuh rule is its translation.

| Sigma | Wazuh | Remark |
|---|---|---|
| `logsource: linux / sshd` | `<if_sid>5760</if_sid>` | The parent rule already means "SSH, wrong password" |
| `message\|startswith: 'Failed password for'` | the same parent, 5760 | Not repeated |
| `host: payout-01` | `<hostname>^payout-01$</hostname>` | The machine named in the log line |
| `user\|startswith: 'svc-'` | `<user>^svc-</user>` | Wazuh calls the field `dstuser`, but a rule asks for `user` |
| `not filter_known` | `<srcip negate="yes">` | `negate` turns the condition around |
| `level: medium` | `level="7"` | low 3, medium 7, high 12, critical 15 |
| `tags: attack.t1110.001` | `<mitre><id>T1110.001</id></mitre>` | Checked by `tools/check_attack.py` |

| Sigma rule | Wazuh rule |
|---|---|
| `ssh_failed_password_payout.yml` | 100101 |
