#!/usr/bin/env bash
set -euo pipefail

# Run on a dedicated Ubuntu learning VM or WSL instance.
if [[ $EUID -ne 0 ]]; then
    echo 'Run with sudo bash setup.sh' >&2
    exit 1
fi

export APP_USER=capstone_service
export APP_DIR=/opt/fde-capstone
export APP_ENV=development

# Create a service account without interactive login.
if ! id "$APP_USER" >/dev/null 2>&1; then
    useradd --system --user-group --no-create-home --shell /usr/sbin/nologin "$APP_USER"
fi

# Create the application directory and configure access.
mkdir -p "$APP_DIR"
chown "$APP_USER:$(id -gn "$APP_USER")" "$APP_DIR"
chmod 750 "$APP_DIR"

# Save non-secret application settings for future use.
printf 'APP_ENV=%s\nAPP_DIR=%s\n' "$APP_ENV" "$APP_DIR" > "$APP_DIR/app.env"
chown "$APP_USER:$(id -gn "$APP_USER")" "$APP_DIR/app.env"
chmod 640 "$APP_DIR/app.env"

# Health checks: identity, permissions and actual read/write access.
echo '=== Health check ==='
id "$APP_USER"
ls -ld "$APP_DIR"
ls -l "$APP_DIR/app.env"
[[ $(stat -c '%a' "$APP_DIR") == 750 ]]
[[ $(stat -c '%a' "$APP_DIR/app.env") == 640 ]]
runuser -u "$APP_USER" -- test -r "$APP_DIR/app.env"
runuser -u "$APP_USER" -- test -w "$APP_DIR"
echo "Environment: $APP_ENV"
echo '=== Disk space ==='
df -h "$APP_DIR"
echo '=== Running processes (first five entries) ==='
ps -eo pid,user,comm --sort=pid | sed -n '1,6p'
echo 'Health check passed.'
