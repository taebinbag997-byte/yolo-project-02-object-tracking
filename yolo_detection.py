import cv2
from ultralytics import YOLO

#YOLO(): YOLO 모델을 불러오는 역할,
#yolo11n.pt : 사전 학습된 모델의 가중치 파일
model = YOLO("yolo11n.pt")


#results 객체 검출 결과를 받아오는 변수
#stream=True 영상의 검출 결과를 프레임 단위로 가져오는 설정
#model.track 모델을 이용해 객체 검출 및 추적
#source=0 기본 웹캡 사용
#show=False YOLO 자체 영상 출력을 비활성화하고 OpenCV로 직접 화면을 표시
#verbose는 기본적으로 터미널에 출력되는 yolo 문장을 지워줌 0: 480x640 1 person, 294.2ms 이런거
results = model.track(source=0, show=False, stream=True, verbose=False)

screen_width = 640
screen_height = 480
screen_center_x = screen_width // 2
screen_center_y = screen_height // 2

#아직 누구를 추적할지 정하지 않았다
target_id = None

#해당 프레임에서 검출된 객체들의 Bounding Box 정보
for data in results:
    frame = data.orig_img

    cv2.line(frame, (screen_center_x, 0), (screen_center_x, screen_height), (0,255,0), 2)
    cv2.line(frame, (0, screen_center_y), (screen_width, screen_center_y), (0,255,0), 2)


    for box in data.boxes:
        #coordinates 에서 item은 숫자가 1들어간거에만 쓸수있는데 
        #이 xyxy 는 4개 가 들어가 있어서 못씀
        coordinates = box.xyxy
        #confidence=검출 신뢰도
        confidence = box.conf.item()
        #class_id=확인된것 0이면 사람
        class_id = int(box.cls.item())

        if box.id is not None:
            tracking_id = int(box.id.item())
            print("Tracking ID:",tracking_id)

        x1=coordinates[0][0].item()
        y1=coordinates[0][1].item()
        x2=coordinates[0][2].item()
        y2=coordinates[0][3].item()
        w = x2 - x1
        h = y2 - y1
        center_x = x1 + w // 2
        center_y = y1 + h // 2
        error_x = screen_center_x - center_x
        error_y = screen_center_y - center_y
        # model.names = class_id 에서 인식한 객체의 숫자를 내가 
        # 정한 이름으로 
        class_name = model.names[class_id]

        if confidence >= 0.5 and class_id == 0 and box.id is not None:
            if target_id is None:
                target_id = tracking_id

            if target_id == tracking_id:

                cv2.rectangle(frame,(int(x1),int(y1)),(int(x2),int(y2)),(0,255,0),2)
                cv2.circle(frame,(int(center_x),int(center_y)),5,(0,0,255),-1)
                #round(confidence,2)= confidence에서 2는 소수점 둘쨰자리까지 반올림
                # confidence는 int를 쓰면 0만 남아서 round써야함
                print("W:",int(w), "H:",int(h), "X:",int(center_x), "Y:",int(center_y),"Confidence:",
                round(confidence,2), "Class_name:",class_name)
                if error_x > 20:
                    move_direction = "LEFT"
                elif error_x < -20:
                    move_direction = "RIGHT"
                else:
                    move_direction = "CENTER"         
    
                if error_y > 20:
                    move_direction_y = "UP"
                elif error_y < -20:
                    move_direction_y = "DOWN"
                else:
                    move_direction_y = "CENTER"

                if move_direction == "CENTER":
                    final_command = move_direction_y
                elif move_direction_y == "CENTER":
                    final_command = move_direction
                else:
                    final_command = move_direction + "+" + move_direction_y

                cv2.putText(frame,final_command,(20,30),cv2.FONT_HERSHEY_COMPLEX, 0.6, (0,255,0),2)
                cv2.putText(frame,"TARGET ID:" + str(target_id), (20,60), cv2.FONT_HERSHEY_COMPLEX,0.6,(0,255,0),2)
                print(final_command)

    cv2.imshow("YOLO Tracking",frame)    
    key = cv2.waitKey(1)
    if ord("q") == key:
        break    

cv2.destroyAllWindows()
