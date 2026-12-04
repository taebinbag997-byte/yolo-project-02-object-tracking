# YOLO Project 02 - Object Tracking (2026.11.25 ~ Present)

Python, YOLO11, OpenCV를 활용하여 실시간으로 객체를 검출하고, 객체의 중심 좌표와 화면 중심 좌표의 오차를 계산하여 이동 방향을 판단하는 프로젝트입니다.

향후 드론 자율비행 및 특정 객체 추적 시스템 구현을 목표로 개발 중입니다.

## Development Status

현재 개발 진행 중 (In Progress)

## Technologies

- Python 3.12
- YOLO11n
- Ultralytics
- OpenCV

## Features

- 웹캠을 이용한 실시간 객체 검출
- Bounding Box 좌표 추출
- 객체의 너비, 높이 및 중심 좌표 계산
- Class ID를 이용한 사람 객체 필터링
- Confidence 0.5 이상인 객체 검출
- 화면 중심 좌표와 객체 중심 좌표의 오차 계산
- X축 및 Y축 이동 방향 판단
- 최종 이동 명령 생성
- OpenCV를 활용한 Bounding Box 시각화
- Q키를 이용한 프로그램 종료

## System Flow

```text
Camera
  ↓
YOLO Object Detection
  ↓
Bounding Box Extraction
  ↓
Confidence & Class Filtering
  ↓
Object Center Calculation
  ↓
Position Error Calculation
  ↓
Movement Direction
  ↓
Final Command
```

## Movement Commands

Command | Description 
 LEFT  좌측 이동 
 RIGHT  우측 이동
 UP  상승 
 DOWN  하강 
 CENTER  화면 중심 범위 
 RIGHT+UP  우측 및 상승 
 LEFT+DOWN 좌측 및 하강 

X축과 Y축의 이동 방향을 각각 판단한 후 하나의 최종 명령으로 결합합니다.

## Development Log

 Date | Development 

2026.11.25  Python 가상환경 구축 및 YOLO 설치, 실시간 객체 검출 테스트 
2026.11.26  YOLO 검출 결과 구조 및 중첩 반복문 학습 
2026.11.30  Bounding Box 좌표 추출, 객체 크기 및 중심 좌표 계산 
2026.12.01  신뢰도 및 클래스 필터링, 위치 오차 계산, 이동 방향 판단 구현 
2026.12.02  OpenCV 영상 출력, Bounding Box 표시 및 종료 기능 구현 
2026.12.03  Raspberry Pi 5 조립 및 OS 설치 시도, SD 카드 기록 오류 확인 
2026.12.04  GitHub 저장소 생성 및 초기 프로젝트 코드 업로드 

## Troubleshooting

| 문제 | 원인 | 해결 방법 | 결과 |

| 객체 좌표 추출 문제 | Tensor 데이터 구조 및 인덱싱 | 좌표별 인덱싱 후 `.item()` 적용 | 좌표 추출 성공 |
| 검출 결과 출력 부족 | 높은 Confidence 필터링 기준 | 기준값 0.8에서 0.5로 조정 | 검출 결과 출력 확인 |
| YOLO 기본 로그 반복 출력 | 기본 로그 출력 설정 | `verbose=False` 적용 | 사용자 지정 출력 확인 |
| 프레임 출력 및 종료 처리 위치 문제 | 프레임과 객체 단위 반복문 구분 부족 | 객체 반복문 종료 후 영상 출력 및 키 입력 처리 | 정상적인 영상 출력 및 종료 확인 |

## Future Plans

- [x] YOLO 실시간 객체 검출
- [x] 객체 중심 좌표 계산
- [x] Confidence 및 Class 필터링
- [x] 이동 방향 및 최종 명령 생성
- [ ] 객체 중심점 및 화면 중심 십자선 표시
- [ ] 객체 정보 및 이동 명령 시각화
- [ ] Tracking ID 기반 객체 추적
- [ ] 특정 추적 대상 선택 및 유지
- [ ] 객체 크기 기반 거리 판단
- [ ] 객체 미검출 및 재검출 처리
- [ ] 이동 명령 안정화
- [ ] Raspberry Pi 기반 실행 및 성능 테스트

## Project Goal

기존 OpenCV Project 01의 색상 기반 객체 추적 방식을 YOLO 기반 객체 검출 및 추적 방식으로 발전시키고, 향후 드론 자율비행 시스템에 적용하기 위한 기초 기술을 확보하는 것을 목표로 합니다.

현재는 이동 명령을 생성하는 단계이며 실제 드론 제어는 구현되지 않았습니다.
