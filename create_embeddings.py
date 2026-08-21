import cv2
import os
import numpy as np

import pickle

from insightface.app import FaceAnalysis

app = FaceAnalysis(
    name = "buffalo_l", providers=["CPUExecutionProvider"]
)

app.prepare(
    ctx_id=0,
    det_size = (640, 640)
)

folder = os.path.join("faces", "ashley")

embeddings = []

for filename in os.listdir(folder):
    if not filename.lower().endswith(".jpg"):
        continue
    
    image_path = os.path.join(folder, filename)
    
    image = cv2.imread(image_path)
    
    if image is None:
        print(f"could not read {filename}")
        continue
    faces = app.get(image)
    if len(faces) == 0:
        print(f"No face found in {filename}")
        continue
    face = faces[0]
    embedding = face.embedding
    
    embeddings.append(embedding)
    
    print(f"processed {filename}")
    
if len(embeddings) == 0:
    print("no face embeddings were created")
    exit()
    
average_embedding = np.mean(embeddings, axis=0)

output_file = os.path.join("faces", "ashley_embedding.pkl")

with open(
    output_file,
    "wb"
) as file:
    pickle.dump(average_embedding, file)
    
print()
print(f"successfully processed {len(embeddings)} photos")
print(f"your face embedding was saved to {output_file}")