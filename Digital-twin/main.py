
from aquacrop import AquaCropModel
from aquacrop.utils import prepare_weather

from aquacrop.entities.soil import Soil
from aquacrop.entities.crop import Crop
from aquacrop.entities.inititalWaterContent import InitialWaterContent
from aquacrop.entities.irrigationManagement import IrrigationManagement


weather = prepare_weather("weather.txt")


soil = Soil("Loam")


# Define Crop

crop = Crop(
    "Maize",     # c_name (positional)
    "06/01"      # planting_date
)



init_wc = InitialWaterContent("FC")    #Initial water content


# 5. Irrigation Management

irrigation = IrrigationManagement(
    irrigation_method=0                     # method 0 = rainfed
)

# 6. Create AquaCrop Model

model = AquaCropModel(
    sim_start_time="2026/01/01",
    sim_end_time="2026/12/31",
    weather_df=weather,
    soil=soil,
    crop=crop,
    initial_water_content=init_wc,
    irrigation_management=irrigation
)


#Running Model

model.run_model(till_termination=True)

#Result
results = model.get_simulation_results()

print("\n===== SIMULATION RESULTS =====")
print(results)




#print(model._outputs.crop_growth.head())


#print(model._outputs.water_storage.head())
