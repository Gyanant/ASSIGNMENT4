#!/bin/bash

# Check if IP is provided
if [ -z "$1" ]; then
    echo "Usage: $0 <target_ip>"
    exit 1
fi

TARGET=$1
DATE=$(date +%Y-%m-%d)
OUTPUT="scan_${TARGET}_${DATE}.txt"

PORTS=(21 22 80 443 3306)
OPEN_COUNT=0

echo "Scanning $TARGET..." > $OUTPUT
echo "Date: $DATE" >> $OUTPUT
echo "-------------------------" >> $OUTPUT

for PORT in "${PORTS[@]}"; do
    timeout 1 bash -c "echo >/dev/tcp/$TARGET/$PORT" 2>/dev/null

    if [ $? -eq 0 ]; then
        echo "Port $PORT: OPEN" | tee -a $OUTPUT
        ((OPEN_COUNT++))
    else
        echo "Port $PORT: CLOSED" >> $OUTPUT
    fi
done

echo "-------------------------" >> $OUTPUT
echo "Total OPEN ports: $OPEN_COUNT" | tee -a $OUTPUT