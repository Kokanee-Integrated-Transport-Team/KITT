until grep -q '^ran' runs/c3.log 2>/dev/null; do sleep 5; done; touch runs/c3.done
