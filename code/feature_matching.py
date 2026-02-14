import cv2
import matplotlib.pyplot as plt
import numpy as np

# Load gambar Kolam1 dan Kolam2
img1 = cv2.imread('./images/Kolam1.jpg')
img2 = cv2.imread('./images/Kolam2.jpg')

img1_rgb = cv2.cvtColor(img1, cv2.COLOR_BGR2RGB)
img2_rgb = cv2.cvtColor(img2, cv2.COLOR_BGR2RGB)
gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)

sift = cv2.SIFT_create()

kp1, des1 = sift.detectAndCompute(gray1, None)
kp2, des2 = sift.detectAndCompute(gray2, None)

# BFMatcher dengan Euclidean distance
bf = cv2.BFMatcher(cv2.NORM_L2)
matches = bf.knnMatch(des1, des2, k=2)

good_matches = []
ratio = 0.75 
for m, n in matches:
    if m.distance < ratio * n.distance:
        good_matches.append(m)

print(f"Good matches found: {len(good_matches)}")

matched_img = cv2.drawMatches(
    img1_rgb, kp1,
    img2_rgb, kp2,
    good_matches[:100], None,
    flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS
)

plt.figure(figsize=(14, 7))
plt.imshow(matched_img)
plt.axis('off')
plt.title("SIFT Feature Matching (Lowe's Ratio Test)")
plt.show()