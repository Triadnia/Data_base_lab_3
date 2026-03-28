import csv
from datetime import datetime
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import WeatherRecord, WindRecord

#DATABASE_URL = "postgresql://lab_user:lab_password@localhost:5432/lab3_db"
DB_URL = "mysql+pymysql://root:Lololoshka9878!@localhost:3306/lab3_mysql"

engine = create_engine(DB_URL)
Session = sessionmaker(bind=engine)

def load_data():
    session = Session()
    
    session.query(WindRecord).delete()
    session.query(WeatherRecord).delete()
    session.commit()

    with open("GlobalWeatherRepository.csv", mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        
        for row in reader:
            try:
                last_updated_date = datetime.strptime(row['last_updated'].split()[0], '%Y-%m-%d').date()
                
                sunrise_time = None
                if row['sunrise']:
                    try:
                        sunrise_time = datetime.strptime(row['sunrise'], '%I:%M %p').time()
                    except ValueError:
                        pass

                weather = WeatherRecord(
                    country=row['country'],
                    last_updated=last_updated_date,
                    sunrise=sunrise_time,
                )
                
                wind_kph = float(row['wind_kph']) if row['wind_kph'] else None
                wind_dir = row['wind_direction'] if row['wind_direction'] else None

                is_safe = True
                if wind_kph is not None:
                    if wind_kph >= 36.0:
                        is_safe = False
                    elif wind_kph >= 20.0 and wind_dir in ('N', 'NNW', 'NNE'):
                        is_safe = False

                wind = WindRecord(
                    wind_kph=wind_kph,
                    wind_degree=int(row['wind_degree']) if row['wind_degree'] else None,
                    wind_direction=wind_dir,
                    is_safe_to_go=is_safe,
                    weather=weather 
                )

                session.add(weather)
                session.add(wind)
            except Exception as e:
                pass
            
        session.commit()

if __name__ == "__main__":
    load_data()