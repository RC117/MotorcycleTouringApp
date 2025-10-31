"""
Example: AI Agent for Route Optimization

This file demonstrates how to integrate AI agents into the application
in an AI-friendly way:
- Clear separation of concerns
- Configurable AI providers
- Template-based prompts
- Comprehensive error handling
- Logging for debugging
"""

from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from enum import Enum
import json
import os
from datetime import datetime


class AIProvider(Enum):
    """Supported AI providers for route optimization."""
    OPENAI = "openai"
    ANTHROPIC = "anthropic"
    DEEPSEEK = "deepseek"


@dataclass
class RouteOptimizationRequest:
    """
    Request data for route optimization.
    
    Attributes:
        waypoints: List of coordinate dictionaries
        preferences: User preferences (scenic, fast, safe, etc.)
        motorcycle_type: Type of motorcycle (touring, sport, adventure, etc.)
        experience_level: Rider experience (beginner, intermediate, expert)
        avoid: List of things to avoid (highways, tolls, etc.)
    """
    waypoints: List[Dict[str, float]]
    preferences: List[str]
    motorcycle_type: str
    experience_level: str = "intermediate"
    avoid: Optional[List[str]] = None


@dataclass
class RouteOptimizationResponse:
    """
    Response from route optimization AI agent.
    
    Attributes:
        optimized_waypoints: Optimized list of waypoints
        estimated_duration_hours: Estimated riding time
        scenic_score: Scenic value score (0-100)
        difficulty_level: Route difficulty (easy, moderate, challenging)
        recommendations: List of recommendations
        warnings: List of warnings or cautions
        points_of_interest: Notable locations along the route
    """
    optimized_waypoints: List[Dict[str, float]]
    estimated_duration_hours: float
    scenic_score: int
    difficulty_level: str
    recommendations: List[str]
    warnings: List[str]
    points_of_interest: List[Dict[str, Any]]


