# Unit Test Execution

## Run Unit Tests

### 1. Execute All Unit Tests
```powershell
# Start tests using pytest
python -m pytest tests/ -v
```

### 2. Review Test Results
- **Expected**: ~35 tests pass, 0 failures (covering models, database, scoring, rules, ai_client, analytics, generator)
- **Test Coverage**: ~90% (excluding direct Uvicorn start line coverage)
- **Test Report Location**: Standard output console

### 3. Fix Failing Tests
If tests fail:
1. Review test output in console. Focus on `AssertionError` sections.
2. Identify failing test cases mapping back to `core/` modules.
3. Fix code issues.
4. Rerun tests until all pass.
