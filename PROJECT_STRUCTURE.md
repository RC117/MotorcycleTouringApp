# Project Structure Documentation

## Overview

This document describes the organization of the Motorcycle Touring App codebase. Following this structure makes the project more maintainable and AI-friendly.

## Directory Structure

```
MotorcycleTouringApp/
│
├── api/                          # API layer
│   ├── __init__.py
│   ├── routes/                   # Route handlers grouped by domain
│   │   ├── __init__.py
│   │   ├── routes.py            # Route planning endpoints
│   │   ├── rides.py             # Ride tracking endpoints
│   │   └── users.py             # User management endpoints
│   ├── models/                   # Pydantic models for API
│   │   ├── __init__.py
│   │   ├── route.py             # Route-related models
│   │   ├── ride.py              # Ride-related models
│   │   └── user.py              # User-related models
│   └── middleware/               # Custom middleware
│       ├── __init__.py
│       ├── auth.py              # Authentication middleware
│       └── logging.py           # Request logging
│
├── core/                         # Core business logic
│   ├── __init__.py
│   ├── services/                # Service layer
│   │   ├── __init__.py
│   │   ├── route_calculator.py # Route calculation logic
│   │   ├── weather_service.py  # Weather data integration
│   │   └── map_service.py      # Mapping service integration
│   ├── repositories/            # Data access layer
│   │   ├── __init__.py
│   │   ├── route_repository.py
│   │   ├── ride_repository.py
│   │   └── user_repository.py
│   └── utils/                   # Utility functions
│       ├── __init__.py
│       ├── distance.py          # Distance calculations
│       ├── geocoding.py         # Geocoding utilities
│       └── validators.py        # Input validation
│
├── ai-agents/                   # AI agent configurations
│   ├── __init__.py
│   ├── agents/                  # AI agent implementations
│   │   ├── __init__.py
│   │   ├── route_optimizer.py  # Route optimization agent
│   │   └── weather_advisor.py  # Weather advisory agent
│   ├── prompts/                 # Reusable prompt templates
│   │   ├── __init__.py
│   │   ├── route_suggestion.py
│   │   └── safety_check.py
│   └── requirements.txt         # AI-specific dependencies
│
├── data/                        # Data files and schemas
│   ├── schemas/                 # Database schemas
│   │   ├── routes.sql
│   │   └── users.sql
│   └── migrations/              # Database migrations
│       └── 001_initial_schema.sql
│
├── tests/                       # Test files
│   ├── __init__.py
│   ├── unit/                    # Unit tests
│   │   ├── core/
│   │   │   ├── services/
│   │   │   │   └── test_route_calculator.py
│   │   │   └── utils/
│   │   │       └── test_distance.py
│   │   └── api/
│   │       └── models/
│   │           └── test_route_model.py
│   ├── integration/             # Integration tests
│   │   └── api/
│   │       └── test_routes_endpoint.py
│   └── e2e/                     # End-to-end tests
│       └── test_route_planning_flow.py
│
├── docs/                        # Additional documentation
│   ├── api/                     # API documentation
│   │   ├── routes.md
│   │   └── authentication.md
│   ├── architecture/            # Architecture decision records
│   │   ├── 001-use-fastapi.md
│   │   └── 002-ai-integration.md
│   └── tutorials/               # User guides
│       └── getting-started.md
│
├── config/                      # Configuration files
│   ├── __init__.py
│   ├── settings.py             # Application settings
│   ├── development.yaml        # Dev environment config
│   ├── production.yaml         # Prod environment config
│   └── test.yaml               # Test environment config
│
├── scripts/                     # Utility scripts
│   ├── setup_dev.sh            # Development setup
│   ├── run_tests.sh            # Test runner
│   └── deploy.sh               # Deployment script
│
├── .github/                     # GitHub configuration
│   └── workflows/              # CI/CD workflows
│       ├── test.yml
│       └── deploy.yml
│
├── main.py                      # Application entry point
├── requirements.txt             # Python dependencies
├── requirements-dev.txt         # Development dependencies
├── setup.py                     # Package setup
├── pytest.ini                   # Pytest configuration
├── .env.example                 # Environment variables template
├── .gitignore                   # Git ignore rules
├── README.md                    # Project overview
├── CONTRIBUTING.md              # Contribution guidelines
└── AI_FRIENDLY_GUIDELINES.md    # AI-friendly practices

```

