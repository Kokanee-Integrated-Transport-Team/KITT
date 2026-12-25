#!/bin/bash
# pb.sh <extra par json fields> [show] [more options]: exact windows, four long-train cases, standard settings but nothing loaded in advance at loading
python x_run.py probe.js 1 4 index.html "{\"par\":{\"pre\":0,\"lrest\":0$1},\"step\":3,\"n\":125,\"show\":\"$2\"$3}" | sed 's/"cases.*//'
