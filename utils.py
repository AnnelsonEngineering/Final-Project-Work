SOIL_QUALITY = {
    "WESTERN NORTH": 1.3,
    "ASHANTI": 1.2,
    "WESTERN SOUTH": 1.25,
    "EASTERN": 1.1
}

def predict_annual_yield(average_monthly, location):
    soil_factor = SOIL_QUALITY[location]
    return average_monthly * 12 * soil_factor