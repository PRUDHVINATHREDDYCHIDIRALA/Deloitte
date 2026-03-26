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


# ✅ Example usage
if __name__ == "__main__":
    
    # Sample input for Format 1
    format1 = {
        "deviceID": "D1001",
        "deviceType": "TemperatureSensor",
        "timestamp": 1678886400000,
        "sensors": [
            {
                "id": "S1",
                "readings": [{"value": 23}, {"value": 24}]
            },
            {
                "id": "S2",
                "readings": [{"value": 30}]
            }
        ]
    }

    # Sample input for Format 2
    format2 = {
        "device": {
            "id": "D2001",
            "type": "HumiditySensor"
        },
        "data": [
            {
                "timestamp": "2023-03-15T10:00:00Z",
                "sensorId": "S10",
                "value": 45
            },
            {
                "timestamp": "2023-03-15T10:05:00Z",
                "sensorId": "S11",
                "value": 50
            }
        ]
    }

    # Run conversions
    output1 = convertFromFormat1(format1)
    output2 = convertFromFormat2(format2)

    print("Output from Format 1:")
    for item in output1:
        print(item)

    print("\nOutput from Format 2:")
    for item in output2:
        print(item)
