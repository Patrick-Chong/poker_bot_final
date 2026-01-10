# Poker Bot Test Suite

Comprehensive test suite for the 6-card PLO (Pot Limit Omaha) double-board poker bot.

## Overview

This test suite contains **559 test scenarios** covering flop, turn, and river decision-making across a wide variety of board textures, hand strengths, and game situations.

### Test Coverage

- **104 test files** organized by bot run
- **Flop tests**: Decision-making on the flop (3 community cards per board)
- **Turn tests**: Decision-making on the turn (4 community cards per board)
- **River tests**: Decision-making on the river (5 community cards per board)

### Directory Structure

```
test_new_bot_run (atm)/
├── test_new_bot_run1/
│   ├── test_new_bot_run1_flop.py
│   └── test_new_bot_run1_turn.py
├── test_new_bot_run13/
│   ├── test_new_bot_run13_flop.py
│   ├── test_new_bot_run13_turn.py
│   └── test_new_bot_run13_river.py
└── ... (32 more bot runs)

test_old_bot_run (atm)/
├── test_old_bot_run5/
├── test_old_bot_run6_1/
└── ... (8 bot runs)
```

## Quick Start

### Installation

```bash
# Install pytest
pip install pytest pytest-cov pytest-xdist

# Or install from requirements-test.txt
pip install -r requirements-test.txt
```

### Running Tests

```bash
# Run all tests
pytest

# Run only flop tests
pytest -m flop

# Run only tests with nut hands
pytest -m nut_hands

# Run tests for a specific bot run
pytest test_new_bot_run\ \(atm\)/test_new_bot_run13/

# Run with coverage report
pytest --cov=analyse_my_hand_on_flop_turn_river --cov-report=html

# Run tests in parallel (faster)
pytest -n auto
```

### Test Markers

Tests are categorized with markers for easy filtering:

**Street Markers:**
- `@pytest.mark.flop` - Flop decisions
- `@pytest.mark.turn` - Turn decisions
- `@pytest.mark.river` - River decisions

**Hand Strength Markers:**
- `@pytest.mark.nut_hands` - Nut flush, nut straight, nut house
- `@pytest.mark.draws` - Flush draws, straight draws, wraps
- `@pytest.mark.made_hands` - Sets, two-pair, trips

**Board Texture Markers:**
- `@pytest.mark.paired_board` - Paired boards (AA2, K33, etc.)
- `@pytest.mark.flush_board` - Flush-completed boards
- `@pytest.mark.straight_board` - Straight-completed boards
- `@pytest.mark.dry_board` - No draws available
- `@pytest.mark.wet_board` - Multiple draws available

**SPR Markers:**
- `@pytest.mark.low_spr` - SPR < 3 (short stack)
- `@pytest.mark.medium_spr` - 3 <= SPR <= 9
- `@pytest.mark.high_spr` - SPR > 9 (deep stack)

**Other Markers:**
- `@pytest.mark.regression` - Known regression scenarios
- `@pytest.mark.in_position` - Hero is in position
- `@pytest.mark.out_of_position` - Hero is out of position
- `@pytest.mark.multiway` - 3+ players
- `@pytest.mark.heads_up` - 2 players

### Example Usage

```bash
# Run all regression tests
pytest -m regression

# Run nut hand tests on the flop
pytest -m "flop and nut_hands"

# Run low SPR scenarios in position
pytest -m "low_spr and in_position"

# Run everything except slow tests
pytest -m "not slow"
```

## Test Structure

### Old Format (Being Phased Out)

```python
class TestScenarios(TestFlopScenarios):
    def test_bot_run_scenario1(self):
        # 30+ lines of setup...
        hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF = \
            self.set_up_fill_flop_ratings(...)
        action_on_flop, check_raise = self.analyse_flop(...)
        breakpoint()  # ❌ Prevents automated testing
        assert action_on_flop == 'BET'
```

### New Format (Recommended)

```python
import pytest
from test_utils import make_hand, make_board, make_default_extra_info

@pytest.mark.flop
@pytest.mark.nut_hands
class TestNewBotRun1Scenarios:
    
    @pytest.mark.regression
    def test_scenario1_nut_flush_draw_should_bet_ip(
        self, flop_analyzer, flop_decision_maker
    ):
        """
        Nut flush draw + overpair, checked to us IP.
        Should BET for value and fold equity.
        
        Regression: bot_run1_scenario1 at 9:34
        """
        # Setup (much cleaner!)
        num_list, suit_list = make_hand("AhAcTh8h7d6h")
        flop1, flop2 = make_board("Ts9d5c"), make_board("Qs5h3h")
        
        # Analyze
        ratings1, ratings2, AMHOF = flop_analyzer(
            num_list, suit_list, flop1, flop2, 
            my_position=4,
            extra_information=make_default_extra_info()
        )
        
        # Decide
        action, check_raise = flop_decision_maker(
            guy_to_right_bet_size=False,
            pot_size=3.2,
            my_position=4,
            num_list=num_list,
            suit_list=suit_list,
            big_blind=0.2,
            hand_ratings_flop1_summary=ratings1,
            hand_ratings_flop2_summary=ratings2,
            AMHOF=AMHOF,
            extra_information=make_default_extra_info(),
            no_players_to_act_ahead_of_me=1,
            my_SPR_before_any_betting=8.0,
            has_it_been_three_bet=False,
            no_players_in_pot=4,
            SPR_of_table_not_including_me={3: 23.17, 5: 4.88},
            am_i_in_position_to_bettor=False,
            chips_detection={i: False for i in range(1, 7)}
        )
        
        # Assert (no breakpoint!)
        assert action == 'BET'
        assert check_raise
```

## Test Utilities

### Helper Functions

```python
from test_utils import make_hand, make_board, ActionAssertions

# Create hands easily
num_list, suit_list = make_hand("AhKcQdJhTs9c")  # 6-card hand

# Create boards easily
flop1 = make_board("AhKcQd")
flop2 = make_board("Ts9c8h")

# Helper assertions
ActionAssertions.assert_aggressive(action)  # BET or RAISE
ActionAssertions.assert_passive(action)     # CALL or CHECK
ActionAssertions.assert_not_fold(action)    # Anything but FOLD
```

### Fixtures

```python
# Use these fixtures to eliminate boilerplate
def test_example(flop_analyzer, flop_decision_maker):
    # No need to define setup methods!
    ratings1, ratings2, AMHOF = flop_analyzer(...)
    action, check_raise = flop_decision_maker(...)
```

## Migrating Old Tests

### Step 1: Remove Breakpoints

```bash
# Dry run (preview changes)
python remove_breakpoints.py --dry-run

# Actually remove breakpoints
python remove_breakpoints.py

# Remove and keep backups
python remove_breakpoints.py --backup
```

### Step 2: Add Markers

Add appropriate markers to test methods:

```python
@pytest.mark.flop
@pytest.mark.nut_hands
@pytest.mark.regression
def test_scenario1(...):
    ...
```

### Step 3: Use Fixtures

Replace local setup methods with shared fixtures from `conftest.py`.

### Step 4: Use Helpers

Replace manual card creation with `make_hand()` and `make_board()`.

See `test_new_bot_run1_flop_REFACTORED_EXAMPLE.py` for a complete example.

## Scenario Reference

### Nut Hands
- **Nut House**: Full house with top card paired
- **Nut Flush**: Ace-high flush
- **Nut Straight**: Highest possible straight
- **Locked Nut House**: Nut house where paired card >= 10 and non-paired >= 9

### Board Textures
- **Paired Boards**: One card paired (AA2, K33)
- **Flush Boards**: All three cards same suit
- **Straight Boards**: Connected cards forming straight
- **Rainbow**: All different suits
- **Monotone**: All same suit
- **Dry**: No flush or straight draws
- **Wet**: Multiple draws available

