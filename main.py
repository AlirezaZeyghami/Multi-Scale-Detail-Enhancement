import cv2
import numpy as np
import os

def resize_min_edge(image, target_size=512):
    h, w = image.shape[:2]

    # Determine the smaller edge and calculate the scaling ratio
    if h < w:
        new_h = target_size
        new_w = int(w * (target_size / h))
    else:
        new_w = target_size
        new_h = int(h * (target_size / w))

    # Resize the image by saving the aspect ratio and high quality
    resized_image = cv2.resize(image, (new_w, new_h), interpolation=cv2.INTER_LANCZOS4)
    return resized_image


def build_pyramids(image, levels=5):
    # change to float32 for higher precision calculations
    float_image = image.astype(np.float32)

    # Build Gaussian pyramid
    gaussian_pyramid = [float_image]

    for i in range(levels - 1):

        # make every level of image blurred and downsampled
        down = cv2.pyrDown(gaussian_pyramid[-1])
        gaussian_pyramid.append(down)

    # Build Laplacian pyramid
    laplacian_pyramid = []

    for i in range(levels - 1):

        # expand the next level of the Gaussian pyramid
        size = (gaussian_pyramid[i].shape[1], gaussian_pyramid[i].shape[0])

        # dimensional differance management
        up = cv2.pyrUp(gaussian_pyramid[i + 1], dstsize=size)

        # Laplacian details = subtract the main layer and blurred layer
        laplacian = cv2.subtract(gaussian_pyramid[i], up)
        laplacian_pyramid.append(laplacian)
  
    # Remaining the smallest Gaussian level to the Laplacian pyramid
    laplacian_pyramid.append(gaussian_pyramid[-1])

    return laplacian_pyramid


def reconstruct_and_enhance(laplacian_pyramid, weights):
    # Start with the smallest layer
    enhanced_image = laplacian_pyramid[-1]

    # move from the samallest layer to the largest (vice versa)
    for i in range(len(laplacian_pyramid) - 2, -1, -1):

        # zoom in on the current layer
        size = (laplacian_pyramid[i].shape[1], laplacian_pyramid[i].shape[0])
        enhanced_image = cv2.pyrUp(enhanced_image, dstsize=size)

        # Reinforcing the Laplacian layer with the corresponding weight 
        # and summation with the previous layer
        enhanced_image = cv2.add(enhanced_image, laplacian_pyramid[i] * weights[i])

    # Crop values ​​between 0 and 255 and convert to image format
    final_image = np.clip(enhanced_image, 0, 255).astype(np.uint8)
    return final_image


input_dir = 'images'
output_dir = 'outputs'

if not os.path.exists(output_dir):
    os.makedirs(output_dir)

beta = [1.5, 1.3, 1.1, 1.0, 1.0]

for filename in os.listdir(input_dir):
    if filename.endswith(('.jpg', '.jpeg', '.png')):
        image_path = os.path.join(input_dir, filename)
        image = cv2.imread(image_path)

        if image is None:
            continue

        # Resize the image
        resized_image = resize_min_edge(image)

        # build pyramid
        pyramid = build_pyramids(resized_image)


        # # just for the first image, save the Laplacian layers to visualize them later
        # if filename == os.listdir(input_dir)[0]:
        #     # Save each layer of the Laplacian pyramid for visualization
        #     for i, layer in enumerate(pyramid):
        #         # Normalize the layer for visualization and save it
        #         layer_show = cv2.normalize(layer, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
        #         cv2.imwrite(os.path.join(output_dir, f'Laplacian_Layer_{i}.jpg'), layer_show)
                

        # enhancement and reconstruction
        enhanced_image = reconstruct_and_enhance(pyramid, beta)

        # Save with the extension specified in the assignment
        output_filename = filename.split('.')[0] + '_enhanced.jpg'
        cv2.imwrite(os.path.join(output_dir, output_filename), enhanced_image)


        # Save the resized image
        cv2.imwrite(os.path.join(output_dir, filename), resized_image)
