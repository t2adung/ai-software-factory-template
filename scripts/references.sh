#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

case "${1:-}" in
  unit|integration)
    npm --prefix examples/node-react run "test:$1"
    (cd examples/laravel-vue && php vendor/bin/phpunit --testsuite "$1")
    ;;
  coverage)
    (
      cd examples/node-react
      for file in src/controller.js src/quote.js; do
        test -f "$file"
        node --test --experimental-test-coverage --test-coverage-include="$file" \
          --test-coverage-lines="${FACTORY_COVERAGE_MIN:-60}" test/unit.test.js test/integration.test.js
      done
    )
    mkdir -p examples/laravel-vue/coverage
    (cd examples/laravel-vue && XDEBUG_MODE=coverage php vendor/bin/phpunit --coverage-clover coverage/clover.xml)
    python3 scripts/php-coverage.py
    ;;
  browser|responsive|accessibility|performance)
    npx --no-install playwright test --grep "@$1" --output "test-results/$1"
    ;;
  security)
    npm audit --audit-level=high
    npm --prefix examples/node-react audit --audit-level=high
    npm --prefix examples/laravel-vue audit --audit-level=high
    (cd examples/laravel-vue && composer audit --locked)
    ;;
  *)
    printf 'Usage: %s {unit|integration|coverage|browser|responsive|accessibility|performance|security}\n' "$0" >&2
    exit 2
    ;;
esac
