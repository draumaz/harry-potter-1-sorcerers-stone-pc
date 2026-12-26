#!/usr/bin/env bash
# Assemble the development tree without adding a remote or changing the source checkout.
set -euo pipefail
if (( $# < 1 || $# > 2 )); then
    echo "Usage: $0 NEW_DIRECTORY [LOCAL_HP2_CHECKOUT]" >&2
    exit 2
fi
port=$(cd -- "$(dirname -- "$0")" && pwd)
base=1f8aa95d0a8dde62eb58de628815d3a07df80428
source_repo=https://github.com/cefege/harry-potter-2-chamber-of-secrets-pc.git
if (( $# == 2 )); then
    source_repo=$(cd -- "$2" && pwd)
fi
mkdir -- "$1"
cd -- "$1"
git init --quiet --initial-branch=hp1
git fetch --quiet --depth=1 "$source_repo" "$base"
git checkout --quiet -B hp1 "$base"
git apply --check "$port/engine.patch"
git apply "$port/engine.patch"
while IFS= read -r file; do
    if [[ -e "$file" || -L "$file" ]]; then
        echo "Unexpected existing file $file" >&2
        exit 1
    fi
    mkdir -p -- "$(dirname -- "$file")"
    cp -- "$port/$file" "$file"
done < "$port/new-files.txt"
git diff --check
echo "HP1 development tree ready in $PWD"
