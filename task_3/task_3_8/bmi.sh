#!/bin/bash
read -p "Введите вес: " ves
read -p "Введите рост: " rost

ROST=${rost/./}
VES=${ves/./}
ROSTROST=$((ROST * ROST))

BMI=$(( (VES* 10000) / ROSTROST ))
echo "Итоговое значение: $BMI"
