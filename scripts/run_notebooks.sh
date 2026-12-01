#!/usr/bin/env bash
# Execute every notebook under notebooks/ with nbconvert.
# Default: non-destructive smoke check (outputs go to a temporary directory).
# --inplace: refresh the committed notebooks with freshly rendered outputs.
# Any execution error stops the loop immediately.
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
NOTEBOOKS_DIR="$ROOT_DIR/notebooks"

mode="temp"
case "${1:-}" in
    "")
        ;;
    --inplace)
        mode="inplace"
        ;;
    -h|--help)
        echo "Usage: bash scripts/run_notebooks.sh [--inplace]"
        echo "  (default)  execute notebooks; write outputs to a temporary directory"
        echo "  --inplace  execute notebooks; overwrite the committed notebooks"
        exit 0
        ;;
    *)
        echo "Unknown option: $1" >&2
        echo "Usage: bash scripts/run_notebooks.sh [--inplace]" >&2
        exit 2
        ;;
esac

if [[ "$mode" == "temp" ]]; then
    OUTPUT_DIR="$(mktemp -d)"
    echo "Smoke outputs will be written to: $OUTPUT_DIR (temporary, not committed)"
else
    OUTPUT_DIR="$NOTEBOOKS_DIR"
    echo "Refreshing committed notebook outputs in place."
fi

count=0
while IFS= read -r -d '' notebook; do
    echo "==> Executing ${notebook#"$ROOT_DIR"/}"
    if [[ "$mode" == "inplace" ]]; then
        python -m nbconvert --to notebook --execute --inplace "$notebook" \
            || { echo "FAILED: $notebook" >&2; exit 1; }
    else
        python -m nbconvert --to notebook --execute \
            --output-dir "$OUTPUT_DIR" "$notebook" \
            || { echo "FAILED: $notebook" >&2; exit 1; }
    fi
    count=$((count + 1))
done < <(find "$NOTEBOOKS_DIR" -type f -name '*.ipynb' -print0 | sort -z)

echo "Executed $count notebook(s) successfully."
