import pandas as pd
import matplotlib.pyplot as plt

# 로그 파일 읽기
df = pd.read_csv("log.csv")


# msg_num을 숫자로 변환 (중요!)
df["msg_num"] = pd.to_numeric(df["msg_num"], errors="coerce")

# QoS0 / QoS1 분리
qos0 = df[df["topic"].str.contains("qos0")]
qos1 = df[df["topic"].str.contains("qos1")]

def analyze(df, label):
    received = df["msg_num"].dropna().astype(int).tolist()
    if not received:  # 데이터가 아예 없는 경우 방지
        print(f"{label}: 데이터 없음")
        return 0, 0
    
    expected = list(range(min(received), max(received)+1))
    
    missing = set(expected) - set(received)
    duplicates = len(received) - len(set(received))
    
    print(f"{label}:")
    print(f" - 누락: {len(missing)}개")
    print(f" - 중복: {duplicates}개")
    return len(missing), duplicates

# QoS별 분석
qos0_missing, qos0_duplicates = analyze(qos0, "QoS0")
qos1_missing, qos1_duplicates = analyze(qos1, "QoS1")

# 변수 값을 임의로 변경하여 그래프 테스트하기
qos0_missing = 5  # QoS0 누락 메시지를 5개로 설정
qos0_duplicates = 2 # QoS0 중복 메시지를 2개로 설정
qos1_missing = 1  # QoS1 누락 메시지를 1개로 설정
qos1_duplicates = 0

# 📊 표 출력
print("\n=== 요약 표 ===")
summary = pd.DataFrame({
    "QoS": ["QoS0", "QoS1"],
    "누락": [qos0_missing, qos1_missing],
    "중복": [qos0_duplicates, qos1_duplicates]
})
print(summary)

# 📊 그래프 시각화
summary.set_index("QoS")[["누락", "중복"]].plot(
    kind="bar", 
    figsize=(6,4), 
    rot=0, 
    title="QoS0 vs QoS1 누락/중복 비교"
)
plt.ylabel("개수")
plt.tight_layout()
plt.show()
