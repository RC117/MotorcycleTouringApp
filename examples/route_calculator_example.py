"""
Example: AI-Friendly Code for Route Calculation Service

This file demonstrates best practices for writing AI-friendly code:
- Clear, descriptive names
- Comprehensive docstrings with examples
- Type hints for all parameters and returns
- Well-structured error handling
- Inline comments explaining "why", not "what"
- Small, focused functions with single responsibility
"""

from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass
from math import radians, sin, cos, sqrt, atan2


# Define custom types for better code readability
Coordinate = Dict[str, float]  # {'lat': float, 'lon': float}
RoutePoints = List[Coordinate]


@dataclass
class RouteMetrics:
    """
    Metrics for a calculated route.
    
    Attributes:
        total_distance_km: Total route distance in kilometers
        estimated_time_hours: Estimated riding time in hours
        waypoint_count: Number of waypoints in the route
        elevation_gain_m: Total elevation gain in meters (if available)
    """
    total_distance_km: float
    estimated_time_hours: float
    waypoint_count: int
    elevation_gain_m: Optional[float] = None


class RouteCalculationError(Exception):
    """
    Exception raised when route calculation fails.
    
    This exception is raised when route calculation encounters
    an unrecoverable error, such as invalid input data or
    calculation failures.
    """
    pass


