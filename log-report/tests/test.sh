#!/bin/bash

# Create the required Harbor verifier logs directory
mkdir -p /logs/verifier

# Run plain pytest and output the required ctrf.json report
pytest /tests/test_outputs.py -rA --json-ctrf=/logs/verifier/ctrf.json

# Capture the exit code of pytest and write the reward
if [ $? -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi