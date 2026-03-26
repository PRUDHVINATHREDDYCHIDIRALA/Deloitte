from datetime import datetime

def convertFromFormat1(jsonObject):
    result = []

    device_id = jsonObject["deviceID"]
    device_type = jsonObject["deviceType"]
    timestamp = jsonObject["timestamp"]

    for sensor in jsonObject["sensors"]:
        sensor_id = sensor["id"]

        for reading in sensor["readings"]:
            result.append({
                "deviceID": device_id,
                "deviceType": device_type,
                "timestamp": timestamp,
                "sensorID": sensor_id,
                "value": reading["value"]
            })

    return result


def convertFromFormat2(jsonObject):
    result = []

    device_id = jsonObject["device"]["id"]
    device_type = jsonObject["device"]["type"]

    for entry in jsonObject["data"]:
        # Convert ISO timestamp → milliseconds since epoch
        iso_time = entry["timestamp"]
        dt = datetime.fromisoformat(iso_time.replace("Z", "+00:00"))
        timestamp_ms = int(dt.timestamp() * 1000)

        result.append({
            "deviceID": device_id,
            "deviceType": device_type,
            "timestamp": timestamp_ms,
            "sensorID": entry["sensorId"],
            "value": entry["value"]
        })

    return result
