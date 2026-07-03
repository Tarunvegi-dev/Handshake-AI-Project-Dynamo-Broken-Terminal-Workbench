#!/bin/bash

# Ensure the required Harbor log directory exists
mkdir -p /logs/verifier

# Run plain pytest and generate the required ctrf report directly into the logs directory
pytest --ctrf /logs/verifier/ctrf.json /tests/test_outputs.py -rA
status=$?

# Read the status of pytest execution to output reward
if [ "$status" -eq 0 ]; then
  echo "1" > /logs/verifier/reward.txt
else
  echo "0" > /logs/verifier/reward.txt
fi

exit "$status"
