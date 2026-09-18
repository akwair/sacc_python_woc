from dataclasses import dataclass
from typing import Optional

@dataclass
class WeatherData:
    temperature: float
    humidity: int
    description: str
    wind_speed: float
    city: str
    
    def __str__(self):
        return f"Weather in {self.city}: {self.description}, Temperature: {self.temperature}°C, Humidity: {self.humidity}%, Wind Speed: {self.wind_speed} m/s"

@dataclass
class StoryRequest:
    topic: str
    style: str
    length: str
    
    def __str__(self):
        return f"Story request - Topic: {self.topic}, Style: {self.style}, Length: {self.length}"

@dataclass
class StoryResponse:
    content: str
    filename: str
    
    def __str__(self):
        return f"Story saved to {self.filename}"