## Layer Descriptions

### API Layer (`api/`)

**Purpose**: Handle HTTP requests and responses

**Contents**:
- **routes/**: Endpoint handlers grouped by domain (routes, rides, users)
- **models/**: Pydantic models for request/response validation
- **middleware/**: Custom middleware for cross-cutting concerns

**Key Principles**:
- Thin layer - business logic belongs in `core/`
- Uses dependency injection for services
- Returns structured responses using Pydantic models
- Handles HTTP-specific concerns (status codes, headers)

### Core Layer (`core/`)

**Purpose**: Encapsulate business logic and domain models

**Contents**:
- **services/**: Business operations and orchestration
- **repositories/**: Data access abstraction
- **utils/**: Helper functions and utilities

**Key Principles**:
- Framework-agnostic (can be used outside FastAPI)
- Contains all business rules
- Services use repositories for data access
- Pure Python with minimal external dependencies

### AI Agents (`ai-agents/`)

**Purpose**: AI-powered features and integrations

**Contents**:
- **agents/**: AI agent implementations
- **prompts/**: Reusable prompt templates
- **requirements.txt**: AI-specific dependencies

**Key Principles**:
- Isolated from main application
- Can be developed and tested independently
- Uses template-based prompts for consistency
- Logs all AI interactions for debugging

### Tests (`tests/`)

**Purpose**: Ensure code quality and correctness

**Contents**:
- **unit/**: Test individual components in isolation
- **integration/**: Test component interactions
- **e2e/**: Test complete user workflows

**Key Principles**:
- Mirrors source code structure
- Tests are documentation
- Fast, isolated, and repeatable
- Aim for 80%+ coverage

## File Naming Conventions

### Python Files

- Use lowercase with underscores: `route_calculator.py`
- Be descriptive: `weather_service.py` not `weather.py`
- Test files: `test_<module_name>.py`

### Configuration Files

- Environment-specific: `development.yaml`, `production.yaml`
- Format-specific: `pytest.ini`, `setup.py`

### Documentation Files

- All caps for root-level: `README.md`, `CONTRIBUTING.md`
- Lowercase for docs/: `getting-started.md`, `api-reference.md`

## Import Organization

Follow this order in all Python files:

```python
# 1. Standard library imports
import os
import sys
from datetime import datetime
from typing import List, Optional

# 2. Third-party imports
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# 3. Local application imports
from core.services.route_calculator import RouteCalculator
from api.models.route import RouteResponse
```

## Module Organization

Structure modules from most general to most specific:

```python
"""
Module docstring explaining purpose.

This module provides route calculation services for motorcycle
touring applications. It handles distance calculations, route
optimization, and waypoint management.
"""

# Imports
...

# Constants
MAX_WAYPOINTS = 100
DEFAULT_SPEED_KMH = 60

# Type aliases
Coordinate = dict[str, float]
RoutePoints = list[Coordinate]

# Exception classes
class RouteCalculationError(Exception):
    """Raised when route calculation fails."""
    pass

# Main classes
class RouteCalculator:
    """Main route calculation service."""
    pass

# Utility functions
def haversine_distance(point1: Coordinate, point2: Coordinate) -> float:
    """Calculate great-circle distance between two points."""
    pass

# Module-level functions (if needed)
def create_default_calculator() -> RouteCalculator:
    """Factory function for creating route calculator."""
    pass
```

## Configuration Management

### Environment Variables

Use `.env` for local development:
```
DEBUG=True
LOG_LEVEL=DEBUG
DATABASE_URL=postgresql://localhost/touring_dev
```

### YAML Configuration

Use YAML for structured configuration:

```yaml
# config/development.yaml
app:
  name: "Motorcycle Touring App"
  debug: true
  
api:
  host: "0.0.0.0"
  port: 8000
  
ai:
  provider: "openai"
  model: "gpt-4"
  temperature: 0.7
```

### Settings Class

Use Pydantic for type-safe settings:

```python
# config/settings.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """Application settings"""
    app_name: str = "Motorcycle Touring App"
    debug: bool = False
    database_url: str
    
    class Config:
        env_file = ".env"
```

## Documentation Standards

### Module Docstrings

Every module should have a docstring:

```python
"""
Route calculation services.

This module provides functionality for calculating motorcycle touring
routes, including distance calculations, route optimization, and 
waypoint management.

Example:
    >>> from core.services.route_calculator import RouteCalculator
    >>> calculator = RouteCalculator()
    >>> distance = calculator.calculate_distance(waypoints)
"""
```

### Class Docstrings

```python
class RouteCalculator:
    """
    Service for calculating motorcycle touring routes.
    
    This service provides methods for calculating distances,
    optimizing routes, and managing waypoints for motorcycle
    touring applications.
    
    Attributes:
        max_waypoints (int): Maximum number of waypoints allowed
        default_speed (float): Default riding speed in km/h
        
    Example:
        >>> calculator = RouteCalculator()
        >>> waypoints = [{'lat': 51.5, 'lon': -0.1}, ...]
        >>> distance = calculator.calculate_distance(waypoints)
        344.23
    """
```

### Function Docstrings

```python
def calculate_distance(self, waypoints: list[dict]) -> float:
    """
    Calculate total route distance from waypoints.
    
    Uses the Haversine formula to calculate great-circle distances
    between consecutive waypoints and sums them to get total distance.
    
    Args:
        waypoints: List of waypoint dictionaries with 'lat' and 'lon' keys
        
    Returns:
        Total distance in kilometers
        
    Raises:
        ValueError: If waypoints list is empty or contains invalid data
        RouteCalculationError: If distance calculation fails
        
    Example:
        >>> waypoints = [
        ...     {'lat': 51.5074, 'lon': -0.1278},
        ...     {'lat': 48.8566, 'lon': 2.3522}
        ... ]
        >>> calculate_distance(waypoints)
        344.23
        
    Note:
        This method assumes Earth is a perfect sphere, which introduces
        small errors (typically < 0.5%) but is sufficient for route
        planning purposes.
    """
```

## Testing Structure

### Test Organization

Mirror source code structure:

```
src/core/services/route_calculator.py
→ tests/unit/core/services/test_route_calculator.py
```

### Test Class Naming

```python
# Test file: tests/unit/core/services/test_route_calculator.py

class TestRouteCalculator:
    """Tests for RouteCalculator service"""
    
    class TestCalculateDistance:
        """Tests for calculate_distance method"""
        
        def test_with_two_waypoints(self):
            """Should calculate distance for two waypoints"""
            pass
            
        def test_with_multiple_waypoints(self):
            """Should accumulate distance for multiple waypoints"""
            pass
            
        def test_with_empty_waypoints(self):
            """Should raise ValueError for empty waypoints"""
            pass
```

## Best Practices

### 1. Separation of Concerns

Each layer has a specific responsibility:
- API: HTTP handling
- Core: Business logic
- Repositories: Data access

### 2. Dependency Direction

Dependencies flow inward:
- API depends on Core
- Core does NOT depend on API
- Tests can depend on both

### 3. Configuration Management

- Environment variables for secrets
- YAML files for structured config
- Pydantic for type-safe settings

### 4. Documentation

- Every public API is documented
- Complex logic has explanatory comments
- Architecture decisions are recorded

### 5. Testing

- Unit tests for individual functions
- Integration tests for component interactions
- E2E tests for user workflows

## AI-Friendly Features

This structure is designed to be AI-friendly:

1. **Clear Organization**: Easy for AI to navigate
2. **Consistent Naming**: Predictable file and module names
3. **Comprehensive Docs**: AI can understand context
4. **Type Hints**: AI can infer types and usage
5. **Examples**: Docstring examples show usage patterns
6. **Separation**: Clear boundaries between components

## Evolution

This structure will evolve as the project grows. Key principles:

- **Maintain organization**: Keep related code together
- **Document changes**: Update this doc when structure changes
- **Communicate**: Discuss major structural changes
- **Refactor carefully**: Keep tests passing during restructuring

For questions about project structure, see [CONTRIBUTING.md](../CONTRIBUTING.md) or open a discussion on GitHub.
