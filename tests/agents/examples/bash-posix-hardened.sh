set -euo pipefail
IFS=$'\n\t'
d=$(mktemp -d); trap 'rm -rf "$d"' EXIT
f="$d/a file with spaces"
: > "$f"
[ -e "$f" ] || exit 1
if ( false | true ); then exit 2; fi   # pipefail: a failing stage fails the pipeline
( true | true ) || exit 3
echo OK