class RouteOptimizerAgent:
    """
    AI agent for optimizing motorcycle touring routes.
    
    This agent uses large language models to analyze and optimize
    motorcycle routes based on user preferences, road conditions,
    scenic value, and safety considerations.
    
    The agent can:
    - Suggest alternative waypoints for better scenery
    - Identify points of interest along the route
    - Warn about challenging road conditions
    - Optimize for rider experience level
    - Consider motorcycle type capabilities
    
    Example:
        >>> agent = RouteOptimizerAgent(
        ...     provider=AIProvider.OPENAI,
        ...     api_key=os.getenv("OPENAI_API_KEY")
        ... )
        >>> request = RouteOptimizationRequest(
        ...     waypoints=[...],
        ...     preferences=["scenic", "safe"],
        ...     motorcycle_type="touring",
        ...     experience_level="intermediate"
        ... )
        >>> response = agent.optimize_route(request)
        >>> print(f"Scenic score: {response.scenic_score}/100")
    """
    
    # Default model configurations for each provider
    DEFAULT_MODELS = {
        AIProvider.OPENAI: "gpt-4-turbo-preview",
        AIProvider.ANTHROPIC: "claude-3-opus-20240229",
        AIProvider.DEEPSEEK: "deepseek-chat"
    }
    
    # Temperature settings (lower = more consistent, higher = more creative)
    DEFAULT_TEMPERATURE = 0.7
    
    # Maximum tokens for response
    MAX_TOKENS = 2000
    
    def __init__(
        self,
        provider: AIProvider = AIProvider.OPENAI,
        api_key: Optional[str] = None,
        model: Optional[str] = None,
        temperature: float = DEFAULT_TEMPERATURE,
        enable_logging: bool = True
    ):
        """
        Initialize the route optimizer AI agent.
        
        Args:
            provider: AI provider to use (default: OpenAI)
            api_key: API key for the provider (reads from env if not provided)
            model: Specific model to use (uses default for provider if not set)
            temperature: Sampling temperature 0.0-1.0 (default: 0.7)
            enable_logging: Whether to log AI interactions (default: True)
            
        Raises:
            ValueError: If API key is not provided and not in environment
            
        Example:
            >>> # Using environment variable
            >>> agent = RouteOptimizerAgent()
            
            >>> # Explicit configuration
            >>> agent = RouteOptimizerAgent(
            ...     provider=AIProvider.ANTHROPIC,
            ...     api_key="sk-ant-...",
            ...     model="claude-3-sonnet-20240229",
            ...     temperature=0.5
            ... )
        """
        self.provider = provider
        self.model = model or self.DEFAULT_MODELS[provider]
        self.temperature = temperature
        self.enable_logging = enable_logging
        
        # Get API key from parameter or environment
        if api_key:
            self.api_key = api_key
        else:
            env_var_name = f"{provider.value.upper()}_API_KEY"
            self.api_key = os.getenv(env_var_name)
            
            if not self.api_key:
                raise ValueError(
                    f"API key not found. Provide 'api_key' parameter or set "
                    f"{env_var_name} environment variable."
                )
        
        # Initialize the appropriate client
        self._initialize_client()
    
    def _initialize_client(self) -> None:
        """
        Initialize the AI client based on the provider.
        
        This method sets up the appropriate SDK client for the selected
        AI provider. It's a separate method to allow for lazy initialization
        and easier testing.
        """
        if self.provider == AIProvider.OPENAI:
            # In a real implementation, this would import and initialize OpenAI client
            # from openai import OpenAI
            # self.client = OpenAI(api_key=self.api_key)
            self.client = None  # Placeholder for example
            
        elif self.provider == AIProvider.ANTHROPIC:
            # In a real implementation:
            # from anthropic import Anthropic
            # self.client = Anthropic(api_key=self.api_key)
            self.client = None  # Placeholder for example
            
        elif self.provider == AIProvider.DEEPSEEK:
            # In a real implementation:
            # import deepseek
            # self.client = deepseek.Client(api_key=self.api_key)
            self.client = None  # Placeholder for example
    
    def optimize_route(
        self,
        request: RouteOptimizationRequest
    ) -> RouteOptimizationResponse:
        """
        Optimize a route using AI.
        
        This method sends the route optimization request to the AI provider
        and parses the response into a structured format.
        
        Args:
            request: Route optimization request with waypoints and preferences
            
        Returns:
            Structured response with optimized route and recommendations
            
        Raises:
            ValueError: If request is invalid
            RuntimeError: If AI provider returns an error
            
        Example:
            >>> request = RouteOptimizationRequest(
            ...     waypoints=[
            ...         {'lat': 51.5074, 'lon': -0.1278},
            ...         {'lat': 48.8566, 'lon': 2.3522}
            ...     ],
            ...     preferences=["scenic"],
            ...     motorcycle_type="adventure",
            ...     avoid=["highways"]
            ... )
            >>> response = agent.optimize_route(request)
            >>> for rec in response.recommendations:
            ...     print(f"- {rec}")
        """
        # Validate request
        self._validate_request(request)
        
        # Build the prompt
        prompt = self._build_optimization_prompt(request)
        
        # Log the request if enabled
        if self.enable_logging:
            self._log_interaction("request", prompt)
        
        # Call the AI provider
        ai_response = self._call_ai_provider(prompt)
        
        # Log the response if enabled
        if self.enable_logging:
            self._log_interaction("response", ai_response)
        
        # Parse and structure the response
        structured_response = self._parse_ai_response(ai_response)
        
        return structured_response
    
    def _build_optimization_prompt(
        self,
        request: RouteOptimizationRequest
    ) -> str:
        """
        Build the prompt for route optimization.
        
        This method constructs a detailed prompt that provides the AI
        with all necessary context to optimize the route effectively.
        
        Args:
            request: Route optimization request
            
        Returns:
            Formatted prompt string
            
        Note:
            This prompt template can be extracted to a separate file
            (ai-agents/prompts/route_optimization.py) for easier
            maintenance and version control.
        """
        # Format waypoints for the prompt
        waypoints_str = "\n".join([
            f"  {i+1}. Latitude: {wp['lat']}, Longitude: {wp['lon']}"
            for i, wp in enumerate(request.waypoints)
        ])
        
        # Format preferences
        preferences_str = ", ".join(request.preferences)
        
        # Format things to avoid
        avoid_str = ", ".join(request.avoid) if request.avoid else "None"
        
        # Build the prompt
        prompt = f"""You are an expert motorcycle touring route planner with extensive knowledge of:
- Scenic roads and routes across regions
- Road conditions and difficulty levels
- Points of interest for motorcyclists
- Safety considerations for different experience levels
- Motorcycle capabilities by type

Optimize the following motorcycle route:

WAYPOINTS:
{waypoints_str}

RIDER PROFILE:
- Motorcycle Type: {request.motorcycle_type}
- Experience Level: {request.experience_level}
- Preferences: {preferences_str}
- Avoid: {avoid_str}

TASK:
Analyze this route and provide:
1. Optimized waypoints (you may add intermediate points for better routing)
2. Estimated riding duration including recommended breaks
3. Scenic score (0-100, where 100 is exceptionally scenic)
4. Difficulty level (easy, moderate, challenging, expert)
5. Specific recommendations for this route
6. Any warnings or cautions
7. Notable points of interest along the way

RESPONSE FORMAT:
Provide your response as a JSON object with this structure:
{{
  "optimized_waypoints": [
    {{"lat": 51.5074, "lon": -0.1278, "name": "London"}},
    ...
  ],
  "estimated_duration_hours": 8.5,
  "scenic_score": 75,
  "difficulty_level": "moderate",
  "recommendations": [
    "Take B-road through Cotswolds for better scenery",
    ...
  ],
  "warnings": [
    "Narrow roads near waypoint 3 - reduce speed",
    ...
  ],
  "points_of_interest": [
    {{
      "name": "Historic Castle",
      "lat": 51.2,
      "lon": -0.5,
      "type": "attraction",
      "description": "Medieval castle with scenic viewpoint"
    }},
    ...
  ]
}}

Provide ONLY the JSON response, no additional text."""

        return prompt
    
    def _call_ai_provider(self, prompt: str) -> str:
        """
        Call the AI provider with the prompt.
        
        Args:
            prompt: The formatted prompt
            
        Returns:
            Raw response from the AI provider
            
        Raises:
            RuntimeError: If AI provider returns an error
            
        Note:
            This is a placeholder. In a real implementation, this would
            call the actual AI provider API.
        """
        # In a real implementation, this would call the AI provider
        # For example, with OpenAI:
        #
        # response = self.client.chat.completions.create(
        #     model=self.model,
        #     messages=[{"role": "user", "content": prompt}],
        #     temperature=self.temperature,
        #     max_tokens=self.MAX_TOKENS
        # )
        # return response.choices[0].message.content
        
        # Placeholder response for example purposes
        return json.dumps({
            "optimized_waypoints": [
                {"lat": 51.5074, "lon": -0.1278, "name": "London"},
                {"lat": 48.8566, "lon": 2.3522, "name": "Paris"}
            ],
            "estimated_duration_hours": 8.5,
            "scenic_score": 75,
            "difficulty_level": "moderate",
            "recommendations": [
                "Consider stopping in Canterbury for lunch",
                "Use ferry from Dover to Calais for channel crossing"
            ],
            "warnings": [
                "Heavy traffic expected near Paris - allow extra time"
            ],
            "points_of_interest": [
                {
                    "name": "Canterbury Cathedral",
                    "lat": 51.28,
                    "lon": 1.08,
                    "type": "attraction",
                    "description": "Historic cathedral and UNESCO site"
                }
            ]
        })
    
    def _parse_ai_response(self, response: str) -> RouteOptimizationResponse:
        """
        Parse the AI response into a structured object.
        
        Args:
            response: Raw JSON response from AI
            
        Returns:
            Structured RouteOptimizationResponse
            
        Raises:
            ValueError: If response is not valid JSON or missing required fields
        """
        try:
            data = json.loads(response)
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON response from AI: {str(e)}") from e
        
        # Validate required fields
        required_fields = [
            'optimized_waypoints', 'estimated_duration_hours',
            'scenic_score', 'difficulty_level', 'recommendations',
            'warnings', 'points_of_interest'
        ]
        
        missing_fields = [
            field for field in required_fields if field not in data
        ]
        
        if missing_fields:
            raise ValueError(
                f"AI response missing required fields: {', '.join(missing_fields)}"
            )
        
        return RouteOptimizationResponse(**data)
    
    def _validate_request(self, request: RouteOptimizationRequest) -> None:
        """
        Validate the optimization request.
        
        Args:
            request: Request to validate
            
        Raises:
            ValueError: If request is invalid
        """
        if not request.waypoints or len(request.waypoints) < 2:
            raise ValueError("Request must have at least 2 waypoints")
        
        if not request.motorcycle_type:
            raise ValueError("Motorcycle type is required")
        
        # Add more validation as needed
    
    def _log_interaction(self, interaction_type: str, content: str) -> None:
        """
        Log AI interactions for debugging and monitoring.
        
        Args:
            interaction_type: Type of interaction ('request' or 'response')
            content: Content to log
            
        Note:
            In production, this should write to a proper logging system
            with appropriate log levels and rotation.
        """
        timestamp = datetime.now().isoformat()
        log_entry = {
            "timestamp": timestamp,
            "type": interaction_type,
            "provider": self.provider.value,
            "model": self.model,
            "content": content[:500]  # Truncate for brevity
        }
        
        # In production, use proper logging:
        # logger.info(f"AI {interaction_type}", extra=log_entry)
        
        # For now, just print (for example purposes)
        print(f"[{timestamp}] AI {interaction_type} to {self.provider.value}")


