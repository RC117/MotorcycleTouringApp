# Motorcycle Touring App

A comprehensive application for motorcycle touring enthusiasts to plan, track, and share their touring experiences.

## Project Overview

This application helps motorcyclists:
- Plan touring routes with weather and road condition awareness
- Track rides and collect statistics
- Share experiences with the community
- Discover popular touring destinations
- Manage motorcycle maintenance schedules

## Technology Stack

- **Backend**: Python with FastAPI
- **AI Integration**: OpenAI, Anthropic Claude, DeepSeek
- **API Integration**: GitHub API via PyGithub
- **Environment Management**: python-dotenv

## Project Structure

```
MotorcycleTouringApp/
├── ai-agents/           # AI agent configurations and requirements
│   └── requirements.txt # Python dependencies for AI agents
├── .env                 # Environment variables (not committed)
└── README.md           # This file
```

## Setup Instructions

### Prerequisites

- Python 3.8+
- pip (Python package manager)

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/RC117/MotorcycleTouringApp.git
   cd MotorcycleTouringApp
   ```

2. Install dependencies:
   ```bash
   pip install -r ai-agents/requirements.txt
   ```

3. Configure environment variables:
   - Copy `.env.example` to `.env`
   - Add your API keys:
     - `GITHUB_TOKEN`: Your GitHub personal access token
     - `ANTHROPIC_API_KEY`: Your Anthropic API key
     - `OPENAI_API_KEY`: Your OpenAI API key
     - `DEEPSEEK_API_KEY`: Your DeepSeek API key

## AI-Friendly Features

This project is designed to work seamlessly with AI assistants. See [AI_FRIENDLY_GUIDELINES.md](AI_FRIENDLY_GUIDELINES.md) for details on:
- Code documentation standards
- Project structure conventions
- API documentation
- Testing practices
- Contribution guidelines for AI collaboration

## Development

### Running the Application

```bash
# Start the FastAPI server
uvicorn main:app --reload
```

### API Documentation

Once running, access the interactive API documentation at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on contributing to this project, including how to work effectively with AI assistants.

## Security

- Never commit API keys or sensitive data to the repository
- Use environment variables for all sensitive configuration
- Review the `.gitignore` file to ensure sensitive files are excluded

## License

[License information to be added]

## Contact

For questions or support, please open an issue on GitHub.
