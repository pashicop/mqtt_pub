import time
import paho.mqtt.client as mqtt
import json
from datetime import datetime
import random


broker = 'localhost'
port = 1883
topic = 'test/topic'
username = 'admin'
password = 'admin'
msg_drone = {"id": "123", "message": "drone_1", "timestamp": "0", "location": {"lat": 60, "lng": 30}}
msg_drone2 = {"id": "id1", "name": "drone_1", "model": "drone_1", "macAddress": "01:12:23:34:45:56",
              "lastCoordinates": {"lat": 60, "lng": 30}, "detectedAt": "0", "Status": "Active", "batteryLevel": 100}


def on_publish(client, userdata, mid, reason_code, properties):
    # reason_code and properties will only be present in MQTTv5. It's always unset in MQTTv3
    try:
        userdata.remove(mid)
    except KeyError:
        print("on_publish() is called with a mid not present in unacked_publish")
        print("This is due to an unavoidable race-condition:")
        print("* publish() return the mid of the message sent.")
        print("* mid from publish() is added to unacked_publish by the main thread")
        print("* on_publish() is called by the loop_start thread")
        print("While unlikely (because on_publish() will be called after a network round-trip),")
        print(" this is a race-condition that COULD happen")
        print("")
        print("The best solution to avoid race-condition is using the msg_info from publish()")
        print("We could also try using a list of acknowledged mid rather than removing from pending list,")
        print("but remember that mid could be re-used !")


def main():
    unacked_publish = set()
    mqttc = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="aSel")
    mqttc.on_publish = on_publish
    mqttc.username_pw_set(username, password)
    mqttc.user_data_set(unacked_publish)
    # mqttc.connect(broker, port)
    i = 1
    while True:
        mqttc.connect(broker, port)
        # msg_drone["id"] = "drone" + str(i)
        # msg_drone["message"] = "Дрон замечен!!!" + str(i)
        # msg_drone["timestamp"] = time.time()
        # msg_drone2 = {"id": "id"+str(i), "name": "drone"+str(i), "model": "DJI", "macAddress": "01:12:23:34:45:56",
        #       "lastCoordinates": {"lat": random.uniform(59.86, 60.02), "lng": random.uniform(30.185, 30.5)},
        #               "detectedAt": time.time(), "Status": "Active", "batteryLevel": 100}
        msg_drone2 = {"id": "id" + str(i),
                      "name": "drone" + str(i),
                      "model": "DJI",
                      "macAddress": "01:12:23:34:45:56",
                      "lastCoordinates": {"lat": random.uniform(59.86, 60.02),
                                          "lng": random.uniform(30.185, 30.5)},
                      "detectedAt": round(time.time()),
                      "Status": "Active",
                      "batteryLevel": 100}
        msg_info = mqttc.publish(topic, json.dumps(msg_drone2), qos=1)
        # unacked_publish.add(msg_info.mid)
        # while len(unacked_publish):
        #     time.sleep(0.1)
        # msg_info.wait_for_publish()
        mqttc.disconnect()
        print(msg_drone2)
        time.sleep(10)
        i += 1
    # mqttc.loop_start()
    #
    # # Our application produce some messages
    # msg_info = mqttc.publish(topic, json.dumps(msg_drone), qos=1)
    # unacked_publish.add(msg_info.mid)
    #
    # # msg_info2 = mqttc.publish(topic, "my message2", qos=1)
    # # unacked_publish.add(msg_info2.mid)
    #
    # # Wait for all message to be published
    # while len(unacked_publish):
    #     time.sleep(0.1)
    #
    # # Due to race-condition described above, the following way to wait for all publish is safer
    # msg_info.wait_for_publish()
    # # msg_info2.wait_for_publish()
    #
    # mqttc.disconnect()
    # mqttc.loop_stop()


if __name__ == '__main__':
    print('Генерируем данные в систему ПАТРИОТ')
    main()
