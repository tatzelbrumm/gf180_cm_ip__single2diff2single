#!/bin/bash
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
#
# Repairs a gf180mcuD cloud container whose setup script lost its apt step (g1-klayout-flow, 2026-12-01).
#
# Symptom: /foss/setup.log shows "503 Service Unavailable" from archive.ubuntu.com, then "E: Unable to locate package
# tcl", "SRC_APT_FAILED", "MAGIC_FAILED", "NETGEN_FAILED". Then:
#   - `klayout` is missing (only the pip module exists: no Ruby, so the PDK's DRC/LVS decks cannot run);
#   - magic, netgen and xschem fail with "libtcl8.6.so: cannot open shared object file";
#   - magic is the old 8.3.685, which refuses the PDK's tech file ("requires magic-8.3.693": `tech name` says `minimum`).
# Check:  grep -c FAILED /foss/setup.log ; command -v klayout ; magic --version
#
# What this does (as root, about 3 minutes with 4 CPUs), each step skipped if already fine:
#   1. apt: the package list of the setup script plus KLayout's .deb from www.klayout.org. If the Ubuntu mirror still
#      refuses, KLayout is installed without apt (install_klayout_noapt.sh) and Magic/netgen stay broken: rerun later.
#   2. Magic 8.3.706 and netgen 1.5.332 built from source into /foss/tools, as the setup script's src_build does.
# Usage: bash scripts/primitives/env/repair_container.sh
HERE=$(cd "$(dirname "$0")" && pwd)
F=/foss
apt_ok=0
if apt-get update -qq 2>&1 | grep -q "Failed to fetch"; then
  echo "REPAIR: Ubuntu mirror still refuses; trying KLayout without apt"
else
  [ -s /var/tmp/klayout.deb ] || curl -fsSL -o /var/tmp/klayout.deb \
      https://www.klayout.org/downloads/Ubuntu-24/klayout_0.30.12-1_amd64.deb
  apt-get install -y -qq --no-install-recommends /var/tmp/klayout.deb \
    xz-utils tcl tk tcl8.6 tk8.6 libtcl8.6 libtk8.6 libcairo2 libpixman-1-0 libpng16-16t64 libfreetype6 libfontconfig1 \
    libx11-6 libxext6 libxrender1 libxpm4 libxaw7 libxmu6 libxt6t64 libxft2 libxss1 libsm6 libice6 libxcb1 \
    libxcb-shm0 libxcb-render0 libgl1 libglx0 libglvnd0 libopengl0 libglu1-mesa libjpeg-turbo8 libreadline8t64 \
    libtinfo6 libfftw3-double3 libgomp1 libllvm18 libedit2 libxml2 libicu74 libffi8 libzstd1 python3-tk \
    build-essential m4 csh tcl-dev tk-dev libcairo2-dev libx11-dev libncurses-dev libglu1-mesa-dev zlib1g-dev \
    > /var/tmp/repair_apt.log 2>&1 && apt_ok=1 && echo "REPAIR: apt OK"
fi
command -v klayout >/dev/null || bash "$HERE/install_klayout_noapt.sh"
pip install -q --break-system-packages docopt-ng 2>/dev/null   # the PDK's run_lvs.py needs docopt (common rules)

src_build() {
  local tool=$1 tag=$2 oldv=$3 T=${1^^}; local src=/var/tmp/$tool-src old=$F/tools/$tool-$oldv
  [ "$($F/tools/$tool/bin/$tool --version 2>/dev/null | tail -1)" = "$tag" ] && { echo "REPAIR: $tool $tag present"; return 0; }
  rm -rf $src
  git -c advice.detachedHead=false clone -q --depth 1 --branch $tag https://github.com/RTimothyEdwards/$tool $src \
    || { echo "${T}_FAILED fetch ($oldv kept)"; return 1; }
  [ -d $F/tools/$tool ] && [ ! -e $old ] && mv $F/tools/$tool $old
  ( cd $src && ./configure -q --prefix=$F/tools/$tool > /var/tmp/$tool-configure.log 2>&1 \
      && { [ $tool != magic ] || make database/database.h > /dev/null; } \
      && make -s -j"$(nproc)" > /var/tmp/$tool-make.log 2>&1 && make -s install > /var/tmp/$tool-install.log 2>&1 ) \
    && [ "$($F/tools/$tool/bin/$tool --version 2>/dev/null | tail -1)" = "$tag" ] \
    || { echo "${T}_FAILED build ($oldv kept; logs /var/tmp/$tool-*.log)"; tail -20 /var/tmp/$tool-make.log
         rm -rf $F/tools/$tool; [ -d $old ] && mv $old $F/tools/$tool; return 1; }
  rm -rf $src
  echo "REPAIR: ${T} $($F/tools/$tool/bin/$tool --version 2>/dev/null | tail -1)"
}
if [ $apt_ok = 1 ]; then
  src_build magic 8.3.706 8.3.685
  src_build netgen 1.5.332 1.5.324
  for b in $F/tools/{magic,netgen}/bin/*; do ln -sf "$b" /usr/local/bin/; done
fi
echo "REPAIR: klayout $(klayout -v 2>&1 | tail -1); magic $(magic --version 2>&1 | tail -1); netgen $(echo quit | netgen -batch 2>&1 | grep -o 'Netgen [0-9.]*' | head -1)"
