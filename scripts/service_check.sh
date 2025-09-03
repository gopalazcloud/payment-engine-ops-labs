
#!/usr/bin/env bash
# Simple service monitor (for cron)
SERVICE_NAME="${1:-nginx}"

if ! systemctl is-active --quiet "$SERVICE_NAME"; then
  echo "$(date '+%Y-%m-%d %H:%M:%S') - $SERVICE_NAME is down. Restarting..." 
  systemctl start "$SERVICE_NAME"
fi
