#!/bin/bash
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
#
# Installs the KLayout 0.30.12 command-line binary (klayout -b, strmrun, strmxor, ...) without apt.
#
# Why: the environment's setup script installs KLayout's Ubuntu .deb with apt, together with Tcl/Tk. On 2026-12-01
# the Ubuntu mirror answered 503/504 at container start (/foss/setup.log: "E: Unable to locate package tcl"), so the
# container had only the pip module `klayout` (no Ruby, so the PDK's DRC and LVS decks cannot run) and no libtcl8.6
# (magic, netgen and xschem do not start). This script gets the binary working from sources the proxy does serve:
#   - the .deb itself from www.klayout.org (the same file the setup script downloads), unpacked with dpkg -x;
#   - Qt 5.15.2 from the PyPI wheel PyQt5-Qt5 (only its shared libraries are used);
#   - libgit2 1.7.2 from the PyPI wheel pygit2 1.14.1 (cp312, only its bundled libraries are used);
#   - Ruby 3.2 from the image's /opt/ruby-3.2.6 (any libruby.so.3.2 found under /opt works);
#   - an empty stub for libpulse-mainloop-glib.so.0 (linked by Qt5Multimedia, which uses none of its symbols here).
# Result: /usr/local/bin/klayout (wrapper; sets LD_LIBRARY_PATH and QT_QPA_PLATFORM=offscreen without a display),
# /usr/lib/klayout (the binary's RUNPATH), /opt/klayout-0.30.12. Idempotent: does nothing if `klayout -b` already runs Ruby.
# Usage: bash scripts/primitives/env/install_klayout_noapt.sh     (as root; about 1 minute)
# The normal repair (apt working again) is scripts/env/repair_setup.sh on branch migration.
set -e
V=0.30.12; R=/opt/klayout-$V; W=/var/tmp/klayout-noapt
if command -v klayout >/dev/null 2>&1 && echo 'puts "RUBY_OK"' > /var/tmp/.kl_t.rb \
   && klayout -b -r /var/tmp/.kl_t.rb 2>/dev/null | grep -q RUBY_OK; then
  echo "klayout already works: $(klayout -v)"; exit 0
fi
mkdir -p $W/deb $W/whl $W/x $R/bin $R/rt
[ -s $W/klayout.deb ] || curl -fsSL -o $W/klayout.deb https://www.klayout.org/downloads/Ubuntu-24/klayout_${V}-1_amd64.deb
dpkg -x $W/klayout.deb $W/deb
pip download --quiet --no-deps --only-binary=:all: --python-version 3.12 \
  --platform manylinux_2_17_x86_64 --platform manylinux2014_x86_64 \
  "PyQt5-Qt5==5.15.2" "pygit2==1.14.1" -d $W/whl
for f in $W/whl/*.whl; do python3 -m zipfile -e "$f" $W/x/; done
RUBYLIB=$(ls /opt/ruby-3.2*/lib/libruby.so.3.2 /opt/rbenv/versions/3.2*/lib/libruby.so.3.2 2>/dev/null | head -1)
[ -n "$RUBYLIB" ] || { echo "no libruby.so.3.2 under /opt: KLayout's DRC/LVS decks need Ruby 3.2"; exit 1; }
rm -rf /usr/lib/klayout; cp -a $W/deb/usr/lib/klayout /usr/lib/
cp -a $W/deb/usr/bin/* $R/bin/
rm -rf $R/rt/qt $R/rt/git; cp -a $W/x/PyQt5/Qt5/lib $R/rt/qt; cp -a $W/x/pygit2.libs $R/rt/git
ln -sf $R/rt/git/$(cd $R/rt/git && ls libgit2-*.so.1.7*) $R/rt/libgit2.so.1.7
ln -sf $RUBYLIB $R/rt/libruby-3.2.so.3.2
echo "/* empty stub: Qt5Multimedia links libpulse-mainloop-glib, KLayout uses none of its symbols */" > $W/stub.c
gcc -shared -fPIC -o $R/rt/libpulse-mainloop-glib.so.0 -Wl,-soname,libpulse-mainloop-glib.so.0 $W/stub.c
for b in $(ls $R/bin); do
  cat > /usr/local/bin/$b <<WRAP
#!/bin/sh
# wrapper made by scripts/primitives/env/install_klayout_noapt.sh: KLayout $V without apt
R=$R
export LD_LIBRARY_PATH=\$R/rt:\$R/rt/qt:\$R/rt/git\${LD_LIBRARY_PATH:+:\$LD_LIBRARY_PATH}
[ -z "\$DISPLAY" ] && export QT_QPA_PLATFORM=\${QT_QPA_PLATFORM:-offscreen}
exec \$R/bin/$b "\$@"
WRAP
  chmod +x /usr/local/bin/$b
done
echo 'puts "ruby #{RUBY_VERSION}"' > $W/t.rb; echo 'import sys; print("python", sys.version.split()[0])' > $W/t.py
klayout -v; klayout -b -r $W/t.rb; klayout -b -r $W/t.py
rm -rf $W/deb $W/x
