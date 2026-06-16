from utils.loader import load_data
from analyzer import fleet_report

data = load_data("../data/fleet.csv")

fleet_report(data)