# Example usage
if __name__ == "__main__":
    """
    Example usage of RouteOptimizerAgent.
    
    This demonstrates how to use the AI agent for route optimization
    in a motorcycle touring application.
    """
    
    # Create the agent
    # In production, API key would come from environment variable
    agent = RouteOptimizerAgent(
        provider=AIProvider.OPENAI,
        enable_logging=True
    )
    
    # Create an optimization request
    request = RouteOptimizationRequest(
        waypoints=[
            {'lat': 51.5074, 'lon': -0.1278},  # London
            {'lat': 48.8566, 'lon': 2.3522}     # Paris
        ],
        preferences=["scenic", "safe"],
        motorcycle_type="adventure",
        experience_level="intermediate",
        avoid=["highways", "tolls"]
    )
    
    # Optimize the route
    response = agent.optimize_route(request)
    
    # Display results
    print("\nRoute Optimization Results")
    print("=" * 50)
    print(f"Scenic Score: {response.scenic_score}/100")
    print(f"Difficulty: {response.difficulty_level}")
    print(f"Estimated Duration: {response.estimated_duration_hours:.1f} hours")
    print(f"\nRecommendations:")
    for rec in response.recommendations:
        print(f"  - {rec}")
    print(f"\nWarnings:")
    for warning in response.warnings:
        print(f"  ⚠ {warning}")
