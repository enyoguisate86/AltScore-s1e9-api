from flask import Flask, jsonify, request

# initialize Flask app
app = Flask(__name__)

#  constants for the phase change diagram
min_pressure = 0.05
crit_pressure = 10
min_liquid_volume = 0.00105
min_vapor_volume = 30.00
crit_volume = 0.0035

# get /phase-change-diagram
@app.route('/phase-change-diagram', methods=['GET'])
def get_phase_change_diagram():
    
    #  get pressure value from query parameters
    pressure = request.args.get('pressure', type=float)
        
    if pressure is None:
        return jsonify({"error": "Missing 'pressure' parameter"}), 400
    
    if not (min_pressure <= pressure <= crit_pressure):
        return jsonify({"error": "Pressure out of range"}), 400
    
    
    return jsonify({
        "specific_volume_liquid": volume_at_pressure(
            min_pressure, 
            min_liquid_volume, 
            crit_pressure, 
            crit_volume, 
            pressure),
        "specific_volume_vapor": volume_at_pressure(
            min_pressure, 
            min_vapor_volume, 
            crit_pressure, 
            crit_volume, 
            pressure)
    })

def volume_at_pressure(
    pressure_start, 
    volume_start, 
    pressure_end, 
    volume_end, 
    pressure):
    if pressure_start == pressure_end:
        raise ValueError("Can't interpolate, equivalent pressure")

    pressure_diff = (pressure_end - pressure_start)
    volume_diff = (volume_end - volume_start)
    
    return round(volume_start + (pressure - pressure_start) * volume_diff / pressure_diff, 12)


if __name__ == "__main__":
    app.run(port=5000)