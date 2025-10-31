# AI-Friendly Guidelines for Motorcycle Touring App

This document outlines best practices for making this codebase AI-friendly, enabling effective collaboration with AI assistants like GitHub Copilot, ChatGPT, Claude, and other AI tools.

## Table of Contents

1. [Code Documentation Standards](#code-documentation-standards)
2. [Project Structure](#project-structure)
3. [Naming Conventions](#naming-conventions)
4. [API Design](#api-design)
5. [Testing Practices](#testing-practices)
6. [Context Preservation](#context-preservation)
7. [AI Integration Patterns](#ai-integration-patterns)

## Code Documentation Standards

### Docstrings

Use clear, descriptive docstrings for all functions, classes, and modules:

```python
def calculate_route_distance(waypoints: list[dict]) -> float:
    """
    Calculate the total distance of a route based on waypoints.
    
    Args:
        waypoints (list[dict]): List of waypoint dictionaries containing 
                                'lat' and 'lon' keys
    
    Returns:
        float: Total distance in kilometers
        
    Raises:
        ValueError: If waypoints list is empty or contains invalid data
        
    Example:
        >>> waypoints = [
        ...     {'lat': 51.5074, 'lon': -0.1278},
        ...     {'lat': 48.8566, 'lon': 2.3522}
        ... ]
        >>> calculate_route_distance(waypoints)
        344.23
    """
    pass
```

### Inline Comments

- Explain **why**, not **what** the code does
- Use comments to clarify complex business logic
- Add TODO comments with context and priority

```python
# TODO(priority: high): Implement caching for frequently requested routes
# This will reduce API calls to the mapping service by ~70%
```

## Project Structure

Organize code in a logical, self-explanatory hierarchy:

```
MotorcycleTouringApp/
├── api/                    # API endpoints and routes
│   ├── routes/            # Route handlers grouped by domain
│   ├── models/            # Pydantic models for request/response
│   └── middleware/        # Custom middleware
├── core/                   # Core business logic
│   ├── services/          # Service layer for business operations
│   ├── repositories/      # Data access layer
│   └── utils/             # Utility functions
├── ai-agents/             # AI agent configurations
│   ├── agents/            # Individual AI agent implementations
│   ├── prompts/           # Reusable prompt templates
│   └── requirements.txt   # Python dependencies
├── data/                   # Data files and schemas
│   ├── schemas/           # Database schemas
│   └── migrations/        # Database migration files
├── tests/                  # Test files mirroring src structure
│   ├── unit/
│   ├── integration/
│   └── e2e/
├── docs/                   # Additional documentation
│   ├── api/               # API documentation
│   ├── architecture/      # Architecture decision records
│   └── tutorials/         # User guides and tutorials
└── config/                 # Configuration files
    ├── development.yaml
    ├── production.yaml
    └── test.yaml
```

## Naming Conventions

### Files and Directories

- Use lowercase with underscores: `route_calculator.py`
- Group related files in descriptive directories
- Name test files with `test_` prefix: `test_route_calculator.py`

### Variables and Functions

- Use descriptive names that reveal intent:
  - ✅ `user_preferred_route_type`
  - ❌ `upr` or `x`

- Boolean variables should ask questions:
  - ✅ `is_route_scenic`, `has_toll_roads`
  - ❌ `scenic`, `tolls`

- Functions should use verbs:
  - ✅ `calculate_distance()`, `fetch_weather_data()`
  - ❌ `distance()`, `weather()`

### Classes

- Use PascalCase: `RouteCalculator`, `WeatherService`
- Name should clearly indicate purpose and responsibility

## API Design

### RESTful Endpoints

Design clear, predictable API endpoints:

```python
# Good: Clear resource hierarchy and actions
GET    /api/v1/routes              # List all routes
GET    /api/v1/routes/{id}         # Get specific route
POST   /api/v1/routes              # Create new route
PUT    /api/v1/routes/{id}         # Update route
DELETE /api/v1/routes/{id}         # Delete route
GET    /api/v1/routes/{id}/waypoints  # Get route waypoints
```

### Response Format

Use consistent response structures:

```python
from pydantic import BaseModel
from typing import Optional, List

class ApiResponse(BaseModel):
    """Standard API response wrapper"""
    success: bool
    data: Optional[dict] = None
    error: Optional[str] = None
    metadata: Optional[dict] = None

class RouteResponse(BaseModel):
    """Response model for route data"""
    id: str
    name: str
    distance_km: float
    estimated_duration_hours: float
    waypoints: List[dict]
    created_at: str
    updated_at: str
```

### Error Handling

Provide clear, actionable error messages:

```python
from fastapi import HTTPException

def get_route(route_id: str):
    """Retrieve a route by ID"""
    route = repository.find_by_id(route_id)
    
    if not route:
        raise HTTPException(
            status_code=404,
            detail=f"Route with ID '{route_id}' not found. "
                   f"Please check the route ID and try again."
        )
    
    return route
```

## Testing Practices

### Test Organization

Mirror the source code structure in tests:

```
tests/
├── unit/
│   └── core/
│       └── services/
│           └── test_route_calculator.py
└── integration/
    └── api/
        └── test_routes_endpoint.py
```

### Test Documentation

Write self-documenting tests:

```python
def test_calculate_route_distance_with_multiple_waypoints():
    """
    Test that route distance is correctly calculated for a route
    with multiple waypoints spanning different countries.
    
    Scenario: User creates a route from London to Paris via Dover
    Expected: Distance should be approximately 450km
    """
    # Arrange
    waypoints = [
        {'lat': 51.5074, 'lon': -0.1278},  # London
        {'lat': 51.1279, 'lon': 1.3134},   # Dover
        {'lat': 48.8566, 'lon': 2.3522}    # Paris
    ]
    
    # Act
    distance = calculate_route_distance(waypoints)
    
    # Assert
    assert 440 <= distance <= 460, \
        f"Expected distance ~450km, got {distance}km"
```

## Context Preservation

### Architecture Decision Records (ADRs)

Document important decisions in `docs/architecture/`:

```markdown
# ADR-001: Use FastAPI for REST API

## Status
Accepted

## Context
Need to choose a web framework for building the REST API.

## Decision
Use FastAPI for the following reasons:
- Automatic OpenAPI documentation generation
- Built-in validation with Pydantic
- High performance (comparable to Node.js)
- Strong async support
- Excellent IDE support and type hints

## Consequences
- Team needs to learn async/await patterns
- May need additional tooling for frontend integration
```

### Code Comments for Business Logic

```python
def calculate_scenic_route_score(route: Route) -> float:
    """
    Calculate a scenic score for a route.
    
    The scenic score algorithm considers:
    1. Percentage of route through designated scenic areas (40% weight)
    2. Elevation changes and mountain passes (30% weight)
    3. Proximity to points of interest (20% weight)
    4. Road quality and curviness (10% weight)
    
    This algorithm was developed based on user survey data from
    2024 touring season. See docs/research/scenic-scoring.md
    """
    pass
```

## AI Integration Patterns

### Prompt Templates

Store reusable prompts in `ai-agents/prompts/`:

```python
# ai-agents/prompts/route_suggestion.py

ROUTE_SUGGESTION_PROMPT = """
You are an expert motorcycle touring route planner.

Given the following user preferences:
- Starting location: {start_location}
- Destination: {destination}
- Riding experience: {experience_level}
- Preferred scenery: {scenery_type}
- Motorcycle type: {motorcycle_type}

Generate a detailed route suggestion including:
1. Recommended waypoints
2. Estimated riding time with breaks
3. Notable points of interest
4. Road condition warnings
5. Suggested overnight stops (if multi-day)

Format your response as JSON matching this schema:
{response_schema}
"""
```

### AI Service Configuration

Document AI service usage:

```python
# ai-agents/agents/route_optimizer.py

class RouteOptimizerAgent:
    """
    AI agent for optimizing motorcycle touring routes.
    
    This agent uses GPT-4 to analyze routes and suggest improvements
    based on:
    - Traffic patterns
    - Weather conditions
    - Road quality
    - Scenic value
    - Rider preferences
    
    API Usage:
    - Model: gpt-4-turbo-preview
    - Max tokens: 2000
    - Temperature: 0.7 (balanced creativity/consistency)
    
    Cost Estimate: ~$0.03 per route optimization
    """
    
    def __init__(self, api_key: str):
        self.client = OpenAI(api_key=api_key)
        self.model = "gpt-4-turbo-preview"
```

### Configuration Management

```python
# config/ai_config.py

from pydantic import BaseModel

class AIAgentConfig(BaseModel):
    """
    Configuration for AI agents.
    
    Attributes:
        provider: AI provider (openai, anthropic, deepseek)
        model: Specific model name
        temperature: Randomness (0.0-1.0)
        max_tokens: Maximum response length
        timeout_seconds: Request timeout
    """
    provider: str
    model: str
    temperature: float = 0.7
    max_tokens: int = 2000
    timeout_seconds: int = 30
```

## Best Practices Summary

### DO ✅

- Write clear, descriptive docstrings for all public APIs
- Use type hints consistently
- Create meaningful variable and function names
- Document why decisions were made, not just what
- Keep functions small and focused (single responsibility)
- Use consistent formatting (use Black or similar)
- Write tests that serve as documentation
- Create examples in docstrings
- Use configuration files for AI model parameters
- Version your prompt templates
- Log AI interactions for debugging

### DON'T ❌

- Use cryptic abbreviations or single-letter variables
- Leave commented-out code in the repository
- Mix business logic with infrastructure code
- Hard-code configuration values
- Write tests without clear descriptions
- Use magic numbers without explanation
- Ignore type hints
- Skip error handling
- Commit API keys or secrets
- Leave TODO comments without context

## Tools for AI-Friendly Development

### Code Quality

- **Black**: Code formatting
- **isort**: Import sorting
- **pylint**: Linting
- **mypy**: Static type checking
- **pydocstyle**: Docstring style checking

### Documentation

- **Sphinx**: API documentation generation
- **mkdocs**: Project documentation
- **docstring-to-markdown**: Convert docstrings to markdown

### Testing

- **pytest**: Test framework
- **pytest-cov**: Coverage reporting
- **pytest-asyncio**: Async test support

## Conclusion

Following these guidelines will make the codebase more understandable and maintainable for both human developers and AI assistants. The key principles are:

1. **Clarity**: Code should be self-explanatory
2. **Consistency**: Follow established patterns
3. **Context**: Preserve decision-making rationale
4. **Documentation**: Explain intent and usage
5. **Structure**: Organize logically and predictably

Regular review and updates of these guidelines ensure they remain relevant as the project evolves.
