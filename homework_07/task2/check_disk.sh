#!/bin/bash

set -ue  

Percents="$1"

if ! [[ "$Percents" =~ ^[0-9]+$ ]] ||
   [[ "$Percents" -lt 1 || "$Percents" -gt 100 ]]; then
    echo "Error: threshold must be between 1 and 100"
    exit 1
fi

Usage=$(df -P / | awk 'NR==2 {gsub(/%/, "", $5); print $5}')

if [[ "$Usage" -gt "$Percents" ]]; then
    echo "$(date '+%Y-%m-%d %H:%M:%S') WARNING: Root filesystem usage is ${Usage}%, exceeding threshold ${Percents}%" >> /var/log/disk.log
fi
