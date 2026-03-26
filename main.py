import csv
from datetime import datetime
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import WeatherRecord, Base

DATABASE_URL = "postgresql://lab_user:lab_password@localhost:5432/lab3_db"
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)

def load_data():
    session = Session()
    
    session.query(WeatherRecord).delete()
    session.commit()

    with open("GlobalWeatherRepository.csv", mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        records = []
        
        for row in reader:
            try:
                last_updated_date = datetime.strptime(row['last_updated'].split()[0], '%Y-%m-%d').date()
                
                sunrise_time = None
                if row['sunrise']:
                    try:
                        sunrise_time = datetime.strptime(row['sunrise'], '%I:%M %p').time()
                    except ValueError:
                        pass

                record = WeatherRecord(
                    country=row['country'],
                    last_updated=last_updated_date,
                    sunrise=sunrise_time,
                    wind_kph=float(row['wind_kph']) if row['wind_kph'] else None,
                    wind_degree=int(row['wind_degree']) if row['wind_degree'] else None,
                    wind_direction=row['wind_direction'] if row['wind_direction'] else None
                )
                records.append(record)
            except Exception as e:
                pass
        
        session.add_all(records)
        session.commit()
        print(f"Завантажено {len(records)} записів")

if __name__ == "__main__":
    load_data()