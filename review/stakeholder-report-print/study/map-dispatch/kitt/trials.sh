cd /c/Users/Matthew/Ron/out-2026-12-24/map-dispatch/kitt
b='"beam":6,"depth":8'
(python try.py '>>>>' 1 1500 '' "{$b,\"say\":3}" & python try.py '>>>>' 1 1500 D "{$b,\"say\":9}" & python try.py '><><' 2 1500 BD "{$b,\"gate\":1,\"say\":4}" & python try.py '><><' 2 1500 BD "{$b,\"say\":9}" &  python try.py '>><>' 3 1500 DD "{$b,\"say\":9}" & python try.py '<<<<' 4 1500 BD "{$b,\"say\":9}" & python try.py '>><<' 5 1500 DBD "{$b,\"say\":9}" & python try.py '<<>>' 6 1500 DBD "{$b,\"say\":9,\"gate\":1}" & wait) 2>&1 | cut -c1-1300
