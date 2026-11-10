#!/usr/bin/env bash
#
# Launch the Requirements-Wiki dashboard (Docker, no local install needed).
#
#   ./dashboard.sh          build + start, open browser at http://localhost:8080
#   ./dashboard.sh up       same as above
#   ./dashboard.sh down     stop and remove the container
#   ./dashboard.sh logs     follow container logs
#   ./dashboard.sh rebuild  force a clean rebuild, then start
#   ./dashboard.sh local    run Flask directly (no Docker) at http://localhost:8000;
#                           Ctrl+C stops it
#   ./dashboard.sh clean    remove what can be rebuilt: container, image, .venv,
#                           __pycache__, .DS_Store. Never wiki/, raw/ or settings.
#
# The dashboard stops itself a few seconds after you close its browser tab/window
# (DR-022), so it won't linger as an orphan. `down` stays available to remove a
# stopped container or stop a still-running one manually. `local` is a fallback
# for machines where Docker will not start (e.g. a workshop laptop).
#
# Each vault gets its own Compose project (see project_name below), so two
# vaults on one machine never touch each other's container. Only the host port
# is shared: run a second one at the same time with DASH_PORT=8081.
#
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
COMPOSE_FILE="$ROOT/_system/apps/dashboard/compose.yaml"
DASH_PORT="${DASH_PORT:-8080}"
export DASH_PORT
URL="http://localhost:$DASH_PORT"
LOCAL_URL="http://localhost:8000"

# Compose project for this vault: its folder name plus a short hash of its
# path, e.g. `systems42-meta-1a2b3c`. A fixed name would be shared by every
# vault spawned from this product, and bringing one up would recreate (and
# thereby destroy) another's container. Override with DASH_PROJECT=<name>.
project_name() {
  local base hash
  base="$(basename "$ROOT" | tr '[:upper:]' '[:lower:]' | tr -cs 'a-z0-9_' '-' | sed 's/^-//; s/-$//')"
  hash="$(printf '%s' "$ROOT" | cksum | awk '{printf "%06x", $1 % 16777216}')"
  printf 'systems42-%s-%s' "${base:-vault}" "$hash"
}
PROJECT="${DASH_PROJECT:-$(project_name)}"
compose() { docker compose -p "$PROJECT" -f "$COMPOSE_FILE" "$@"; }

# Absolute paths to the mounted layers, consumed by compose.yaml.
export WIKI_DIR="$ROOT/wiki"
export SOURCES_DIR="$ROOT/raw/sources"
export DOCS_DIR="$ROOT/docs"
export METAMODEL_DIR="$ROOT/_system/metamodel"
export NOTATIONS_DIR="$ROOT/_system/notations"
export CONFIG_FILE="$ROOT/_system/wiki.yaml"
export DASHBOARD_CONFIG="$ROOT/_system/dashboard.yaml"
# Docker bind-mounts this single file; if it is missing at `up`, Docker would
# create a *directory* in its place. Make sure it exists first.
[ -f "$DASHBOARD_CONFIG" ] || printf 'hidden: []\n' > "$DASHBOARD_CONFIG"
# Same for the notations folder (a project from before DR-038 has none yet).
mkdir -p "$NOTATIONS_DIR"

# Footer time in the host's zone, not UTC: Docker containers default to UTC.
if [ -z "${TZ:-}" ] && [ -L /etc/localtime ]; then
  TZ="$(readlink /etc/localtime | sed 's#.*/zoneinfo/##')"
fi
export TZ="${TZ:-UTC}"

# Address the QR code points at: the host's LAN IP, not localhost. Override with
# DASH_PUBLIC_URL=http://name.local:8080 when the room has DNS or a tunnel.
lan_ip() {
  if command -v ipconfig >/dev/null 2>&1; then
    ipconfig getifaddr en0 2>/dev/null || ipconfig getifaddr en1 2>/dev/null || true
  elif command -v hostname >/dev/null 2>&1; then
    hostname -I 2>/dev/null | awk '{print $1}' || true
  fi
}
LAN_IP="$(lan_ip 2>/dev/null || true)"

# Open a URL in the default browser (a normal tab is fine — the server stops
# itself when the tab/window is closed, so nothing needs to close the window
# programmatically). See DR-022. Shared by every mode below.
open_browser_at() {
  local url="$1"
  if command -v open >/dev/null 2>&1; then open "$url"
  elif command -v xdg-open >/dev/null 2>&1; then xdg-open "$url"
  fi
}

# Wait (up to ~30 s) until the dashboard actually answers. Opening the browser
# first gives the facilitator a connection-refused page and a manual reload —
# guaranteed on the first run, which builds the venv or the image.
wait_for_url() {
  local url="$1" tries=60
  command -v curl >/dev/null 2>&1 || return 0   # nothing to poll with; don't stall
  while [ "$tries" -gt 0 ]; do
    if curl -sf --max-time 1 -o /dev/null "$url/"; then return 0; fi
    tries=$((tries - 1))
    sleep 0.5
  done
  return 1
}

# `up` fails most often because another vault's dashboard holds the port.
port_hint() {
  echo "✗ Could not start. If port $DASH_PORT is taken (another vault's dashboard?)," >&2
  echo "  pick another: DASH_PORT=$((DASH_PORT + 1)) ./dashboard.sh" >&2
  exit 1
}

cmd="${1:-up}"

# Docker is required for every mode except `local`, which is the escape hatch
# for machines where Docker will not start, and `clean`, which still has local
# files to remove there.
if [ "$cmd" != "local" ] && [ "$cmd" != "clean" ] && ! command -v docker >/dev/null 2>&1; then
  echo "✗ Docker is not installed or not on PATH." >&2
  exit 1
