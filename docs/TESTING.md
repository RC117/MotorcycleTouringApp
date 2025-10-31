# Testing Guidelines

This document outlines testing best practices for the Motorcycle Touring App, designed to be AI-friendly and maintainable.

## Table of Contents

1. [Testing Philosophy](#testing-philosophy)
2. [Test Structure](#test-structure)
3. [Testing Pyramid](#testing-pyramid)
4. [Writing Good Tests](#writing-good-tests)
5. [Test Documentation](#test-documentation)
6. [Running Tests](#running-tests)
7. [Code Coverage](#code-coverage)
8. [AI-Assisted Testing](#ai-assisted-testing)

## Testing Philosophy

### Core Principles

1. **Tests as Documentation**: Tests should clearly explain what the code does
2. **Fast Feedback**: Tests should run quickly to enable rapid iteration
3. **Isolation**: Tests should not depend on each other
4. **Repeatability**: Tests should produce the same results every time
5. **Readability**: Anyone (including AI) should understand tests easily

### What to Test

✅ **DO Test:**
- Business logic and calculations
- API endpoints and request/response handling
- Error handling and edge cases
- Integration between components
- Critical user workflows

❌ **DON'T Test:**
- Third-party library internals
- Simple getters/setters
- Framework code
- Generated code

## Test Structure

### Directory Organization

Mirror the source code structure:

```
src/core/services/route_calculator.py
→ tests/unit/core/services/test_route_calculator.py
```

### File Naming

- Test files: `test_<module_name>.py`
- Test classes: `Test<ClassName>`
- Test methods: `test_<what_it_tests>`

### Test Layout

Use the Arrange-Act-Assert (AAA) pattern:

```python
def test_calculate_distance_with_two_waypoints():
    """Test distance calculation between two points."""
    # Arrange: Set up test data
    waypoints = [
        {'lat': 51.5074, 'lon': -0.1278},
        {'lat': 48.8566, 'lon': 2.3522}
    ]
    calculator = RouteCalculator()
    
    # Act: Execute the code being tested
    distance = calculator.calculate_distance(waypoints)
    
    # Assert: Verify the results
    assert 340 <= distance <= 350, \
        f"Expected ~344km, got {distance}km"
```

## Testing Pyramid

Maintain a healthy test distribution:

```
        /\
       /E2E\      10% - End-to-End Tests
      /______\
     /        \
    /Integration\ 30% - Integration Tests
   /____________\
  /              \
 /   Unit Tests   \ 60% - Unit Tests
/__________________\
```

### Unit Tests (60%)

Test individual functions and methods in isolation.

**Example:**
```python
# tests/unit/core/utils/test_distance.py

from core.utils.distance import haversine_distance

class TestHaversineDistance:
    """Tests for haversine_distance function"""
    
    def test_london_to_paris(self):
        """Should calculate correct distance from London to Paris"""
        london = {'lat': 51.5074, 'lon': -0.1278}
        paris = {'lat': 48.8566, 'lon': 2.3522}
        
        distance = haversine_distance(london, paris)
        
        assert 340 <= distance <= 350
    
    def test_same_location(self):
        """Should return zero for same location"""
        location = {'lat': 51.5074, 'lon': -0.1278}
        
        distance = haversine_distance(location, location)
        
        assert distance == 0.0
    
    def test_invalid_coordinates_raises_error(self):
        """Should raise ValueError for invalid coordinates"""
        invalid = {'lat': 91, 'lon': 0}  # Lat > 90
        valid = {'lat': 0, 'lon': 0}
        
        with pytest.raises(ValueError, match="Latitude must be"):
            haversine_distance(invalid, valid)
```

### Integration Tests (30%)

Test how components work together.

**Example:**
```python
# tests/integration/api/test_routes_endpoint.py

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

class TestRoutesEndpoint:
    """Integration tests for routes API"""
    
    def test_calculate_route_success(self):
        """Should calculate route and return correct structure"""
        response = client.post(
            "/v1/routes/calculate",
            json={
                "waypoints": [
                    {"lat": 51.5074, "lon": -0.1278},
                    {"lat": 48.8566, "lon": 2.3522}
                ]
            }
        )
        
        assert response.status_code == 200
        data = response.json()
        assert "route_id" in data
        assert "distance_km" in data
        assert 340 <= data["distance_km"] <= 350
    
    def test_calculate_route_invalid_waypoints(self):
        """Should return 400 for invalid waypoints"""
        response = client.post(
            "/v1/routes/calculate",
            json={"waypoints": []}  # Empty waypoints
        )
        
        assert response.status_code == 400
        assert "error" in response.json()
```

### End-to-End Tests (10%)

Test complete user workflows.

**Example:**
```python
# tests/e2e/test_route_planning_flow.py

class TestRoutePlanningFlow:
    """End-to-end test for route planning workflow"""
    
    def test_complete_route_planning_flow(self):
        """
        Test complete flow: create route, optimize, save, retrieve
        
        Scenario: User plans a multi-day motorcycle tour
        """
        # Step 1: Create initial route
        create_response = client.post(
            "/v1/routes/calculate",
            json={
                "waypoints": [
                    {"lat": 51.5074, "lon": -0.1278, "name": "London"},
                    {"lat": 48.8566, "lon": 2.3522, "name": "Paris"}
                ]
            }
        )
        assert create_response.status_code == 200
        route_id = create_response.json()["route_id"]
        
        # Step 2: Optimize route with AI
        optimize_response = client.post(
            f"/v1/routes/{route_id}/optimize",
            json={
                "preferences": ["scenic"],
                "motorcycle_type": "touring"
            }
        )
        assert optimize_response.status_code == 200
        
        # Step 3: Retrieve optimized route
        get_response = client.get(f"/v1/routes/{route_id}")
        assert get_response.status_code == 200
        route = get_response.json()
        assert route["scenic_score"] > 0
```

## Writing Good Tests

### Test Names Should Be Descriptive

✅ **Good:**
```python
def test_calculate_distance_with_empty_waypoints_raises_ValueError():
    """Should raise ValueError when waypoints list is empty"""
```

❌ **Bad:**
```python
def test_distance():
    """Test distance calculation"""
```

### One Assertion Focus Per Test

✅ **Good:**
```python
def test_route_has_correct_distance():
    route = calculator.calculate_route(waypoints)
    assert route.distance_km == 344.23

def test_route_has_correct_duration():
    route = calculator.calculate_route(waypoints)
    assert route.duration_hours == 6.5
```

❌ **Bad:**
```python
def test_route():
    route = calculator.calculate_route(waypoints)
    assert route.distance_km == 344.23
    assert route.duration_hours == 6.5
    assert route.waypoint_count == 2
    # Too many assertions - hard to debug failures
```

### Use Fixtures for Common Setup

```python
# conftest.py

import pytest
from core.services.route_calculator import RouteCalculator

@pytest.fixture
def route_calculator():
    """Provide a RouteCalculator instance"""
    return RouteCalculator(average_speed_kmh=60)

@pytest.fixture
def sample_waypoints():
    """Provide sample waypoints for testing"""
    return [
        {'lat': 51.5074, 'lon': -0.1278},
        {'lat': 48.8566, 'lon': 2.3522}
    ]

# Usage in tests
def test_calculate_distance(route_calculator, sample_waypoints):
    """Test using fixtures"""
    distance = route_calculator.calculate_distance(sample_waypoints)
    assert 340 <= distance <= 350
```

### Parameterize Similar Tests

```python
@pytest.mark.parametrize("lat,lon,expected_error", [
    (91, 0, "Latitude must be between -90 and 90"),
    (-91, 0, "Latitude must be between -90 and 90"),
    (0, 181, "Longitude must be between -180 and 180"),
    (0, -181, "Longitude must be between -180 and 180"),
])
def test_invalid_coordinates(lat, lon, expected_error):
    """Test that invalid coordinates raise appropriate errors"""
    invalid_point = {'lat': lat, 'lon': lon}
    valid_point = {'lat': 0, 'lon': 0}
    
    with pytest.raises(ValueError, match=expected_error):
        haversine_distance(invalid_point, valid_point)
```

## Test Documentation

### Docstrings

Every test should have a clear docstring:

```python
def test_optimize_route_respects_avoid_preferences():
    """
    Test that route optimization respects 'avoid' preferences.
    
    Scenario: User requests route optimization while avoiding highways
    Expected: Optimized route should not include highway segments
    
    This is a critical safety feature as some motorcycles or riders
    are not comfortable on high-speed highways.
    """
    # Test implementation
```

### Comments for Complex Setup

```python
def test_route_calculation_with_elevation_data():
    """Test route calculation including elevation changes"""
    
    # Note: Elevation data requires external API call
    # Using mock data to avoid API dependency in tests
    mock_elevation_service = Mock()
    mock_elevation_service.get_elevation.return_value = [
        100,  # London elevation (meters)
        35,   # Paris elevation (meters)
    ]
    
    calculator = RouteCalculator(elevation_service=mock_elevation_service)
    # ... rest of test
```

## Running Tests

### Run All Tests

```bash
pytest
```

### Run Specific Test File

```bash
pytest tests/unit/core/services/test_route_calculator.py
```

### Run Specific Test

```bash
pytest tests/unit/core/services/test_route_calculator.py::TestRouteCalculator::test_calculate_distance
```

### Run Tests by Pattern

```bash
# Run all tests with "distance" in the name
pytest -k distance

# Run all integration tests
pytest tests/integration/
```

### Run with Verbose Output

```bash
pytest -v
```

### Run with Output from Print Statements

```bash
pytest -s
```

### Stop on First Failure

```bash
pytest -x
```

## Code Coverage

### Measure Coverage

```bash
# Run tests with coverage
pytest --cov=src

# Generate HTML report
pytest --cov=src --cov-report=html

# View report
open htmlcov/index.html
```

### Coverage Goals

- **Overall**: Aim for 80%+ coverage
- **Critical Paths**: 100% coverage for route calculation, payment processing
- **Edge Cases**: Ensure error handling is covered
- **UI Code**: Lower coverage acceptable (harder to test)

### Coverage Configuration

```ini
# .coveragerc or pyproject.toml

[coverage:run]
source = src
omit = 
    */tests/*
    */migrations/*
    */__pycache__/*

[coverage:report]
exclude_lines =
    pragma: no cover
    def __repr__
    raise AssertionError
    raise NotImplementedError
    if __name__ == .__main__.:
```

## AI-Assisted Testing

### Using AI to Generate Tests

AI can help generate test cases, but always review:

**Prompt Example:**
```
Generate pytest tests for the following function:

[paste function code]

Include tests for:
- Happy path with valid inputs
- Edge cases (empty input, boundary values)
- Error cases with invalid inputs
- Different input combinations

Use descriptive test names and docstrings.
```

### Review AI-Generated Tests

✅ **Checklist:**
- [ ] Tests actually test the intended behavior
- [ ] Edge cases are realistic
- [ ] Assertions are meaningful
- [ ] No duplicate test logic
- [ ] Tests are independent
- [ ] Fixtures are used appropriately

### AI for Test Improvement

Ask AI to review your tests:

```
Review these tests and suggest improvements:
- Are edge cases covered?
- Could any tests be clearer?
- Are there redundant tests?
- Is the test structure optimal?

[paste test code]
```

## Best Practices Summary

### DO ✅

- Write tests before or alongside code (TDD)
- Keep tests simple and focused
- Use descriptive names and docstrings
- Test edge cases and errors
- Use fixtures to reduce duplication
- Run tests frequently during development
- Aim for fast test execution
- Mock external dependencies
- Test behavior, not implementation

### DON'T ❌

- Write tests that depend on each other
- Test implementation details
- Leave tests commented out
- Skip error case testing
- Hard-code test data (use fixtures)
- Test third-party library code
- Write slow tests without good reason
- Ignore failing tests
- Test everything (focus on value)

## Example Test Suite

Here's a complete example of a well-structured test file:

```python
# tests/unit/core/services/test_route_calculator.py

import pytest
from core.services.route_calculator import RouteCalculator, RouteCalculationError

class TestRouteCalculator:
    """Tests for RouteCalculator service"""
    
    @pytest.fixture
    def calculator(self):
        """Provide RouteCalculator instance"""
        return RouteCalculator(average_speed_kmh=60)
    
    @pytest.fixture
    def valid_waypoints(self):
        """Provide valid waypoints"""
        return [
            {'lat': 51.5074, 'lon': -0.1278},
            {'lat': 48.8566, 'lon': 2.3522}
        ]
    
    class TestCalculateDistance:
        """Tests for calculate_distance method"""
        
        def test_with_valid_waypoints(self, calculator, valid_waypoints):
            """Should calculate correct distance for valid waypoints"""
            distance = calculator.calculate_distance(valid_waypoints)
            assert 340 <= distance <= 350
        
        def test_with_multiple_waypoints(self, calculator):
            """Should accumulate distance across all segments"""
            waypoints = [
                {'lat': 51.5074, 'lon': -0.1278},  # London
                {'lat': 51.1279, 'lon': 1.3134},   # Dover
                {'lat': 48.8566, 'lon': 2.3522}    # Paris
            ]
            distance = calculator.calculate_distance(waypoints)
            assert distance > 400  # Longer route via Dover
        
        def test_with_empty_waypoints_raises_error(self, calculator):
            """Should raise ValueError for empty waypoints"""
            with pytest.raises(ValueError, match="cannot be empty"):
                calculator.calculate_distance([])
        
        def test_with_single_waypoint_raises_error(self, calculator):
            """Should raise ValueError for single waypoint"""
            waypoints = [{'lat': 51.5074, 'lon': -0.1278}]
            with pytest.raises(ValueError, match="At least 2 waypoints"):
                calculator.calculate_distance(waypoints)
```

## Resources

- [pytest Documentation](https://docs.pytest.org/)
- [Python Testing Best Practices](https://realpython.com/pytest-python-testing/)
- [Test-Driven Development Guide](https://testdriven.io/)

---

*Good tests are executable documentation that help both humans and AI understand your code.*