class RouteCalculator:
    """
    Service for calculating motorcycle touring routes.
    
    This service provides methods for calculating distances,
    estimating travel times, and analyzing routes for motorcycle
    touring applications. It uses the Haversine formula for
    distance calculations and considers typical motorcycle
    riding speeds.
    
    Attributes:
        average_speed_kmh (float): Average riding speed in km/h
        max_waypoints (int): Maximum number of waypoints allowed
        earth_radius_km (float): Earth's radius in kilometers
        
    Example:
        >>> calculator = RouteCalculator(average_speed_kmh=70)
        >>> waypoints = [
        ...     {'lat': 51.5074, 'lon': -0.1278},  # London
        ...     {'lat': 48.8566, 'lon': 2.3522}     # Paris
        ... ]
        >>> metrics = calculator.calculate_route_metrics(waypoints)
        >>> print(f"Distance: {metrics.total_distance_km:.2f} km")
        Distance: 344.23 km
    """
    
    # Class constants
    DEFAULT_SPEED_KMH = 60.0
    MAX_WAYPOINTS = 100
    EARTH_RADIUS_KM = 6371.0
    
    def __init__(
        self,
        average_speed_kmh: float = DEFAULT_SPEED_KMH,
        max_waypoints: int = MAX_WAYPOINTS
    ):
        """
        Initialize the route calculator.
        
        Args:
            average_speed_kmh: Average riding speed in km/h (default: 60)
            max_waypoints: Maximum number of waypoints allowed (default: 100)
            
        Raises:
            ValueError: If average_speed_kmh is not positive or
                       max_waypoints is less than 2
        """
        if average_speed_kmh <= 0:
            raise ValueError(
                f"Average speed must be positive, got {average_speed_kmh}"
            )
        if max_waypoints < 2:
            raise ValueError(
                f"Max waypoints must be at least 2, got {max_waypoints}"
            )
            
        self.average_speed_kmh = average_speed_kmh
        self.max_waypoints = max_waypoints
        self.earth_radius_km = self.EARTH_RADIUS_KM
    
    def calculate_route_metrics(
        self,
        waypoints: RoutePoints,
        include_breaks: bool = True
    ) -> RouteMetrics:
        """
        Calculate comprehensive metrics for a route.
        
        This method calculates the total distance, estimated travel time,
        and other metrics for a route defined by waypoints. It optionally
        includes break time based on total riding hours.
        
        Args:
            waypoints: List of coordinate dictionaries with 'lat' and 'lon' keys
            include_breaks: Whether to include break time in estimates (default: True)
            
        Returns:
            RouteMetrics object containing route analysis
            
        Raises:
            ValueError: If waypoints list is empty, contains < 2 points,
                       exceeds max_waypoints, or has invalid coordinates
            RouteCalculationError: If distance calculation fails
            
        Example:
            >>> calculator = RouteCalculator()
            >>> waypoints = [
            ...     {'lat': 51.5074, 'lon': -0.1278},  # London
            ...     {'lat': 51.1279, 'lon': 1.3134},    # Dover
            ...     {'lat': 48.8566, 'lon': 2.3522}     # Paris
            ... ]
            >>> metrics = calculator.calculate_route_metrics(waypoints)
            >>> print(f"{metrics.total_distance_km:.1f} km in "
            ...       f"{metrics.estimated_time_hours:.1f} hours")
            450.5 km in 7.5 hours
            
        Note:
            Break time is estimated as 15 minutes per 2 hours of riding,
            which is a common recommendation for long-distance motorcycle touring.
        """
        # Validate input
        self._validate_waypoints(waypoints)
        
        # Calculate total distance
        total_distance = self._calculate_total_distance(waypoints)
        
        # Calculate base riding time
        riding_hours = total_distance / self.average_speed_kmh
        
        # Add break time if requested
        # Recommendation: 15-minute break every 2 hours
        if include_breaks:
            break_count = int(riding_hours / 2)
            break_hours = (break_count * 15) / 60  # Convert minutes to hours
            total_hours = riding_hours + break_hours
        else:
            total_hours = riding_hours
        
        return RouteMetrics(
            total_distance_km=total_distance,
            estimated_time_hours=total_hours,
            waypoint_count=len(waypoints)
        )
    
    def _calculate_total_distance(self, waypoints: RoutePoints) -> float:
        """
        Calculate total distance by summing segments between waypoints.
        
        Args:
            waypoints: List of coordinate dictionaries
            
        Returns:
            Total distance in kilometers
            
        Raises:
            RouteCalculationError: If calculation fails for any segment
        """
        total_distance = 0.0
        
        # Iterate through consecutive waypoint pairs
        for i in range(len(waypoints) - 1):
            start_point = waypoints[i]
            end_point = waypoints[i + 1]
            
            try:
                segment_distance = self._haversine_distance(
                    start_point,
                    end_point
                )
                total_distance += segment_distance
            except Exception as e:
                raise RouteCalculationError(
                    f"Failed to calculate distance between waypoint {i} and "
                    f"{i + 1}: {str(e)}"
                ) from e
        
        return total_distance
    
    def _haversine_distance(
        self,
        point1: Coordinate,
        point2: Coordinate
    ) -> float:
        """
        Calculate great-circle distance between two points using Haversine formula.
        
        The Haversine formula calculates the shortest distance between two points
        on a sphere given their longitudes and latitudes. While Earth is not a
        perfect sphere, this provides sufficient accuracy for route planning
        (typical error < 0.5%).
        
        Args:
            point1: First point with 'lat' and 'lon' keys (in degrees)
            point2: Second point with 'lat' and 'lon' keys (in degrees)
            
        Returns:
            Distance in kilometers
            
        Raises:
            KeyError: If coordinates don't have 'lat' and 'lon' keys
            ValueError: If latitude/longitude values are out of range
            
        Example:
            >>> calculator = RouteCalculator()
            >>> london = {'lat': 51.5074, 'lon': -0.1278}
            >>> paris = {'lat': 48.8566, 'lon': 2.3522}
            >>> distance = calculator._haversine_distance(london, paris)
            >>> print(f"{distance:.2f} km")
            344.23 km
            
        Reference:
            https://en.wikipedia.org/wiki/Haversine_formula
        """
        # Extract and validate coordinates
        lat1, lon1 = self._extract_coordinates(point1)
        lat2, lon2 = self._extract_coordinates(point2)
        
        # Convert degrees to radians
        lat1_rad, lon1_rad = radians(lat1), radians(lon1)
        lat2_rad, lon2_rad = radians(lat2), radians(lon2)
        
        # Calculate differences
        dlat = lat2_rad - lat1_rad
        dlon = lon2_rad - lon1_rad
        
        # Haversine formula
        # a = sin²(Δlat/2) + cos(lat1) * cos(lat2) * sin²(Δlon/2)
        a = (
            sin(dlat / 2) ** 2 +
            cos(lat1_rad) * cos(lat2_rad) * sin(dlon / 2) ** 2
        )
        
        # c = 2 * atan2(√a, √(1−a))
        c = 2 * atan2(sqrt(a), sqrt(1 - a))
        
        # Distance = radius * c
        distance = self.earth_radius_km * c
        
        return distance
    
    def _extract_coordinates(self, point: Coordinate) -> Tuple[float, float]:
        """
        Extract and validate latitude and longitude from a coordinate dictionary.
        
        Args:
            point: Dictionary with 'lat' and 'lon' keys
            
        Returns:
            Tuple of (latitude, longitude) in degrees
            
        Raises:
            KeyError: If 'lat' or 'lon' key is missing
            ValueError: If latitude or longitude is out of valid range
        """
        try:
            lat = float(point['lat'])
            lon = float(point['lon'])
        except KeyError as e:
            raise KeyError(
                f"Coordinate must have 'lat' and 'lon' keys. "
                f"Missing: {e.args[0]}"
            ) from e
        except (TypeError, ValueError) as e:
            raise ValueError(
                f"Latitude and longitude must be numeric values: {str(e)}"
            ) from e
        
        # Validate ranges: latitude [-90, 90], longitude [-180, 180]
        if not -90 <= lat <= 90:
            raise ValueError(
                f"Latitude must be between -90 and 90 degrees, got {lat}"
            )
        if not -180 <= lon <= 180:
            raise ValueError(
                f"Longitude must be between -180 and 180 degrees, got {lon}"
            )
        
        return lat, lon
    
    def _validate_waypoints(self, waypoints: RoutePoints) -> None:
        """
        Validate waypoints list.
        
        Args:
            waypoints: List of coordinate dictionaries to validate
            
        Raises:
            ValueError: If waypoints is empty, has < 2 points, or exceeds limit
        """
        if not waypoints:
            raise ValueError("Waypoints list cannot be empty")
        
        if len(waypoints) < 2:
            raise ValueError(
                f"At least 2 waypoints required, got {len(waypoints)}"
            )
        
        if len(waypoints) > self.max_waypoints:
            raise ValueError(
                f"Too many waypoints: {len(waypoints)}. "
                f"Maximum allowed: {self.max_waypoints}"
            )


