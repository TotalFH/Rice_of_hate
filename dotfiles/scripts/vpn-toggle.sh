#!/bin/sh
# Вкл/выкл sing-box. Без пароля работает после добавления правила в /etc/sudoers.d/sing-box
if ip link show sbtun >/dev/null 2>&1; then
    sudo -n /usr/bin/rc-service sing-box stop
else
    sudo -n /usr/bin/rc-service sing-box start
fi
