import cv2

image = cv2.imread('example.jpeg')

cv2.namedWindow('Large', cv2.WINDOW_NORMAL)

cv2.resizeWindow('Large',600,600)

cv2.imshow('Large', image)

cv2.namedWindow('Small', cv2.WINDOW_NORMAL)

cv2.resizeWindow('Small',200,200)

cv2.imshow('Small', image)

cv2.namedWindow('Medium', cv2.WINDOW_NORMAL)

cv2.resizeWindow('Medium',400,400)

cv2.imshow('Medium', image)

cv2.imwrite('Small_example.jpg', image)

cv2.imwrite('Medium_example.jpg', image)

cv2.imwrite('Large_example.jpg', image)

cv2.waitKey(0)

cv2.destroyAllWindows()

print(f"Image Dimensions: {image.shape}")
