import json
import time
import csv
import threading
import paho.mqtt.client as mqtt

student_id = "2022105050"  # 학번으로 변경
BROKER = "test.mosquitto.org"
PORT = 1883
DURATION = 600  # 10분 (600초)

# 로그 파일 초기화
with open("log.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["topic", "msg_num", "timestamp"])

# ---------------- Subscriber ----------------
def on_connect(client, userdata, flags, rc, properties=None):
    print("Subscriber Connected:", rc)
    client.subscribe(f"drone/lab/{student_id}/qos0", qos=0)
    client.subscribe(f"drone/lab/{student_id}/qos1", qos=1)

def on_message(client, userdata, msg):
    try:
        payload = json.loads(msg.payload.decode())
        msg_num = payload.get("msg", "").split("-")[-1]
        ts = payload.get("ts", "")
        
        with open("log.csv", "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([msg.topic, msg_num, ts])
        
        print(f"[SUB] {msg.topic} msg_num={msg_num}, ts={ts}")
    except Exception as e:
        print("Error in subscriber:", e)

def subscriber_thread():
    sub_client = mqtt.Client(protocol=mqtt.MQTTv5)
    sub_client.on_connect = on_connect
    sub_client.on_message = on_message
    sub_client.connect(BROKER, PORT, 60)
    sub_client.loop_forever()

# ---------------- Publisher ----------------
def publisher_thread():
    pub_client = mqtt.Client(protocol=mqtt.MQTTv5)
    pub_client.connect(BROKER, PORT, 60)
    pub_client.loop_start()
    
    start = time.time()
    count = 0
    
    while time.time() - start < DURATION:  # 10분 동안 실행
        payload = {"msg": f"hello-{count}", "ts": time.time()}
        
        pub_client.publish(f"drone/lab/{student_id}/qos0", json.dumps(payload), qos=0)
        pub_client.publish(f"drone/lab/{student_id}/qos1", json.dumps(payload), qos=1)
        
        print(f"[PUB] Sent hello-{count}")
        count += 1
        time.sleep(1)  # 1초 간격
    
    pub_client.loop_stop()
    pub_client.disconnect()
    print("Publisher finished.")

# ---------------- Main ----------------
if __name__ == "__main__":
    # Subscriber 스레드 실행
    t_sub = threading.Thread(target=subscriber_thread, daemon=True)
    t_sub.start()
    
    # Publisher 실행
    publisher_thread()
    
    print("log.csv 파일 생성됨.")
