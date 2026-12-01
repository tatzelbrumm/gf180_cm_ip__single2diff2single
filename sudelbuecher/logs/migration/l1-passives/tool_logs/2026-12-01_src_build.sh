#!/bin/bash
# src_build of the environment's setup script (parts/pdk-gf180mcuD.sh), unchanged in substance.
F=/foss
src_build() {
  local tool=$1 tag=$2 oldv=$3 T=${1^^}; local src=/var/tmp/$tool-src old=$F/tools/$tool-$oldv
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
  echo "${T}_OK $($F/tools/$tool/bin/$tool --version 2>/dev/null | tail -1)"
}
src_build magic 8.3.706 8.3.685
src_build netgen 1.5.332 1.5.324
for b in $F/tools/{magic,netgen}/bin/*; do ln -sf "$b" /usr/local/bin/; done
