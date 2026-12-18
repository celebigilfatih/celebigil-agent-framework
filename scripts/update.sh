#!/bin/sh
set -eu
case "${1:---dry-run}" in
    --dry-run|--check) action=check ;;
    --verify-release) action=verify-release ;;
    --apply) action=apply ;;
    --auto) action=auto ;;
    --enable) action=enable ;;
    --disable) action=disable ;;
    --status) action=status ;;
    *) echo "Kullanım: update.sh [--dry-run|--apply|--status|--verify-release]" >&2; exit 2 ;;
esac
[ "$#" -le 1 ] || exit 2
set -- "$action"
. "$(dirname "$0")/runtime.sh"
