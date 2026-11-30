#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."

output="${1:-public}/linkml-modeler"
revision=7cf931295d2191e4a55c69896f482bbc41c7b1d3 # oleanders/linkml-modeler-app v1.3.0
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT

curl -fsSL --retry 3 "https://codeload.github.com/oleanders/linkml-modeler-app/tar.gz/$revision" |
  tar -xz --strip-components=1 -C "$work"
(
  cd "$work"
  export VITE_BASE_URL=./ VITE_DISABLE_GIT=true
  npm exec --yes --package=pnpm@10.34.9 --call '
    pnpm --filter . --filter @linkml-editor/web... install --frozen-lockfile --ignore-scripts &&
    pnpm --filter @linkml-editor/web... run build'
)

dist="$work/packages/web/dist"
test -s "$dist/index.html"
cp "$work/LICENSE" "$dist/"
mkdir -p "$output"
rsync -a --delete "$dist/" "$output/"
