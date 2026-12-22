# A small Linux server that plays payout-01.
FROM ubuntu:24.04
ARG WAZUH_VERSION

# What a server needs: remote login (ssh), a log writer (rsyslog) and admin rights on request (sudo)
RUN apt-get update \
 && apt-get install -y --no-install-recommends \
      auditd ca-certificates curl diffutils gpg iproute2 openssh-client openssh-server procps rsyslog sudo \
 && rm -rf /var/lib/apt/lists/*

# The Wazuh agent, from Wazuh's own package shop
RUN curl -fsSL https://packages.wazuh.com/key/GPG-KEY-WAZUH | gpg --dearmor -o /usr/share/keyrings/wazuh.gpg \
 && echo "deb [signed-by=/usr/share/keyrings/wazuh.gpg] https://packages.wazuh.com/4.x/apt/ stable main" \
      > /etc/apt/sources.list.d/wazuh.list \
 && apt-get update \
 && apt-get install -y --no-install-recommends "wazuh-agent=${WAZUH_VERSION}-1" \
 && rm -rf /var/lib/apt/lists/*

# A container has no kernel log of its own, so the log writer doesn't look for one
RUN sed -i '/imklog/s/^/#/' /etc/rsyslog.conf

# Write every line in full, even when the same thing happens again and again
RUN sed -i 's/RepeatedMsgReduction on/RepeatedMsgReduction off/' /etc/rsyslog.conf

# An administrator and a service account
RUN useradd --create-home --shell /bin/bash maja \
 && useradd --create-home --shell /bin/bash svc-payout

# Maja may use administrator rights; the service account may not
RUN echo 'maja ALL=(ALL) NOPASSWD: ALL' > /etc/sudoers.d/maja \
 && chmod 440 /etc/sudoers.d/maja

# Tonight's payouts. They belong to the service that pays them out
COPY --chown=svc-payout:svc-payout payouts/ /srv/payouts/

# The orders for the audit system, and an empty book for its records
COPY audit/lindqvist.rules /etc/audit/rules.d/lindqvist.rules
RUN touch /var/log/audit/audit.log

# An empty book for replayed nights
RUN mkdir /var/log/lindqvist && touch /var/log/lindqvist/replay.log

COPY start.sh /start.sh
CMD ["bash", "/start.sh"]
