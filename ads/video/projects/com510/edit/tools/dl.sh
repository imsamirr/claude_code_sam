# usage: dl.sh name token [name token ...]  -> gen/clips/<name>.mp4
while [ $# -gt 1 ]; do curl -sL -o "clips/$1.mp4" "https://revana.si/api/mcp/dl?t=$2"; echo "$1 $(ffprobe -v error -show_entries format=duration -of csv=p=0 clips/$1.mp4)"; shift 2; done
