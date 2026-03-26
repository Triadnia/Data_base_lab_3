from sqlalchemy import Column, Integer, String, Float, Enum, Date, Time
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class WeatherRecord(Base):
    __tablename__ = 'weather_data'

    id = Column(Integer, primary_key=True, autoincrement=True)
    
    country = Column(String, nullable=False)
    last_updated = Column(Date, nullable=False)
    sunrise = Column(Time, nullable=True)

    wind_kph = Column(Float, nullable=True)
    wind_degree = Column(Integer, nullable=True)
    wind_direction = Column(
        Enum('N', 'NNE', 'NE', 'ENE', 'E', 'ESE', 'SE', 'SSE', 'S', 'SSW', 'SW', 'WSW', 'W', 'WNW', 'NW', 'NNW', name='winddirectionenum'), 
        nullable=True
    )