fi

case "$cmd" in
  up)
    export DASH_PUBLIC_URL="${DASH_PUBLIC_URL:-http://${LAN_IP:-localhost}:$DASH_PORT}"
    compose up --build -d || port_hint
    wait_for_url "$URL" || echo "… still starting; reload the page if it does not answer."
    echo "✓ Dashboard running at $URL"
    echo "✓ Others in the room: $DASH_PUBLIC_URL (QR on the home page, /join to project it)"
    open_browser_at "$URL"
    ;;
  rebuild)
    export DASH_PUBLIC_URL="${DASH_PUBLIC_URL:-http://${LAN_IP:-localhost}:$DASH_PORT}"
    compose build --no-cache
    compose up -d || port_hint
    wait_for_url "$URL" || echo "… still starting; reload the page if it does not answer."
    echo "✓ Dashboard rebuilt, running at $URL"
    echo "✓ Others in the room: $DASH_PUBLIC_URL (QR on the home page, /join to project it)"
    open_browser_at "$URL"
    ;;
  down)
    compose down
    echo "✓ Dashboard stopped."
    ;;
  logs)
    compose logs -f
    ;;
  local)
    cd "$ROOT/_system/apps/dashboard"
    fresh_venv=0
    if [ ! -d .venv ]; then
      echo "→ First run: building the virtualenv and installing requirements (~20 s)…"
      python3 -m venv .venv
      fresh_venv=1
    fi
    # Install again whenever requirements.txt changed since the last install
    # (an update or a `make sync` can add a dependency), not only on the first
    # run — otherwise an existing venv starts the new app without it. The
    # stamp lives inside .venv, so deleting the venv resets it too.
    req_sum="$(cksum < requirements.txt)"
    if [ "$(cat .venv/.requirements.cksum 2>/dev/null)" != "$req_sum" ]; then
      [ "$fresh_venv" = 1 ] || echo "→ requirements.txt changed: updating the virtualenv…"
      .venv/bin/pip install -q --disable-pip-version-check -r requirements.txt
      printf '%s\n' "$req_sum" > .venv/.requirements.cksum
    fi
    export WIKI_DIR SOURCES_DIR DOCS_DIR METAMODEL_DIR NOTATIONS_DIR CONFIG_FILE DASHBOARD_CONFIG
    export WIKI_CONFIG="$CONFIG_FILE"
    export RAW_SOURCES_DIR="$SOURCES_DIR"
    export DASH_PUBLIC_URL="${DASH_PUBLIC_URL:-http://${LAN_IP:-localhost}:8000}"
    # Something already answering on the port is most likely a dashboard left
    # running by an earlier `local` run. Without this check the readiness poll
    # below would get its answer and report success for a server that never
    # started.
    if command -v curl >/dev/null 2>&1 && curl -s --max-time 1 -o /dev/null "$LOCAL_URL/"; then
      echo "✗ Port 8000 is already in use — another dashboard still running?" >&2
      echo "  Close its browser tabs (it then stops by itself) or stop it: lsof -ti tcp:8000 | xargs kill" >&2
      exit 1
    fi
    # Start the server first, then open the browser once it actually answers.
    .venv/bin/python app.py &
    server_pid=$!
    # A job started with & in a script ignores Ctrl+C, so Ctrl+C would end only
    # this script and leave the server running (kept alive by any open tab).
    # Stop it whenever the script ends, and turn Ctrl+C into such an end.
    trap 'kill "$server_pid" 2>/dev/null || true' EXIT
    trap 'exit 130' INT
    trap 'exit 143' TERM
    # Wait until it answers — or stop at once if it died, e.g. because a
    # program that does not speak HTTP holds the port (Flask says why above).
    tries=60
    while :; do
      kill -0 "$server_pid" 2>/dev/null || { echo "✗ The dashboard did not start (see the error above)." >&2; exit 1; }
      command -v curl >/dev/null 2>&1 || break           # nothing to poll with; don't stall
      curl -sf --max-time 1 -o /dev/null "$LOCAL_URL/" && break
      tries=$((tries - 1))
      if [ "$tries" -le 0 ]; then echo "… server did not answer yet; reload if the page fails."; break; fi
      sleep 0.5
    done
    echo "✓ Dashboard (local, no Docker) on $LOCAL_URL"
    echo "✓ Others in the room: $DASH_PUBLIC_URL (QR on the home page, /join to project it)"
    open_browser_at "$LOCAL_URL"
    wait "$server_pid" || true
    ;;
  clean)
    # Only what `up` and `local` rebuild. --rmi local takes this wiki's own
    # compose-built image, no other wiki's; no --volumes, the mounts are the content.
    if command -v docker >/dev/null 2>&1 && compose down --rmi local; then
      echo "✓ Container and image removed."
    else
      echo "… Docker not reachable: container and image left in place." >&2
    fi
    rm -rf "$ROOT/_system/apps/dashboard/.venv"
    # Human-owned content and git's own files are not searched at all.
    (cd "$ROOT" && find . \( -path ./.git -o -path ./raw -o -path ./wiki \
        -o -path ./docs -o -path ./sandbox \) -prune \
        -o \( -type d -name __pycache__ -o -type f -name .DS_Store \) -exec rm -rf {} +)
    echo "✓ Removed .venv, __pycache__ and .DS_Store. wiki/, raw/ and settings untouched."
    ;;
  *)
    echo "Unknown command: $cmd" >&2
    echo "Usage: ./dashboard.sh [up|down|logs|rebuild|local|clean]" >&2
    exit 2
    ;;
esac
