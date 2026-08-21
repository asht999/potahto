import cv2
import numpy as np
import pickle
from insightface.app import FaceAnalysis
import subprocess
import sys

def launch_assistant():
    subprocess.Popen([sys.executable,"assistant.py"])
    

with open("faces/ashley_embedding.pkl", "rb") as file:
    ashley_embedding = pickle.load(file)
    
app = FaceAnalysis(name="buffalo_l", providers=["CPUExecutionProvider"])
app.prepare(ctx_id=0, det_size=(640,640))

camera = cv2.VideoCapture(0)
if not camera.isOpened():
    print("could not open camera")
    exit()

assistant_launched = False
while True:
    success, frame = camera.read()
    
    if not success:
        print("could not read camera")
        break
    
    faces = app.get(frame)
    
    for face in faces:
        current_embedding = face.embedding
        
        similarity = np.dot(current_embedding, ashley_embedding)/(np.linalg.norm(current_embedding)*np.linalg.norm(ashley_embedding))
        
        if similarity > 0.5:
            name = "ashley"
            
            if not assistant_launched:
                launch_assistant()
                assistant_launched = True
        else:
            name = "unknown"
        
        x1, y1, x2, y2 = face.bbox.astype(int)
        
        cv2.rectangle(frame, (x1,y1),(x2,y2),(0,255,0),2)
        
        cv2.putText(frame, f"{name} ({similarity:.2f})", (x1, y1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,0),2)
    #cv2.imshow("face recognition", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
        
            
    