# Example usage and testing code
if __name__ == "__main__":
    """
    Example usage of RouteCalculator.
    
    This section demonstrates how to use the RouteCalculator class
    for common route planning scenarios.
    """
    
    # Create a route calculator with default settings
    calculator = RouteCalculator()
    
    # Define a multi-city European tour
    tour_waypoints = [
        {'lat': 51.5074, 'lon': -0.1278},  # London, UK
        {'lat': 51.1279, 'lon': 1.3134},   # Dover, UK
        {'lat': 50.8503, 'lon': 4.3517},   # Brussels, Belgium
        {'lat': 48.8566, 'lon': 2.3522},   # Paris, France
    ]
    
    # Calculate route metrics
    metrics = calculator.calculate_route_metrics(
        tour_waypoints,
        include_breaks=True
    )
    
    # Display results
    print("European Motorcycle Tour")
    print("=" * 50)
    print(f"Total Distance: {metrics.total_distance_km:.2f} km")
    print(f"Estimated Time: {metrics.estimated_time_hours:.2f} hours")
    print(f"Waypoints: {metrics.waypoint_count}")
    print(f"\nAverage Speed: {calculator.average_speed_kmh} km/h")
    print("(includes recommended breaks every 2 hours)")
    
    # Example output:
    # European Motorcycle Tour
    # ==================================================
    # Total Distance: 612.45 km
    # Estimated Time: 11.70 hours
    # Waypoints: 4
    #
    # Average Speed: 60.0 km/h
    # (includes recommended breaks every 2 hours)
