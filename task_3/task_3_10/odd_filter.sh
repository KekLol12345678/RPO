KEK=0
until [ $KEK -ge 20 ]; do
    KEK=$((KEK+1))
    if [ $KEK -eq 15 ]; then break;
    fi 
    if [ $((KEK % 2)) -eq 0 ]; then continue
    fi 
    echo "$KEK" 
done
