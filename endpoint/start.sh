#!/usr/bin/env bash
# Starts the services of payout-01, and then keeps showing the agent's log.
set -eu

# The agent's settings and its enrolment password
install -o root -g wazuh -m 640 /lindqvist/ossec.conf /var/ossec/etc/ossec.conf
install -o root -g wazuh -m 640 /dev/null /var/ossec/etc/authd.pass
echo "$ENROLL_PASSWORD" > /var/ossec/etc/authd.pass

# The log writer first, so nothing gets lost
rm -f /run/rsyslogd.pid
rsyslogd

# Remote login, with keys made for this machine only
mkdir -p /run/sshd
ssh-keygen -A
/usr/sbin/sshd

/var/ossec/bin/wazuh-control start
exec tail -n 20 -F /var/ossec/logs/ossec.log
