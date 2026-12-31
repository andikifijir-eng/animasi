#!/bin/bash
# kunci.sh CMD...   run one heavy job under the lock
until mkdir /d/stick3d/tmp/gpu.lock 2>/dev/null; do sleep 3; done; trap 'rmdir /d/stick3d/tmp/gpu.lock' EXIT; "$@"
