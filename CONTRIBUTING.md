# Contributing to Motorcycle Touring App

Thank you for your interest in contributing to the Motorcycle Touring App! This guide will help you contribute effectively, whether you're a human developer or working with AI assistance.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Workflow](#development-workflow)
- [Working with AI Assistants](#working-with-ai-assistants)
- [Code Standards](#code-standards)
- [Testing Requirements](#testing-requirements)
- [Pull Request Process](#pull-request-process)
- [Documentation](#documentation)

## Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Focus on the code, not the contributor
- Welcome newcomers and help them learn
- Credit AI assistance when used in contributions

## Getting Started

### Prerequisites

- Python 3.8 or higher
- Git
- Basic understanding of FastAPI and REST APIs
- Familiarity with motorcycle touring (helpful but not required)

### Setup Development Environment

1. Fork the repository on GitHub
2. Clone your fork:
   ```bash
   git clone https://github.com/YOUR_USERNAME/MotorcycleTouringApp.git
   cd MotorcycleTouringApp
   ```

3. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

4. Install dependencies:
   ```bash
   pip install -r ai-agents/requirements.txt
   pip install -r requirements-dev.txt  # When available
   ```

5. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```

6. Create a new branch for your work:
   ```bash
   git checkout -b feature/your-feature-name
   ```

## Development Workflow

### Branch Naming Convention

- `feature/` - New features (e.g., `feature/route-export`)
- `fix/` - Bug fixes (e.g., `fix/distance-calculation`)
- `docs/` - Documentation updates (e.g., `docs/api-examples`)
- `refactor/` - Code refactoring (e.g., `refactor/service-layer`)
- `test/` - Test additions or fixes (e.g., `test/route-service`)

### Commit Messages

Follow the [Conventional Commits](https://www.conventionalcommits.org/) format:

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Examples:**

```
feat(routes): add scenic route scoring algorithm

Implement scoring system based on elevation, POIs, and road quality.
Algorithm weights: 40% scenic areas, 30% elevation, 20% POIs, 10% roads.

Closes #123
```

```
fix(api): correct distance calculation for multi-waypoint routes

Previously, the distance calculation only considered direct point-to-point
distance. Now properly accumulates distance across all waypoint segments.

Co-authored-by: AI Assistant (GPT-4)
```

## Working with AI Assistants

This project embraces AI-assisted development. Here's how to work effectively with AI tools:

### Disclosure

When AI tools significantly contribute to your code:

1. Mention it in the commit message:
   ```
   Co-authored-by: AI Assistant (GitHub Copilot)
   ```

2. In the PR description, note which parts used AI assistance:
   ```markdown
   ## AI Assistance
   - Used GitHub Copilot for boilerplate code generation
   - Used ChatGPT to help design the API schema
   - Human-reviewed and tested all AI-generated code
   ```

### AI-Assisted Contribution Checklist

When using AI assistance, ensure you:

- [ ] Understand all code the AI generated
- [ ] Review for security vulnerabilities
- [ ] Test thoroughly (AI-generated tests may need adjustment)
- [ ] Verify compliance with project standards
- [ ] Check for licensing issues in AI suggestions
- [ ] Ensure code comments are accurate and helpful
- [ ] Validate that AI didn't introduce technical debt

### Best Practices for AI-Assisted Code

1. **Always Review**: Never blindly accept AI suggestions
2. **Test Everything**: AI can generate plausible but incorrect code
3. **Refine Iteratively**: Use AI as a starting point, then refine
4. **Context Matters**: Provide AI with relevant project context
5. **Verify Dependencies**: Check that AI-suggested libraries are appropriate
6. **Security First**: Review AI code for security issues

### AI Tools We Support

- **GitHub Copilot**: Code completion and suggestions
- **ChatGPT/Claude**: Design discussions and problem-solving
- **OpenAI Codex**: Code generation and refactoring
- **AI Code Review Tools**: For automated review suggestions

## Code Standards

### Python Style Guide

We follow [PEP 8](https://pep8.org/) with some modifications:

- Line length: 88 characters (Black default)
- Use type hints for all function signatures
- Use docstrings for all public modules, classes, and functions

### Type Hints

```python
from typing import List, Dict, Optional

def calculate_route(
    waypoints: List[Dict[str, float]],
    avoid_highways: bool = False
) -> Optional[Dict[str, any]]:
    """Calculate the optimal route between waypoints."""
    pass
```

### Documentation

See [AI_FRIENDLY_GUIDELINES.md](AI_FRIENDLY_GUIDELINES.md) for comprehensive documentation standards.

**Key points:**

- Write docstrings for all public APIs
- Include examples in docstrings
- Document the "why" in comments, not the "what"
- Keep README.md up to date

### Code Organization

```python
# Standard library imports
import os
from datetime import datetime

# Third-party imports
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# Local application imports
from core.services.route_calculator import RouteCalculator
from api.models.route import RouteResponse
```

## Testing Requirements

### Test Coverage

- Aim for 80%+ code coverage
- All new features must include tests
- Bug fixes should include regression tests

### Test Structure

```python
# tests/unit/core/services/test_route_calculator.py

import pytest
from core.services.route_calculator import RouteCalculator

class TestRouteCalculator:
    """Tests for RouteCalculator service"""
    
    def test_calculate_distance_with_two_waypoints(self):
        """Should calculate correct distance between two points"""
        # Arrange
        waypoints = [
            {'lat': 51.5074, 'lon': -0.1278},
            {'lat': 48.8566, 'lon': 2.3522}
        ]
        calculator = RouteCalculator()
        
        # Act
        distance = calculator.calculate_distance(waypoints)
        
        # Assert
        assert 340 <= distance <= 350  # London to Paris ~344km
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=.

# Run specific test file
pytest tests/unit/core/services/test_route_calculator.py

# Run with verbose output
pytest -v
```

## Pull Request Process

### Before Submitting

1. **Update your branch**:
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. **Run tests**:
   ```bash
   pytest
   ```

3. **Run linters**:
   ```bash
   black .
   isort .
   pylint src/
   mypy src/
   ```

4. **Update documentation** if needed

5. **Test manually** if the change affects user-facing features

### PR Template

When creating a PR, include:

```markdown
## Description
Brief description of what this PR does

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
Describe the testing you've done

## AI Assistance
Note any AI tools used and how

## Screenshots
If UI changes, include before/after screenshots

## Checklist
- [ ] Code follows project style guidelines
- [ ] Self-review completed
- [ ] Code comments added where needed
- [ ] Documentation updated
- [ ] Tests added/updated
- [ ] All tests passing
- [ ] No new warnings
```

### Review Process

1. Automated checks must pass (CI/CD)
2. At least one maintainer approval required
3. Address all review comments
4. Keep PR focused and reasonably sized
5. Respond to feedback promptly

### After Merge

- Delete your feature branch
- Close related issues
- Update any relevant project boards

## Documentation

### What to Document

- **Public APIs**: Full docstrings with examples
- **Complex Logic**: Explain the reasoning
- **Configuration**: Document all settings
- **Architecture Decisions**: Create ADRs
- **Breaking Changes**: Update migration guides

### Documentation Locations

- **Code Documentation**: Inline docstrings and comments
- **API Documentation**: Auto-generated from code
- **User Guides**: `docs/tutorials/`
- **Architecture**: `docs/architecture/`
- **This Guide**: `CONTRIBUTING.md`

### Updating Documentation

When changing functionality:

1. Update relevant docstrings
2. Update README.md if needed
3. Update API documentation
4. Add examples if helpful
5. Create/update tutorials if user-facing

## Security

### Reporting Vulnerabilities

**Do not** open public issues for security vulnerabilities.

Instead:
1. Email security contact (to be added)
2. Include detailed description
3. Steps to reproduce
4. Potential impact

### Security Best Practices

- Never commit secrets or API keys
- Validate all user inputs
- Use parameterized queries
- Keep dependencies updated
- Review AI-generated code for security issues
- Use environment variables for sensitive data

## Getting Help

### Resources

- **Documentation**: Check README.md and docs/
- **Issues**: Search existing issues
- **Discussions**: Use GitHub Discussions for questions
- **AI Assistance**: Use AI tools to understand code

### Questions?

- Open a discussion on GitHub
- Tag issues with `question` label
- Join community chat (if available)

## Recognition

Contributors will be recognized in:
- CONTRIBUTORS.md file
- Release notes
- Project README (for significant contributions)

Thank you for contributing to Motorcycle Touring App! 🏍️
