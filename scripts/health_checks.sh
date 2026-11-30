#!/bin/bash

echo "===== EC2 SERVER HEALTH CHECK ====="

echo ""
echo "--- Server Uptime & Load ---"
uptime

echo ""
echo "--- Memory Usage ---"
free -h

echo ""
echo "--- Disk Usage ---"
df -h /

echo ""
echo "--- Docker Container Status ---"
docker ps -a

echo ""
echo "--- Website HTTP Status ---"
curl -I http://localhost
