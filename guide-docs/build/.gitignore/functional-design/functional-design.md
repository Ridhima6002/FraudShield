# Functional Design: .gitignore

## Technical Specifications
The `.gitignore` file will be generated based on the Python development ecosystem and the specific artifacts detected in the FraudShield workspace.

### Core Exclusion Categories

#### 1. Python Environment & Artifacts
- `__pycache__`
- `*.pyc`, `*.pyo`, `*.pyd`
- `.pytest_cache`
- `.venv`, `venv`, `env`

#### 2. Project-Specific Databases (CRITICAL)
- `fraudshield.db`
- `fraudshield.db-shm`
- `fraudshield.db-wal`

#### 3. Log Files
- `*.log`
- `final_full_test.log`
- `final_verified_system.log`
- `full_system_test.log`

#### 4. Development & Temp Files
- `.env` (Sensitive keys)
- `scratch/` (One-off experiments)
- `.DS_Store` (OS Specific)

### Logic Implementation
- Use broad patterns (`*.db*`) and specific filenames where necessary.
- Include comments for clarity.

## Non-Functional Design
- **Robustness**: Pattern matching covers variants of database files.
- **Security**: Ensures `.env` is never committed.
