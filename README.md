# Nexgensis Python Assignment

## Problem
Assign agents to packages based on nearest warehouse using Euclidean distance and calculate delivery efficiency.

## How it works
- Read input from data.json
- Find nearest agent for each package
- Calculate pickup + delivery distance
- Track total distance per agent
- Compute efficiency = total distance / packages delivered
- Select best agent (lowest efficiency)

## Files
- main.py → Python code
- data.json → input data
- report.json → output result
- README.md → explanation

## Run
python main.py

## Output
Generates report.json with:
- packages delivered
- total distance
- efficiency
- best agent

## Assumptions
- Agents start at given positions
- Nearest agent is selected
- Tie breaks go to first agent