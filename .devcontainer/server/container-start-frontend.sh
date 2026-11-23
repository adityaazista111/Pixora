#!/bin/bash
# shellcheck source=common.sh
# shellcheck disable=SC1091
source /pixora-devcontainer/container-common.sh

export CI=1
log "Preparing Pixora Web Frontend"
log ""
run_cmd pnpm --filter @pixora/sdk install
run_cmd pnpm --filter @pixora/sdk build
run_cmd pnpm --filter @pixora/plugin-sdk install
run_cmd pnpm --filter @pixora/plugin-sdk build
run_cmd pnpm --filter pixora-web install

log "Starting Pixora Web Frontend"
log ""
cd "${PIXORA_WORKSPACE}/web" || (
    log "Pixora Workspace not found"
    exit 1
)

until curl --output /dev/null --silent --head --fail "http://127.0.0.1:${PIXORA_PORT}/api/server/config"; do
    log "Waiting for api server..."
    sleep 1
done

while true; do
    run_cmd pnpm --filter pixora-web exec vite dev --host 0.0.0.0 --port "${DEV_PORT}"
    log "Web crashed with exit code $?.  Respawning in 3s ..."
    sleep 3
done