### SPR Ranges
- **Shallow**: SPR < 3 (get it in territory)
- **Medium**: 3-9 SPR (most common)
- **Deep**: 9+ SPR (pot control important)

## CI/CD Integration

### GitHub Actions (Recommended)

Create `.github/workflows/tests.yml`:

```yaml
name: Poker Bot Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v3
    - uses: actions/setup-python@v4
      with:
        python-version: '3.11'
    - name: Install dependencies
      run: pip install pytest pytest-cov pytest-xdist
    - name: Run tests
      run: pytest --cov=analyse_my_hand_on_flop_turn_river -n auto
```

### Pre-commit Hooks

Install pre-commit hooks to prevent breakpoints from being committed:

```bash
pip install pre-commit
pre-commit install
```

## Contributing

### Adding New Tests

1. Choose appropriate test file or create new one
2. Use fixtures from `conftest.py`
3. Use helpers from `test_utils.py`
4. Add descriptive docstrings
5. Add appropriate markers
6. NO breakpoints!

### Test Naming Convention

```python
def test_<scenario>_<hand>_<situation>_<expected_action>(self):
    """
    Brief description of scenario.
    
    Regression: bot_run_X_scenarioY
    Reference: Line number in source code
    """
```

### Good Test Checklist

- [ ] Descriptive name
- [ ] Complete docstring with regression reference
- [ ] Uses shared fixtures
- [ ] Uses test_utils helpers
- [ ] Has appropriate markers
- [ ] NO breakpoints
- [ ] Verifies hand detection (optional but recommended)
- [ ] Clear assertion messages

## Troubleshooting

### Tests Failing?

```bash
# Run with verbose output
pytest -vv

# Run single test with full output
pytest path/to/test_file.py::TestClass::test_method -vv

# Show local variables on failure
pytest -l
```

### Import Errors?

Make sure the source code is in your Python path:

```bash
# From test directory
export PYTHONPATH="${PYTHONPATH}:/path/to/analyse_my_hand_on_flop_turn_river"
```

Or use the fixtures which handle this automatically.

## Performance

### Running Tests Faster

```bash
# Parallel execution (requires pytest-xdist)
pytest -n auto  # Use all CPU cores
pytest -n 4     # Use 4 workers

# Run only fast tests
pytest -m "not slow"

# Stop after first failure
pytest -x

# Stop after N failures
pytest --maxfail=5
```

### Slow Tests?

Mark slow tests:

```python
@pytest.mark.slow
def test_complex_scenario(...):
    ...
```

Then exclude them from regular runs:

```bash
pytest -m "not slow"
```

## Test Coverage

### Generate Coverage Report

```bash
# HTML report
pytest --cov=analyse_my_hand_on_flop_turn_river --cov-report=html

# View report
open htmlcov/index.html

# Terminal report
pytest --cov=analyse_my_hand_on_flop_turn_river --cov-report=term
```

### Coverage Goals

- [ ] 100% of flop decision logic
- [ ] 100% of turn decision logic
- [ ] 100% of river decision logic
- [ ] All 272 unique scenarios have tests

## Resources

- **pytest documentation**: https://docs.pytest.org/
- **Poker bot source code**: `../analyse_my_hand_on_flop_turn_river/`
- **Test improvement plan**: `../test_improvement_plan.md`
- **Example refactored test**: `test_new_bot_run1_flop_REFACTORED_EXAMPLE.py`

## Questions?

If you have questions about the test suite:
1. Check this README
2. Look at `test_new_bot_run1_flop_REFACTORED_EXAMPLE.py` for examples
3. Check `test_utils.py` for available helpers
4. Review `conftest.py` for fixtures

## Status

- ✅ 559 test scenarios captured
- ⚠️ 400+ tests have breakpoints (being removed)
- 🔄 Migrating to new fixture-based format
- 🎯 Goal: 100% coverage, all tests automated
