# Cooperative Sensor Network Simulator

Educational distributed-sensing simulator for coordinating fictional airborne environmental sensors. It models coverage, communication latency, node availability, and data-fusion quality.

## Features

- Multiple moving sensor nodes
- Coverage-radius and line-of-sight surrogate
- Communication delay and packet-loss simulation
- Greedy observation assignment
- Network availability and coverage metrics
- JSON/CSV outputs, tests, and CI

## Run

```bash
python network.py --nodes 8 --steps 120 --output artifacts
python -m unittest discover -s tests -v
```

The public implementation is framed around benign environmental observation; all geometry and data are synthetic.