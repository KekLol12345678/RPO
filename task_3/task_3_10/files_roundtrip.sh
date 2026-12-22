for i in {1..10}; do 
    touch "text$i.txt"
    echo "Создали" 
done

while [ $i -ge 1 ]; do
    rm "text$i.txt"
    i=$((i - 1))
    echo "Удалили"
done


