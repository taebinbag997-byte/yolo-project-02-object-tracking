# YOLO Project 02 - Object Tracking (2026.11.25 ~ Present)

Python, YOLO11, OpenCV를 활용하여 실시간으로 객체를 검출하고, 객체의 중심 좌표와 화면 내 위치를 계산하여 이동 방향을 판단하는 프로젝트입니다.

기존 OpenCV Project 01에서 구현한 색상 기반 객체 추적 방식을 YOLO 기반 객체 검출 및 추적 방식으로 발전시키고, 향후 드론 자율비행 시스템에 적용하는 것을 목표로 개발 중입니다.

**Development Status: In Progress**

## 1. Development Environment

- Python 3.12
- YOLO11n
- Ultralytics
- OpenCV
- Visual Studio Code
- Windows

## 2. Object Detection & Position Detection

YOLO를 이용하여 카메라 영상에서 객체를 검출하고, 검출된 객체의 정보를 이용해 화면 내 위치를 계산하였다.

구현 기능:

- 웹캠을 이용한 실시간 객체 검출
- Bounding Box 좌표 추출 (x1, y1, x2, y2)
- 객체의 너비, 높이 및 중심 좌표 계산
- Class ID를 이용한 사람 객체 필터링
- Confidence 0.5 이상인 사람 객체 처리
- 화면 중심 좌표와 객체 중심 좌표 사이의 오차 계산
- OpenCV를 이용한 Bounding Box 표시

## 3. Drone Movement Command

객체 중심 좌표와 화면 중심 좌표의 오차를 이용하여 드론의 이동 방향을 판단하는 기능을 구현하였다.

구현 기능:

- error_x, error_y를 이용한 위치 오차 계산
- X축 및 Y축 이동 방향 개별 판단
- ±20px의 Deadband 설정
- X축과 Y축의 이동 방향을 결합한 최종 이동 명령 생성
- 터미널을 이용한 이동 명령 출력

이동 명령 예시:

| Command | Description |
|---|---|
| LEFT | 좌측 이동 |
| RIGHT | 우측 이동 |
| UP | 상승 |
| DOWN | 하강 |
| RIGHT+UP | 우측 이동 및 상승 |
| LEFT+DOWN | 좌측 이동 및 하강 |
| CENTER | 화면 중심 허용 범위 |

현재는 이동 명령을 생성하여 터미널에 출력하는 단계이며, 실제 드론과 연결한 비행 제어는 구현하지 않았다.

## 4. Development Log

| Date | Development |
|---|---|
| 2026.11.25 | Python 가상환경 구축, YOLO 설치 및 실시간 객체 검출 테스트 |
| 2026.11.26 | YOLO 검출 결과의 데이터 구조 및 중첩 반복문 학습 |
| 2026.11.30 | Tensor 데이터 추출, 객체 크기 및 중심 좌표 계산 |
| 2026.12.01 | Confidence 및 Class 필터링, 위치 오차 계산, 이동 방향 판단 구현 |
| 2026.12.02 | OpenCV 영상 출력, Bounding Box 표시 및 프로그램 종료 기능 구현 |
| 2026.12.04 | GitHub 저장소 생성 및 초기 코드 업로드 |

## 5. 어려웠던 점

### YOLO Tensor 데이터 구조 및 좌표 추출

- box.xyxy에 좌표가 4개 들어 있어 .item() 을 바로 사용할 수 없었다. 인덱싱으로 원하는 좌표를 하나씩 선택한 후 .item() 을 사용하여 일반 Python 숫자로 가져와야 한다는 것을 알 수 있었다.

### Confidence 필터링 기준 설정

- confidence 와 class_id의 조건문 문장에서 confidence를 처음에 0.8로 했을때 결과가 거의 출력되지 않아서 실제 검출 신뢰도를 출력해 보고 기준값을 0.5로 낮춰 테스트를 통해 필터링 기준을 조정할 수 있었다. 

### 프레임 단위와 객체 단위 처리의 차이

- 처음에는 cv2.imshow()와 cv2.waitKey()를 어느 반복문에 작성해야 하는지 헷갈렸다. 객체의 검출 여부와 관계없이 프레임마다 실행되어야 한다는 것을 이해하고 안쪽 반복문 밖에 작성하여 해결할 수 있었다.

## 6. Troubleshooting

| 문제 | 원인 | 해결 방법 | 결과 |
|---|---|---|---|
| Bounding Box 좌표 추출 문제 | 여러 원소를 가진 Tensor에 .item() 적용 | 좌표별 인덱싱 후 .item() 적용 | 좌표 추출 성공 |
| 검출 결과 출력 부족 | 높은 Confidence 필터링 기준 | 검출 신뢰도 확인 후 기준값을 0.8에서 0.5로 조정 | 검출 결과 출력 확인 |
| YOLO 기본 로그 반복 출력 | 기본 로그 출력 설정 | verbose=False 적용 | 사용자 지정 결과만 출력 |
| 영상 출력 및 종료 처리 위치 문제 | 객체 단위 반복문 내부에서 영상 출력 및 키 입력 처리 | 해당 코드를 객체 반복문 밖으로 이동 | 정상적인 영상 출력 및 종료 확인 |


## 7. Test Results

카메라 앞에서 사람의 위치를 변경하며 객체의 중심 좌표와 화면 중심 사이의 오차에 따라 이동 명령이 생성되는 것을 확인하였다.

OpenCV를 통해 카메라 영상을 출력하고 검출된 사람의 Bounding Box가 표시되는 것을 확인하였다.

현재 여러 객체 중 특정 객체를 지속적으로 추적하는 기능은 구현하지 않은 상태이다.

## 8. Future Plans

- [ ] Tracking ID 기반 객체 추적
- [ ] 객체 크기를 이용한 상대적인 거리 상태 판단
- [ ] 객체 검출 상실 및 재검출 처리
- [ ] 이동 명령 및 추적 안정성 개선

