# tryon_utils.py
import cv2
import numpy as np
from PIL import Image
import mediapipe as mp
import io
import base64

mp_pose = mp.solutions.pose

def read_image_bytes(file_bytes):
    arr = np.frombuffer(file_bytes, np.uint8)
    img = cv2.imdecode(arr, cv2.IMREAD_UNCHANGED)
    return img

def pil_to_b64(img_bgr):
    # expects BGR/OpenCV image (with alpha if present)
    is_success, buffer = cv2.imencode('.png', img_bgr)
    b64 = base64.b64encode(buffer).decode('utf-8')
    return b64

def detect_shoulders(body_bgr):
    # return tuples of (left_shoulder_x, left_shoulder_y), (right_shoulder_x, right_shoulder_y)
    with mp_pose.Pose(static_image_mode=True, model_complexity=1) as pose:
        img_rgb = cv2.cvtColor(body_bgr, cv2.COLOR_BGR2RGB)
        results = pose.process(img_rgb)
        if not results.pose_landmarks:
            return None
        lm = results.pose_landmarks.landmark
        ih, iw = body_bgr.shape[:2]
        left = lm[mp_pose.PoseLandmark.LEFT_SHOULDER]
        right = lm[mp_pose.PoseLandmark.RIGHT_SHOULDER]
        return (int(left.x * iw), int(left.y * ih)), (int(right.x * iw), int(right.y * ih))

def overlay_cloth(body_bytes, cloth_bytes):
    """
    body_bytes, cloth_bytes: raw image bytes (multipart file read)
    returns base64 png string of result (no data URI prefix)
    """
    body = read_image_bytes(body_bytes)
    cloth = read_image_bytes(cloth_bytes)

    if body is None or cloth is None:
        return None

    # Ensure cloth has alpha channel; if not, convert pure-white background to transparent (simple heuristic)
    if cloth.shape[2] == 3:
        # attempt to create alpha where near-white becomes transparent
        b,g,r = cv2.split(cloth)
        alpha = np.ones(b.shape, dtype=b.dtype) * 255
        # If background is white-ish make transparent
        mask_white = (b>240)&(g>240)&(r>240)
        alpha[mask_white] = 0
        cloth = cv2.merge([b,g,r,alpha])

    # detect shoulders to estimate placement
    shoulders = detect_shoulders(body)
    if not shoulders:
        # fallback: center of image
        bh, bw = body.shape[:2]
        center = (bw//2, bh//3)
        left_sh, right_sh = (center[0]-bw//6, center[1]), (center[0]+bw//6, center[1])
    else:
        left_sh, right_sh = shoulders

    # compute target width - distance between shoulders
    sw = int(np.hypot(right_sh[0]-left_sh[0], right_sh[1]-left_sh[1]))
    # scale cloth to be slightly wider than shoulders
    target_w = int(sw * 1.3)
    ch, cw = cloth.shape[:2]
    scale = target_w / cw
    target_h = int(ch * scale)
    cloth_resized = cv2.resize(cloth, (target_w, target_h), interpolation=cv2.INTER_AREA)

    # position: midpoint between shoulders, moved down a bit
    mid_x = (left_sh[0] + right_sh[0]) // 2
    mid_y = (left_sh[1] + right_sh[1]) // 2
    # place cloth so its top center aligns slightly below shoulders
    y_offset = mid_y + int(0.05 * body.shape[0])  # fraction of image height downward
    x_offset = mid_x - target_w // 2

    # create result = body with cloth alpha blended
    # ensure body has alpha channel
    if body.shape[2] == 3:
        body_bgra = cv2.cvtColor(body, cv2.COLOR_BGR2BGRA)
    else:
        body_bgra = body.copy()

    bh, bw = body_bgra.shape[:2]
    # compute overlay region bounds
    x1 = max(x_offset, 0)
    y1 = max(y_offset, 0)
    x2 = min(x_offset + target_w, bw)
    y2 = min(y_offset + target_h, bh)

    if x1 >= x2 or y1 >= y2:
        return None

    # region coords in cloth image
    cx1 = x1 - x_offset
    cy1 = y1 - y_offset
    cx2 = cx1 + (x2 - x1)
    cy2 = cy1 + (y2 - y1)

    cloth_region = cloth_resized[cy1:cy2, cx1:cx2]
    # split channels
    cb, cg, cr, ca = cv2.split(cloth_region)
    cloth_rgb = cv2.merge([cb, cg, cr])
    alpha = ca.astype(float) / 255.0
    alpha = cv2.merge([alpha, alpha, alpha])

    body_region = body_bgra[y1:y2, x1:x2, :3].astype(float)
    cloth_rgb = cloth_rgb.astype(float)

    # composite
    comp = (alpha * cloth_rgb + (1 - alpha) * body_region).astype(np.uint8)

    # place back
    body_bgra[y1:y2, x1:x2, :3] = comp
    # ensure we return as PNG bytes BGR(A)
    return pil_to_b64(cv2.cvtColor(body_bgra, cv2.COLOR_BGRA2BGR))
