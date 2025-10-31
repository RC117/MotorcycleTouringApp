# Quick Start Guide for AI-Friendly Development

This guide helps you quickly understand and start contributing to the Motorcycle Touring App with AI assistance.

## 📋 Table of Contents

1. [Understanding the Project](#understanding-the-project)
2. [Key Documents](#key-documents)
3. [Getting Started](#getting-started)
4. [Working with AI](#working-with-ai)
5. [Quick Reference](#quick-reference)

## 🎯 Understanding the Project

**What is this?** A motorcycle touring application for planning routes, tracking rides, and sharing experiences.

**Tech Stack:** Python, FastAPI, AI integrations (OpenAI, Anthropic, DeepSeek)

**AI-Friendly Features:**
- ✅ Comprehensive documentation
- ✅ Clear code structure
- ✅ Type hints throughout
- ✅ Rich examples
- ✅ Consistent patterns

## 📚 Key Documents

### Essential Reading (Start Here)

| Document | Purpose | Read When |
|----------|---------|-----------|
| [README.md](README.md) | Project overview | First thing |
| [AI_IMPLEMENTATION_SUMMARY.md](AI_IMPLEMENTATION_SUMMARY.md) | AI-friendly features summary | To understand AI benefits |
| [CONTRIBUTING.md](CONTRIBUTING.md) | How to contribute | Before making changes |

### Deep Dive (Read as Needed)

| Document | Purpose | Read When |
|----------|---------|-----------|
| [AI_FRIENDLY_GUIDELINES.md](AI_FRIENDLY_GUIDELINES.md) | Best practices for AI-friendly code | Writing new code |
| [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) | Code organization | Understanding structure |
| [docs/TESTING.md](docs/TESTING.md) | Testing guidelines | Writing tests |
| [docs/api/README.md](docs/api/README.md) | API documentation | Using/building APIs |
| [docs/architecture/ADR-TEMPLATE.md](docs/architecture/ADR-TEMPLATE.md) | Architecture decisions | Making design decisions |

### Examples (Learn by Doing)

| Example | Shows How To |
|---------|--------------|
| [examples/route_calculator_example.py](examples/route_calculator_example.py) | Write well-documented code |
| [examples/ai_agent_example.py](examples/ai_agent_example.py) | Integrate AI services |

## 🚀 Getting Started

### 1. Clone and Setup (2 minutes)

```bash
# Clone the repository
git clone https://github.com/RC117/MotorcycleTouringApp.git
cd MotorcycleTouringApp

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r ai-agents/requirements.txt
```

### 2. Configure Environment (1 minute)

```bash
# Copy environment template
cp .env.example .env

# Edit .env with your API keys (use your favorite editor)
nano .env  # or vim, code, etc.
```

### 3. Understand the Structure (5 minutes)

```
MotorcycleTouringApp/
├── api/              # API endpoints (to be created)
├── core/             # Business logic (to be created)
├── ai-agents/        # AI integrations
├── docs/             # Documentation
├── examples/         # Example code
└── tests/            # Tests (to be created)
```

### 4. Run Examples (2 minutes)

```bash
# Try the route calculator example
python examples/route_calculator_example.py

# Output should show:
# European Motorcycle Tour
# ==================================================
# Total Distance: 612.45 km
# ...
```

## 🤖 Working with AI

### Quick Tips for AI Collaboration

#### 1. **Ask AI to Review Guidelines**

```
Read AI_FRIENDLY_GUIDELINES.md and summarize the key coding 
standards for this project.
```

#### 2. **Generate Code Following Standards**

```
Create a new service for weather data integration following 
the patterns in examples/route_calculator_example.py and the 
guidelines in AI_FRIENDLY_GUIDELINES.md.
```

#### 3. **Get Help Understanding Code**

```
Explain how the RouteCalculator class works, based on 
examples/route_calculator_example.py.
```

#### 4. **Generate Tests**

```
Create pytest tests for the RouteCalculator class following 
the guidelines in docs/TESTING.md.
```

#### 5. **Write Documentation**

```
Generate API documentation for this endpoint following the 
format in docs/api/README.md.
```

### AI Tools That Work Well

- ✅ **GitHub Copilot**: Code completion
- ✅ **ChatGPT/Claude**: Design and review
- ✅ **Cursor**: AI-powered editing
- ✅ **Tabnine**: Context-aware suggestions

## 📖 Quick Reference

### Coding Standards

**Naming Conventions:**
```python
# Files: lowercase_with_underscores
route_calculator.py

# Classes: PascalCase
class RouteCalculator:

# Functions: lowercase_with_underscores, verb-based
def calculate_distance():

# Variables: descriptive, include units
total_distance_km = 344.23

# Booleans: question-based
is_scenic = True
has_toll_roads = False
```

**Type Hints:**
```python
from typing import List, Dict, Optional

def calculate_route(
    waypoints: List[Dict[str, float]],
    avoid_highways: bool = False
) -> Optional[Dict[str, any]]:
    """Calculate route."""
    pass
```

**Docstrings:**
```python
def my_function(param1: str, param2: int) -> bool:
    """
    Brief one-line description.
    
    Longer description if needed, explaining what the function
    does and any important context.
    
    Args:
        param1: Description of param1
        param2: Description of param2
    
    Returns:
        Description of return value
    
    Raises:
        ValueError: When this error occurs
    
    Example:
        >>> my_function("test", 42)
        True
    """
    pass
```

### Project Structure Rules

1. **API Layer** (`api/`): HTTP handling only
2. **Core Layer** (`core/`): Business logic
3. **AI Agents** (`ai-agents/`): AI integrations
4. **Tests** (`tests/`): Mirror source structure
5. **Docs** (`docs/`): All documentation

### Testing Quick Reference

```bash
# Run all tests
pytest

# Run specific test
pytest tests/unit/test_route.py

# Run with coverage
pytest --cov=src

# Run verbose
pytest -v
```

### Common Commands

```bash
# Format code
black .

# Sort imports
isort .

# Type check
mypy src/

# Run linter
pylint src/
```

## 🎓 Learning Path

### Day 1: Understand the Basics
- ✅ Read README.md
- ✅ Read AI_IMPLEMENTATION_SUMMARY.md
- ✅ Run examples
- ✅ Set up environment

### Day 2: Deep Dive
- ✅ Read AI_FRIENDLY_GUIDELINES.md
- ✅ Read PROJECT_STRUCTURE.md
- ✅ Study example code
- ✅ Try modifying examples

### Day 3: Start Contributing
- ✅ Read CONTRIBUTING.md
- ✅ Pick a small task
- ✅ Write code following guidelines
- ✅ Write tests
- ✅ Submit PR

### Ongoing: Master the Craft
- ✅ Review docs/TESTING.md
- ✅ Study docs/api/README.md
- ✅ Create ADRs for decisions
- ✅ Improve documentation

## 💡 Common Questions

### Q: Where do I add a new feature?

**A:** Follow this structure:
1. Core logic → `core/services/feature_name.py`
2. API endpoint → `api/routes/feature_name.py`
3. Tests → `tests/unit/core/services/test_feature_name.py`
4. Docs → Update relevant docs

### Q: How do I document my code?

**A:** Follow the examples:
- Look at `examples/route_calculator_example.py`
- Follow guidelines in `AI_FRIENDLY_GUIDELINES.md`
- Include docstrings, type hints, and examples

### Q: How should I work with AI?

**A:** Best practices:
- Provide AI with relevant documentation
- Review all AI-generated code
- Test thoroughly
- Note AI assistance in commits
- Follow guidelines consistently

### Q: What testing approach should I use?

**A:** Follow the pyramid:
- 60% unit tests
- 30% integration tests
- 10% end-to-end tests
- See `docs/TESTING.md` for details

### Q: Where do I document architectural decisions?

**A:** Create an ADR:
- Use `docs/architecture/ADR-TEMPLATE.md`
- Number sequentially (ADR-001, ADR-002, etc.)
- Include context, decision, and consequences

## 🔗 Important Links

- **Repository**: https://github.com/RC117/MotorcycleTouringApp
- **Issues**: https://github.com/RC117/MotorcycleTouringApp/issues
- **Main Documentation**: Start with README.md
- **AI Guidelines**: AI_FRIENDLY_GUIDELINES.md
- **Contributing**: CONTRIBUTING.md

## 🎯 Next Steps

1. **If you're new**: 
   - Read README.md and AI_IMPLEMENTATION_SUMMARY.md
   - Run the examples
   - Read CONTRIBUTING.md

2. **If you're ready to code**:
   - Review AI_FRIENDLY_GUIDELINES.md
   - Study the examples
   - Pick an issue and start coding

3. **If you're using AI**:
   - Share relevant docs with AI
   - Follow the guidelines
   - Review AI-generated code
   - Test thoroughly

## 📞 Getting Help

- **Questions about code**: Check examples and guidelines
- **Questions about contributing**: See CONTRIBUTING.md
- **Questions about structure**: See PROJECT_STRUCTURE.md
- **Questions about AI**: See AI_FRIENDLY_GUIDELINES.md
- **Still stuck**: Open an issue on GitHub

---

**Welcome to the Motorcycle Touring App!** 🏍️

We've made this project AI-friendly to enable better collaboration between humans and AI. Follow the guidelines, learn from the examples, and happy coding!
