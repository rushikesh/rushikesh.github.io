#!/bin/bash
# Installs the Jekyll gems into ./vendor/bundle (nothing is installed system-wide).
cd "$(dirname "$0")/.." || exit 1
export PATH="/opt/homebrew/opt/ruby/bin:$PATH"
# This Mac's Xcode is partly updated, so use the Command Line Tools and the SDK's C++ headers.
CLT=/Library/Developer/CommandLineTools
if [ -d "$CLT" ]; then
  export DEVELOPER_DIR=$CLT
  export CPLUS_INCLUDE_PATH=$CLT/SDKs/MacOSX.sdk/usr/include/c++/v1
fi
bundle config set --local path vendor/bundle
bundle install --jobs 6
