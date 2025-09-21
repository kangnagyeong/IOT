import json
import paho.mqtt.client as mqtt

student_id = "2022105050"

client = mqtt.Client(client_id=student_id, protocol=mqtt.MQTTv5)

# LWT 설정 (비정상 종료 시 자동 발행)
client.will_set(f"drone/lab/{student_id}/status", 
                payload="offline", qos=1, retain=True)

client.connect("test.mosquitto.org", 1883, 60)
client.loop_start()

# 정상적으로 연결되면 online 메시지 retained
client.publish(f"drone/lab/{student_id}/status", 
               json.dumps({"state":"online"}), qos=1, retain=True)
