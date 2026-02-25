import aiohttp
import asyncio
from typing import Dict, Any

class WeatherIngressAPI:
    """
    Pulls localized weather data (e.g., severe humidity drops, temperature spikes) 
    and adjusts the environmental tolerance equations for metal-cooling times automatically.
    """
    def __init__(self, location: str = "Pittsburgh, PA"):
        self.location = location
        self.base_cooling_time_minutes = 120.0
        
    async def fetch_current_weather(self) -> Dict[str, Any]:
        """
        Mock integration with OpenWeatherMap API to get factory external conditions.
        """
        print(f"[Weather Ingress] Fetching real-time meteorological data for steel mill at {self.location}...")
        await asyncio.sleep(0.5)
        
        # Mock weather data
        return {
            "temperature_celsius": 32.5,
            "humidity_percent": 88.0,
            "wind_speed_kmh": 15.2,
            "condition": "Humid/Hot"
        }
        
    def calculate_cooling_modifier(self, weather_data: Dict[str, Any]) -> float:
        """
        Adjusts the cooling time required for a 50-ton steel slab based on external humidity and heat.
        High heat + High humidity = significantly longer cooling times before the slab can be rolled safely.
        """
        temp = weather_data["temperature_celsius"]
        humidity = weather_data["humidity_percent"] / 100.0
        
        # Base modifier
        modifier = 1.0
        
        # If external temp is very high, cooling takes longer
        if temp > 25.0:
            modifier += (temp - 25.0) * 0.02
            
        # High humidity prevents efficient heat evaporation
        if humidity > 0.60:
            modifier += (humidity - 0.60) * 0.5
            
        return modifier
        
    async def get_adjusted_cooling_time(self) -> float:
        """Returns the dynamically adjusted cooling time for the MES scheduler."""
        weather = await self.fetch_current_weather()
        modifier = self.calculate_cooling_modifier(weather)
        
        adjusted_time = self.base_cooling_time_minutes * modifier
        print(f"[MES Cooling Logic] Standard Cooling: {self.base_cooling_time_minutes}m | Weather-Adjusted: {adjusted_time:.1f}m (Modifier: {modifier:.2f}x)")
        return adjusted_time
