#!/bin/bash
# Preview the site at http://localhost:4000
cd "$(dirname "$0")/.." || exit 1
export PATH="/opt/homebrew/opt/ruby/bin:$PATH"
exec bundle exec jekyll serve --port 4000 "$@"
