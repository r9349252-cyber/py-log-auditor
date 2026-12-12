# py-log-auditor

A Python log auditing CLI tool and test suite built in Termux.

## Project Structure
- `auditor/` — Core log parsing and analysis logic
- `cli.py` — Command-line interface entry point
- `data/sample.log` — Sample log file for testing and demos
- `tests/` — Unit tests for the analyzer

## Usage
Run the CLI on the sample log file:

```bash
python cli.py data/sample.log
python -m unittest discover -s tests
python -m unittest discover -s tests
cd ~/py-log-auditor
cat << 'END_README' > README.md
# py-log-auditor

A Python log auditing CLI tool and test suite built in Termux.

## Project Structure
- `auditor/` — Core log parsing and analysis logic
- `cli.py` — Command-line interface entry point
- `data/sample.log` — Sample log file for testing and demos
- `tests/` — Unit tests for the analyzer

## Usage
Run the CLI on the sample log file:

```bash
python cli.py data/sample.log
python -m unittest discover -s tests
git status
git add README.md
git commit -m "Add usage instructions to README.md"
git push origin mainEND_README
cat << 'EOF' > README.md
# py-log-auditor

A Python log auditing CLI tool and test suite built in Termux.

## Project Structure
- `auditor/` — Core log parsing and analysis logic
- `cli.py` — Command-line interface entry point
- `data/sample.log` — Sample log file for testing and demos
- `tests/` — Unit tests for the analyzer

## Usage
Run the CLI on the sample log file:
`python cli.py data/sample.log`

Run the unit test suite:
`python -m unittest discover -s tests`
