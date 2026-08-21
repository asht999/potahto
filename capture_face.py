import cv2
import os #allows you to work with folders and files


script_folder = os.path.dirname(os.path.abspath(__file__))

save_folder = os.path.join(script_folder, "faces", "ashley")

os.makedirs(save_folder,exist_ok=True)


camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("could not open camera")
    exit()

existing_files = os.listdir(save_folder)    
image_number = sum(1 for file in existing_files if file.lower().endswith(".jpg"))


while True:
    success, frame = camera.read()
    
    if not success:
        print("could not read camera")
        break
    cv2.putText(
        frame,
        f"pictures captured: {image_number}",
        (20,40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0,225,0),
        2
    )
    
    cv2.imshow("Face Capture", frame)
    
    key = cv2.waitKey(1) & 0xFF
    
    if key == ord(" "):
        filename = os.path.join(save_folder, f"{image_number}.jpg")
        cv2.imwrite(filename, frame)
        
        image_number += 1
        
        print(f"saved {filename}")
        
    if key == ord("q"):
        break
    
    
camera.release()
cv2.destroyAllWindows()