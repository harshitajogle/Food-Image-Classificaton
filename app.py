from ultralytics import YOLO
import pandas as pd

model = YOLO("best.pt")

nutrition = pd.read_excel("nutrition_table.xlsx")
