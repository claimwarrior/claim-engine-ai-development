#!/bin/bash
# REVIEW ONLY: executed only during a separately approved image build, never by this task.
set -euo pipefail
[[ ${1:-} == --approved-image-build && $EUID == 0 ]] || { echo 'Explicit root image-build approval flag required' >&2; exit 2; }
# Versions and CLI archive/checksum must be supplied in the reviewed build environment.
: "${PYTHON_VERSION:?}" "${POPPLER_VERSION:?}" "${TESSERACT_VERSION:?}"
: "${AWSCLI_ZIP:?}" "${AWSCLI_SHA256:?}"
printf '%s  %s\n' "$AWSCLI_SHA256" "$AWSCLI_ZIP" | sha256sum -c -
apt-get update
apt-get install -y "python3=$PYTHON_VERSION" "poppler-utils=$POPPLER_VERSION" "tesseract-ocr=$TESSERACT_VERSION" unzip
unzip -q "$AWSCLI_ZIP" -d /tmp/claim-engine-aws-build
/tmp/claim-engine-aws-build/aws/install --install-dir /opt/aws-cli --bin-dir /usr/local/bin
id claim-engine >/dev/null 2>&1 || useradd --system --no-create-home --shell /usr/sbin/nologin claim-engine
# Install the approved Ubuntu SSM agent separately in the image, verify its package hash,
# and capture its version in image-lock.json before declaring the AMI ready.
install -d -o claim-engine -g claim-engine -m 0700 /var/lib/claim-engine
install -d -o root -g claim-engine -m 0750 /etc/claim-engine
mkdir -p /etc/systemd/journald.conf.d
cat > /etc/systemd/journald.conf.d/claim-engine.conf <<'CONFIG'
[Journal]
SystemMaxUse=100M
MaxRetentionSec=14day
CONFIG
# No filesystem is formatted and no service or schedule is enabled by this script.
