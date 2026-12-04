#!/bin/bash
cd /workspace/exit-seeking-scenario/code
export EXIT_BUDGET_S=1300 EXIT_WORKERS=2
nice -n 10 python3 run_exit.py 1 > ../logs/runs_stage1.log 2>&1
nice -n 10 python3 analyze_exit.py 1 > ../logs/analyze_stage1.log 2>&1
nice -n 10 python3 run_exit.py 2 > ../logs/runs_stage2.log 2>&1
nice -n 10 python3 analyze_exit.py 2 > ../logs/analyze_stage2.log 2>&1
echo ALLDONE > ../logs/alldone.txt
