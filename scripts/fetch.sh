#!/bin/sh
# Download the BLS CES federal government employment series into archive/ via
# the keyless BLS API v1 (10 years per request; www.bls.gov and download.bls.gov
# refuse scripted requests). Three series per request, so ten requests in all.
set -e
cd "$(dirname "$0")/.."
ua="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
end=$(date +%Y)
for start in $(seq 1939 10 "$end"); do
  stop=$((start + 9))
  curl -fsSL -A "$ua" -H "Content-Type: application/json" \
    -d "{\"seriesid\":[\"CES9091000001\",\"CES9091100001\",\"CES9091912001\"],\"startyear\":\"$start\",\"endyear\":\"$stop\"}" \
    https://api.bls.gov/publicAPI/v1/timeseries/data/ -o "archive/bls-$start.json"
  grep -q REQUEST_SUCCEEDED "archive/bls-$start.json"
  sleep 2
done
