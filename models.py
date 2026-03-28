from sqlalchemy import Column, Integer, String, Float, Enum, Date, Time, ForeignKey, Boolean
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class WeatherRecord(Base):
    __tablename__ = "weather_data"

    id = Column(Integer, primary_key=True, autoincrement=True)
    
    country = Column(String(100), nullable=False)
    last_updated = Column(Date, nullable=False)
    sunrise = Column(Time, nullable=True)

    wind_info = relationship("WindRecord", back_populates="weather", uselist=False, cascade="all, delete-orphan")

class WindRecord(Base):
    __tablename__ = "wind_data"

    id = Column(Integer, primary_key=True, autoincrement=True)
    weather_id = Column(Integer, ForeignKey("weather_data.id", ondelete="CASCADE"), nullable=False, unique=True)

    wind_kph = Column(Float, nullable=True)
    wind_degree = Column(Integer, nullable=True)
    wind_direction = Column(
        Enum("N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE", "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW", name="winddirectionenum"), 
        nullable=True
    )

    is_safe_to_go = Column(Boolean, nullable=True)

    weather = relationship("WeatherRecord", back_populates="wind_info")