#!/usr/bin/env bash
set -euo pipefail

python3 -m pip install --upgrade pip
python3 -m pip install buildozer cython
buildozer -v android debug

echo "APK должен появиться в папке bin/"
