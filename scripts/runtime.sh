# Shared POSIX launcher. The system Python on macOS may predate tomllib.
set -eu
dir=$(CDPATH='' cd -P "$(dirname "$0")" && pwd)
case "${0##*/}" in
    update.sh) entry=update.py ;;
    *) entry=caf.py ;;
esac
for py in "${CAF_PYTHON:-python3}" python3.14 python3.13 python3.12 python3.11 /opt/homebrew/bin/python3; do
    if "$py" -I -B -c 'import tomllib' >/dev/null 2>&1; then
        exec "$py" -I -B "$dir/$entry" "$@"
    fi
done
echo 'CAF için Python 3.11 veya üzeri gerekiyor. CAF_PYTHON ile yorumlayıcı yolunu belirtebilirsiniz.' >&2
exit 1
