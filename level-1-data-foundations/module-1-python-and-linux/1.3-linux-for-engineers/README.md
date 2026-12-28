# 1.3 Server Setup Script

A small Bash project that creates a Linux service user, configures an application directory and environment variables, and performs a basic health check.

## Run
Use a dedicated Ubuntu VM or WSL Ubuntu instance, not a production server. In VS Code open this folder using WSL, then use the Linux terminal:

```bash
set -o pipefail
sudo bash setup.sh 2>&1 | tee execution.log
```

The script creates `capstone_service` (non-login system account) and `/opt/fde-capstone`. It writes `app.env` with non-secret settings. Run it again to repeat the checks. Use a fresh environment where these names are not already used for another purpose. No Python packages or cloud account required.

## Topics
- File system: mkdir, ls, /opt, app.env
- Users and permissions: id, useradd, chown, chmod, runuser
- Process monitoring: ps (PID, user, command)
- Shell scripting: variables, if, exit, commands, set -euo pipefail
- Environment variables: export (available to child processes during execution); app.env persists settings but does not automatically load them.
- Health check: stat verifies modes, runuser checks service-user access, df reports disk space, ps reports processes.

Directory mode 750: owner rwx, group r-x, others no access. File mode 640: owner rw-, group r--, others no access.

This is a setup health check, not an HTTP or application-service uptime check. No daemon is installed. Disk usage and processes are reported, not evaluated against thresholds.

## Evidence
`execution.log` records an actual test in an isolated Linux container. Run on your own fresh VM or WSL and regenerate the log for submission. The official fresh-VM assessment is not replaced by the container test.
