#!/bin/bash
python main.py -i data/input.json --max-seconds 210
python main.py -i data/input.json -m analyze --genre Rock
python main.py -i data/input.json --mode stats -v