# Mathematical-Solution-Validator

A Python-based tool that verifies mathematical solutions using symbolic and numerical computation. The system validates multi-step mathematical outputs and checks if a given solution is correct.

## Features
- Equation Validator: Solves equations symbolically and compares roots.
- Derivative Validator: Computes symbolic derivatives and compares expressions.
- Integration Validator: Differentiates proposed integrals to ensure they match the original function.
- Matrix Validator: Computes determinants to verify correctness.
- Reporting: Generates clean, readable tabular validation reports.

## Project Structure
- `validators/`: Contains the logic for validating different problem types.
- `utils/`: Contains helpers for parsing inputs and generating reports.
- `data/`: Sample problems dataset.
- `main.py`: Entry point CLI for running validations.

## Installation
```sh
pip install -r requirements.txt
```

## Example Usage
```sh
python main.py --file data/sample_problems.csv
```

Sample Output:
```
Validation Report:
+------------+----------------+-------------------+---------+
| Problem    | Proposed       | Correct           | Result  |
+------------+----------------+-------------------+---------+
| derivative | x^3+2*x^2      | 3*x^2+4*x         | VALID   |
| equation   | x^2-5*x+6=0    | 2,3               | VALID   |
| matrix     | [[1,2],[3,4]]  | -2                | VALID   |
```
