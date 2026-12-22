#!/bin/bash
nol=0

check_root() {
    if [ "$EUID" -ne "$nol" ]; then
        echo "Ошибка"
        exit 1 # чек рут завершает скрипт если вдруг плохо
    fi
}

check_root

echo "Ок"
