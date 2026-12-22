#!/bin/bash
df -h | awk 'NR>1 { print $1, $5 } $5+0 > 90 { print  "Предупреждение" }'
