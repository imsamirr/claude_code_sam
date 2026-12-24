#!/bin/bash
# up.sh FILE SIZE FILE_ID PROJECT_ID AMZDATE(e.g. 20261223T235155Z) PARTSIZE SIG1 SIG2 ...   (same plan as Frame's upload_script; last part takes the remainder)
FILE=$1; SIZE=$2; FID=$3; PID=$4; AD=$5; PS=$6; shift 6; N=$#
[ "$(wc -c < "$FILE")" -eq "$SIZE" ] || { echo "abort: size mismatch"; exit 1; }
FAILED=$(mktemp); DAY=${AD%%T*}
put_part() {
  local n=$1 start=$2 len=$3 sig=$4
  local path="parts/file_${FID}/part_${n}"; [ "$N" -eq 1 ] && path="uploads/${FID}/original.mp4"   # a file under about 20 MB comes as ONE part at a different path (seen 2026-12-24)
  local url="https://frameio-uploads-production.s3-accelerate.amazonaws.com/${path}?x-amz-meta-asset_id=${FID}&x-amz-meta-is_realtime_upload=false&x-amz-meta-part_count=${N}&x-amz-meta-part_number=${n}&x-amz-meta-project_id=${PID}&x-amz-meta-resource_id=${FID}&x-amz-meta-resource_type=asset&x-amz-meta-total_parts=${N}&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=AKIAZ5BPIQ3GCS4CLYR2%2F${DAY}%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Date=${AD}&X-Amz-Expires=86400&X-Amz-SignedHeaders=content-type%3Bhost%3Bx-amz-acl&X-Amz-Signature=${sig}"
  tail -c +$((start + 1)) "$FILE" | head -c "$len" | curl -fsS -L --retry 3 -X PUT "$url" -H 'x-amz-acl: private' -H 'Content-Type: video/mp4' --data-binary @- -o /dev/null || echo "$n" >>"$FAILED"
}
i=0
for sig in "$@"; do
  i=$((i+1)); start=$(( (i-1)*PS )); len=$PS; [ $i -eq $N ] && len=$((SIZE-start))
  put_part $i $start $len $sig &
  [ $((i % 4)) -eq 0 ] && wait
done
wait
[ -s "$FAILED" ] && { echo "FAILED parts:"; cat "$FAILED"; exit 1; }
rm -f "$FAILED"; echo "all $N parts uploaded for $FID"
