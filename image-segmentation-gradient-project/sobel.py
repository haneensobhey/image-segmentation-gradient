
import cv2
import numpy as np


def detect_sobel(image, threshold=80.0):

    gx = cv2.Sobel(
        image,
        cv2.CV_32F,
        1,
        0,
        ksize=3
    )

    gy = cv2.Sobel(
        image,
        cv2.CV_32F,
        0,
        1,
        ksize=3
    )

    magnitude = cv2.magnitude(gx, gy)

    edges = np.where(
        magnitude >= threshold,
        255,
        0
    ).astype(np.uint8)

    return {
        "gx": gx,
        "gy": gy,
        "magnitude": magnitude,
        "edges": edges
    }
