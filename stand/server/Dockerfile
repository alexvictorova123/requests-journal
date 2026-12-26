# Учебный "сервер": Debian с systemd и доступом по SSH
FROM debian:bookworm
RUN apt-get update && apt-get install -y --no-install-recommends \
        systemd systemd-sysv openssh-server python3 sudo ca-certificates iptables \
    && useradd --create-home --shell /bin/bash deploy \
    && echo 'deploy ALL=(ALL) NOPASSWD:ALL' > /etc/sudoers.d/deploy \
    && systemctl enable ssh
COPY start.sh /start.sh
CMD ["sh", "/start.sh"]
