#!/bin/sh
set -eu
(
 cd workings/finite-source-screen
 python3 -ISB structure_scan.py
 python3 -ISB source_check.py structure_records.json
 python3 -ISB independent_audit.py
 python3 -ISB cofunded_filter.py
)
(
 cd workings/final-source-screen
 python3 -ISB source_filter.py
 python3 -ISB independent_check.py
)
