until grep -q "still missing" runs/$1.log 2>/dev/null; do sleep 3; done; shift
bash bg2.sh $*
