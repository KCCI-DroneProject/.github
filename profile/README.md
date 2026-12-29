<div align="center">

### 안되면 되게하라.

</div>

<br/>

## 🛸 시스템 구조

<img src="https://github.com/KCCI-DroneProject/.github/blob/main/profile/architecture.gif?raw=true" width="100%" alt="K-Drone 시스템 구조: 드론(ESP32-S3, STM32H743), 지상(Jetson 조종 UI, PC, 관제 서버), 빌드·배포 서버의 연결" />

- **비행**: STM32가 1ms마다 IMU로 자세를 계산해 모터 4개를 제어합니다.
- **영상**: ESP32가 카메라 영상을 Wi-Fi(UDP)로 Jetson에 보냅니다. Jetson의 AI 연산과 PC로 영상 전달은 예정입니다.
- **조종** (예정): 지상의 조종 입력을 ESP32가 받아 STM32에 전달합니다.
- **배포**: Jenkins가 GitHub 코드를 빌드해 파일 서버에 올리고 Slack으로 알립니다.

<br/>

## 👥 Team

| 이름 | 역할 | 담당 |
| :---: | :---: | :--- |
| **변한빛** | 🎯 Lead | BSP · Firmware · App |
| **김우석** | | BSP · Firmware |
| **김석환** | | Firmware |
| **김선중** | | AI · Firmware |
| **이준혁** | | AI · Firmware |
