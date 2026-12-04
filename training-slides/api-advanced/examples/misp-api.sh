# Source this file in Bash to use the workshop's REST client.
misp_api() {
    local method="$1" path="$2"
    shift 2
    curl --silent --show-error --fail-with-body \
        --connect-timeout 5 --max-time 60 \
        --request "$method" \
        --header "Authorization: ${MISP_KEY:?set MISP_KEY}" \
        --header "Accept: ${MISP_ACCEPT:-application/json}" \
        --header 'Content-Type: application/json' \
        "${MISP_URL%/}${path}" "$@"
}
