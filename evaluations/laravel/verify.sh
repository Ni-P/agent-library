#!/bin/sh
set -eu
cd "$(dirname "$0")"
case "${1:-}" in
    12|13) major="$1" ;;
    *) echo "Pass 12 or 13" >&2; exit 2 ;;
esac
trial=$(mktemp -d)
trap 'rm -rf "$trial"' EXIT
cp feed.php check.php "$trial/"
cd "$trial"
composer require --no-interaction --no-plugins --no-scripts --no-progress "illuminate/database:^${major}.0"
if php check.php > baseline.log 2>&1; then
    echo "Expected seeded regression to fail" >&2
    exit 1
fi
cat baseline.log
grep -q 'Query budget exceeded' baseline.log
sed "s/Article::where/Article::with('author')->where/" feed.php > fixed.php
mv fixed.php feed.php
php check.php
