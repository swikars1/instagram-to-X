#!/bin/bash
cd "$(dirname "$0")"

# Activate environment if applicable (assumes global or system python for now)
# source venv/bin/activate

echo "========================================" >> .tmp/cron.log
echo "Triggered at $(date)" >> .tmp/cron.log

# Run the pipeline (Replace 'instagram' with the user's actual username inside pipeline.py if hardcoded)
python tools/pipeline.py >> .tmp/cron.log 2>&1

echo "Execution finished." >> .tmp/cron.log
