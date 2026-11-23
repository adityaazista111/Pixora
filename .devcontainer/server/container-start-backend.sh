#!/bin/bash
# shellcheck source=common.sh
# shellcheck disable=SC1091
source /pixora-devcontainer/container-common.sh

log "Preparing Pixora Nest API Server"
log ""
export CI=1
run_cmd pnpm --filter pixora install

log "Starting Nest API Server"
log ""
cd "${PIXORA_WORKSPACE}/server" || (
    log "Pixora workspace not found"
    exit 1
)

while true; do
    run_cmd pnpm --filter pixora exec nest start --debug "0.0.0.0:9230" --watch
    log "Nest API Server crashed with exit code $?.  Respawning in 3s ..."
    sleep 3
done
