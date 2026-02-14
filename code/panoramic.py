import cv2
import matplotlib.pyplot as plt
import numpy as np

img1 = cv2.imread('./images/Kolam1.jpg')
img2 = cv2.imread('./images/Kolam2.jpg')

img1_rgb = cv2.cvtColor(img1, cv2.COLOR_BGR2RGB)
img2_rgb = cv2.cvtColor(img2, cv2.COLOR_BGR2RGB)
gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)

sift = cv2.SIFT_create()
kp1, des1 = sift.detectAndCompute(gray1, None)
kp2, des2 = sift.detectAndCompute(gray2, None)

bf = cv2.BFMatcher(cv2.NORM_L2)
matches = bf.knnMatch(des1, des2, k=2)

good_matches = []
for m, n in matches:
    if m.distance < 0.7 * n.distance:
        good_matches.append(m)

if len(good_matches) > 10:
    pts1 = np.float32([kp1[m.queryIdx].pt for m in good_matches]).reshape(-1, 1, 2)
    pts2 = np.float32([kp2[m.trainIdx].pt for m in good_matches]).reshape(-1, 1, 2)

    H, mask = cv2.findHomography(pts1, pts2, cv2.RANSAC, 4.0)

    if H is None:
        print("Homography gagal dihitung.")
    else:
        h1, w1 = img1.shape[:2]
        h2, w2 = img2.shape[:2]

        corners_img1 = np.float32([[0, 0], [w1, 0], [w1, h1], [0, h1]]).reshape(-1, 1, 2)
        corners_img2 = np.float32([[0, 0], [w2, 0], [w2, h2], [0, h2]]).reshape(-1, 1, 2)

        warped_corners_img1 = cv2.perspectiveTransform(corners_img1, H)
        all_corners = np.concatenate((warped_corners_img1, corners_img2), axis=0)

        x_min, y_min = np.int32(all_corners.min(axis=0).ravel() - 0.5)
        x_max, y_max = np.int32(all_corners.max(axis=0).ravel() + 0.5)

        translation_dist = [-x_min, -y_min]
        H_translation = np.array([[1, 0, translation_dist[0]], [0, 1, translation_dist[1]], [0, 0, 1]], dtype=np.float32)

        panorama_width = x_max - x_min
        panorama_height = y_max - y_min

        panorama = cv2.warpPerspective(img1, H_translation.dot(H), (panorama_width, panorama_height))
        panorama[translation_dist[1]:h2 + translation_dist[1], translation_dist[0]:w2 + translation_dist[0]] = img2

        panorama_rgb = cv2.cvtColor(panorama, cv2.COLOR_BGR2RGB)

        plt.figure(figsize=(12, 6))
        plt.imshow(panorama_rgb)
        plt.title("After: Panorama (Expanded Canvas)")
        plt.axis('off')
        plt.show()
else:
    print("Tidak cukup matches untuk membuat panorama.")
