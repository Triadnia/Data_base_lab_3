import tkinter as tk
from tkinter import ttk, messagebox
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from datetime import datetime
from models import WeatherRecord, WindRecord

#DB_URL = "postgresql://lab_user:lab_password@localhost:5432/lab3_db"
DB_URL = "mysql+pymysql://root:Lololoshka9878!@localhost:3306/lab3_mysql"
engine = create_engine(DB_URL)
Session = sessionmaker(bind=engine)

def search_weather():
    country = entry_country.get().strip()
    date_str = entry_date.get().strip()

    if not country or not date_str:
        return

    try:
        search_date = datetime.strptime(date_str, "%Y-%m-%d").date()
    except ValueError:
        return

    session = Session()
    try:
        record = session.query(WeatherRecord).filter(
            WeatherRecord.country.ilike(country),
            WeatherRecord.last_updated == search_date
        ).first()

        if record:
            wind = record.wind_info
            
            sunrise = record.sunrise.strftime("%H:%M") if record.sunrise else "Невідомо"
            wind_speed = f"{wind.wind_kph} км/год" if wind and wind.wind_kph else "Невідомо"
            wind_dir = wind.wind_direction if wind and wind.wind_direction else "Невідомо"
            
            safe_text = "Невідомо"
            text_color = "black"

            if wind and wind.is_safe_to_go is not None:
                if wind.is_safe_to_go:
                    safe_text = "ТАК (безпечно)"
                    text_color = "#008000"
                else:
                    safe_text = "НІ (краще сидіти вдома)"
                    text_color = "#D32F2F"

            result_text.set(
                f"Країна: {record.country}\n"
                f"Дата: {record.last_updated}\n"
                f"Схід сонця о: {sunrise}\n"
                f"----------------------------------------\n"
                f"Швидкість вітру: {wind_speed}\n"
                f"Напрямок вітру: {wind_dir}\n"
                f"----------------------------------------\n"
                f"Чи варто виходити: {safe_text}"
            )
            result_label.config(fg=text_color)
            
        else:
            result_text.set(f"Дані для країни '{country}' за {search_date} не знайдені.")
            result_label.config(fg="black")
    except Exception as e:
        messagebox.showerror("Помилка бази даних", str(e))
    finally:
        session.close()

root = tk.Tk()
root.title("Weather Checker - DB Lab 3")
root.geometry("500x450")
root.configure(padx=20, pady=20)

ttk.Label(root, text="Введіть країну (напр. Ukraine):", font=("Arial", 10, "bold")).pack(anchor="w")
entry_country = ttk.Entry(root, width=40, font=("Arial", 11))
entry_country.pack(pady=5)
entry_country.insert(0, "") 

ttk.Label(root, text="Введіть дату (РРРР-ММ-ДД):", font=("Arial", 10, "bold")).pack(anchor="w", pady=(10, 0))
entry_date = ttk.Entry(root, width=40, font=("Arial", 11))
entry_date.pack(pady=5)
entry_date.insert(0, "2024-05-16") 

search_btn = ttk.Button(root, text="Шукати в базі", command=search_weather)
search_btn.pack(pady=15)

result_text = tk.StringVar()
result_label = tk.Label(root, textvariable=result_text, justify="left", font=("Consolas", 11), bg="#e8f4f8", padx=15, pady=15, relief="sunken")
result_label.pack(fill="both", expand=True)

if __name__ == "__main__":
    root.mainloop()