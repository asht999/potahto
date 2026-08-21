import cv2

from insightface.app import FaceAnalysis

app = FaceAnalysis(
    name="buffalo_l", #buffalo_l is a pre-trained model package
    providers = ["CPUExecutionProvider"] #tells insightface to use computer's cpu
)

app.prepare(
    ctx_id=0,
    det_size=(640, 640)
)

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("could not open camera")
    exit()
    
while True:
    success, frame = camera.read()
    
    if not success:
        print("could not read camera")
        break
    
    faces = app.get(frame)
    
    for face in faces:
        x1, y1, x2, y2 = face.bbox.astype(int) #getting coordinates of the face
        #putting rectangle around face
        cv2.rectangle(
            frame, (x1, y1), (x2,y2), (0,255,0), 2
        )
    
    cv2.imshow("Face Detection", frame)
    
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
camera.destroyAllWindows()