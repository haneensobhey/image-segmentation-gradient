"""log.py - Person 4: Laplacian of Gaussian (LoG) edge detection"""
import numpy as np


def convolve2d(img, k):
    k = k[::-1, ::-1]
    ph, pw = k.shape[0] // 2, k.shape[1] // 2
    p = np.pad(img, ((ph, ph), (pw, pw)), mode="reflect")
    h, w = img.shape
    return sum(k[i, j] * p[i:i + h, j:j + w]
               for i in range(k.shape[0]) for j in range(k.shape[1]))


def gaussian_smooth(img, sigma):
    r = max(1, int(np.ceil(3 * sigma)))
    x = np.arange(-r, r + 1)
    g = np.exp(-x ** 2 / (2 * sigma ** 2))
    g /= g.sum()
    return convolve2d(convolve2d(img, g[None, :]), g[:, None])


def laplacian(img):
    return convolve2d(img, np.array([[0, 1, 0], [1, -4, 1], [0, 1, 0]], float))


def zero_crossings(lap, thr):
    p = np.pad(lap, 1, mode="edge")
    h, w = lap.shape
    pairs = [(p[1:h+1, :w], p[1:h+1, 2:]), (p[:h, 1:w+1], p[2:, 1:w+1]),
             (p[:h, :w], p[2:, 2:]), (p[:h, 2:], p[2:, :w])]
    edges = np.zeros((h, w), bool)
    for a, b in pairs:
        edges |= (a * b < 0) & (np.abs(a - b) > thr)
    return edges


def log_edge_detection(image, sigma=1.5, threshold=0.05):
    """image: 2D grayscale. threshold is relative (0-1) to max |Laplacian|.
    Returns uint8 edge map (0/255)."""
    lap = laplacian(gaussian_smooth(np.asarray(image, float), sigma))
    return (zero_crossings(lap, threshold * np.abs(lap).max()) * 255).astype(np.uint8)


if __name__ == "__main__":
    import sys, cv2
    import matplotlib.pyplot as plt
    img = cv2.imread(sys.argv[1], cv2.IMREAD_GRAYSCALE)
    sigmas, thrs = (1, 2, 3), (0.0, 0.05, 0.15)
    fig, ax = plt.subplots(len(sigmas), len(thrs), figsize=(10, 10))
    for i, s in enumerate(sigmas):
        for j, t in enumerate(thrs):
            ax[i, j].imshow(log_edge_detection(img, s, t), cmap="gray")
            ax[i, j].set_title(f"sigma={s}, thr={t}")
            ax[i, j].axis("off")
    plt.tight_layout()
    plt.savefig("log_experiments.png")
    plt.show()
