#!/bin/bash
# usage: waitto.sh HH:MM:SS (UTC today) -> sleeps until 5 s after that time
t=$(date -u -d "$(date -u +%F) $1" +%s); s=$((t+5-$(date -u +%s))); [ $s -lt 1 ] && s=1; sleep $s; date -u +%T
