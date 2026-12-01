#!/bin/bash
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
#
# Repairs a cloud container whose environment setup ran while archive.ubuntu.com answered 503 (2026-12-01):
# /foss/setup.log then shows SRC_APT_FAILED, MAGIC_FAILED, NETGEN_FAILED, and no APT_OK / CACE_OK. Consequences:
# no KLayout binary, no Tcl/Tk (magic, netgen, xschem do not start), the old Magic 8.3.685 (refuses the PDK tech
# file), the old netgen 1.5.324, no CACE. This script reruns exactly those steps of the environment's setup script
# (tatzelbrumm/claude-cloud-config, parts/main.sh and parts/pdk-gf180mcuD.sh). Idempotent. Run as root:
#   bash scripts/env/repair_setup.sh            (log: /foss/repair.log, about 2 to 4 minutes)
set -u
export DEBIAN_FRONTEND=noninteractive
F=/foss; L=$F/repair.log; t0=$(date +%s)
ok()  { echo "$1_OK $(( $(date +%s) - t0 ))s" | tee -a $L; }
bad() { echo "$1_FAILED" | tee -a $L; }
MAGIC_TAG=8.3.706; NETGEN_TAG=1.5.332
{
  [ -s /var/tmp/klayout.deb ] || curl -fsSLo /var/tmp/klayout.deb \
      https://www.klayout.org/downloads/Ubuntu-24/klayout_0.30.12-1_amd64.deb
  apt-get update -qq && apt-get install -y -qq --no-install-recommends /var/tmp/klayout.deb \
    xz-utils tcl tk tcl8.6 tk8.6 libtcl8.6 libtk8.6 libcairo2 libpixman-1-0 libpng16-16t64 libfreetype6 libfontconfig1 \
    libx11-6 libxext6 libxrender1 libxpm4 libxaw7 libxmu6 libxt6t64 libxft2 libxss1 libsm6 libice6 libxcb1 \
    libxcb-shm0 libxcb-render0 libgl1 libglx0 libglvnd0 libopengl0 libglu1-mesa libjpeg-turbo8 libreadline8t64 \
    libtinfo6 libfftw3-double3 libgomp1 libllvm18 libedit2 libxml2 libicu74 libffi8 libzstd1 python3-tk \
    build-essential m4 csh tcl-dev tk-dev libcairo2-dev libx11-dev libncurses-dev libglu1-mesa-dev zlib1g-dev \
    && ok APT || bad APT
} >> $L 2>&1
build() {  # build <tool> <tag>: github.com/RTimothyEdwards/<tool> into $F/tools/<tool>, unless already at <tag>
  local tool=$1 tag=$2 src=/var/tmp/$1-src
  [ "$($F/tools/$tool/bin/$tool --version 2>/dev/null | tail -1)" = "$tag" ] && { ok ${tool^^}_ALREADY; return 0; }
  rm -rf $src; git -c advice.detachedHead=false clone -q --depth 1 --branch $tag https://github.com/RTimothyEdwards/$tool $src \
    || { bad "${tool^^} fetch"; return 1; }
  [ -d $F/tools/$tool ] && [ ! -e $F/tools/$tool-old ] && mv $F/tools/$tool $F/tools/$tool-old
  ( cd $src && ./configure -q --prefix=$F/tools/$tool > /var/tmp/$tool-configure.log 2>&1 \
      && { [ $tool != magic ] || make database/database.h > /dev/null; } \
      && make -s -j"$(nproc)" > /var/tmp/$tool-make.log 2>&1 && make -s install > /var/tmp/$tool-install.log 2>&1 ) \
    && [ "$($F/tools/$tool/bin/$tool --version 2>/dev/null | tail -1)" = "$tag" ] \
    && { ok ${tool^^}; rm -rf $src; } \
    || { bad "${tool^^} build (logs /var/tmp/$tool-*.log)"; rm -rf $F/tools/$tool; mv $F/tools/$tool-old $F/tools/$tool; return 1; }
}
build magic $MAGIC_TAG >> $L 2>&1
build netgen $NETGEN_TAG >> $L 2>&1
( python3.12 -m pip install -q --break-system-packages --ignore-installed blinker cace==2.11.0 && cace --version \
  && ok CACE || bad CACE ) >> $L 2>&1
pip install -q --break-system-packages docopt-ng >> $L 2>&1 && ok DOCOPT
for b in $F/tools/{xschem,magic,netgen,ngspice,openvaf}/bin/* $F/tools/sak/sak-*; do ln -sf "$b" /usr/local/bin/; done
echo "--- versions" | tee -a $L
{ klayout -b -v; echo "magic $(magic --version)"; echo "netgen $(timeout 20 $F/tools/netgen/bin/netgen --version 2>/dev/null </dev/null | tail -1)"; timeout 20 xschem --version 2>&1 </dev/null | head -1; cace --version; \
  echo 'puts ok; quit -noprompt' | timeout 30 magic -dnull -noconsole -rcfile $F/pdks/gf180mcuD/libs.tech/magic/gf180mcuD.magicrc \
  2>&1 | tail -1 | sed 's/^/magic+PDK tech: /'; } 2>&1 | tee -a $L
echo "REPAIR_DONE $(( $(date +%s) - t0 ))s" | tee -a $L
