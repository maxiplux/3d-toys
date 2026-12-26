# SPDX-FileCopyrightText: 2026 Juan (maxiplux)
# SPDX-License-Identifier: MIT
export KICAD7_FOOTPRINT_DIR=/usr/share/kicad/footprints; cd /home/claude/pcb; python3 mksch.py; /usr/bin/python3 mkpcb.py; python3 pro.py; /usr/bin/python3 route.py dsn; grep -A12 "(class" /tmp/car.dsn | grep -E "class|width" 
rm -f /tmp/car.ses; timeout 100 xvfb-run -a java -jar /home/claude/tools/fr.jar -de /tmp/car.dsn -do /tmp/car.ses -mp 30 -dct 0 -da > /tmp/fr.log 2>&1; tail -4 /tmp/fr.log
/usr/bin/python3 route.py ses; cat /tmp/drc.rpt | grep -vE "^\s*$" | awk '/^\[/{print;getline;getline;print;getline;print}' | head -${1:-80}; grep "\*\*" /tmp/drc.rpt
