# backend/tryon.py
import cv2
import numpy as np
import base64

def readb64(base64_string):
    base64_string = base64_string.split(',')[-1]  # remove data:image/...;base64, prefix
    decoded = base64.b64decode(base64_string)
    np_data = np.frombuffer(decoded, np.uint8)
    img = cv2.imdecode(np_data, cv2.IMREAD_COLOR)
    return img

def overlay_cloth_on_human(body_b64, cloth_b64):
    try:
        body_img = readb64(body_b64)
        cloth_img = readb64(cloth_b64)

        if body_img is None or cloth_img is None:
            raise ValueError("One of the images could not be decoded.")

        body_h, body_w, _ = body_img.shape
        cloth_img = cv2.resize(cloth_img, (body_w, int(body_h * 0.4)))

        y_offset = int(body_h * 0.3)
        y1, y2 = y_offset, y_offset + cloth_img.shape[0]
        x1, x2 = 0, cloth_img.shape[1]

        if y2 > body_img.shape[0] or x2 > body_img.shape[1]:
            return None

        blended = body_img.copy()
        blended[y1:y2, x1:x2] = cv2.addWeighted(
            body_img[y1:y2, x1:x2], 0.5, cloth_img, 0.5, 0
        )

        _, buffer = cv2.imencode('.png', blended)
        result_b64 = base64.b64encode(buffer).decode('utf-8')
        return result_b64

    except Exception as e:
        print("Error in tryon:", e)
        return None
