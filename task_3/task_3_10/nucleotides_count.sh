#!/bin/bash

printf "%-15s %-7s %-7s %-7s %-7s\n" "Файл" "A" "T" "G" "C"

for file in *.fasta; do
    if [ ! -s "$file" ]; then continue; fi
    seq=$(grep -v "^>" "$file" | tr -d '\n\r')
    count_a=$(printf "%s" "$seq" | grep -o "A" | wc -l)
    count_t=$(printf "%s" "$seq" | grep -o "T" | wc -l)
    count_g=$(printf "%s" "$seq" | grep -o "G" | wc -l)
    count_c=$(printf "%s" "$seq" | grep -o "C" | wc -l)
#подаем групеу на вход строку выводит каждое совпадение A отдельной строкой, а wc -l считает строки.
     printf "%-15s %-7s %-7s %-7s %-7s\n" "$file" "$count_a" "$count_t" "$count_g" "$count_c"	

done

