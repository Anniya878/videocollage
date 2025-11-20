
import cv2
import os
from PIL import Image

imagefolder = "C:/Users/anniy/OneDrive/Documents/Jetlearn/openCV/opencv-assets-main/CollagePics"
os.chdir(imagefolder)

mean_height = 0
mean_width = 0

# ✅ Get only image files
image_files = [i for i in os.listdir(imagefolder) if i.lower().endswith((".jpg",".jpeg",".png"))]
num_of_images = len(image_files)

# ✅ Calculate the mean size
for i in image_files:
    im = Image.open(os.path.join(imagefolder, i))
    w, h = im.size
    mean_height += h
    mean_width += w

mean_width = int(mean_width / num_of_images)
mean_height = int(mean_height / num_of_images)

# ✅ Resize only images
for i in image_files:
    im = Image.open(os.path.join(imagefolder, i))
    image_resize = im.resize((mean_width, mean_height), Image.LANCZOS)
    image_resize.save(i, "JPEG", quality=95)

def video_collage_generator():
    video_name = "AnyaVideo_1.mp4"
    save_folder = "C:/Users/anniy/OneDrive/Documents/Jetlearn/openCV/opencv-assets-main/CollagePics"   # video output folder
    os.chdir(save_folder)

    images = [a for a in os.listdir(".") if a.lower().endswith((".jpg",".jpeg",".png"))]
    print(images)

    frame = cv2.imread(os.path.join(".", images[0]))
    h, w, l = frame.shape

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    video = cv2.VideoWriter(video_name, fourcc, 1, (w, h))

    for i in images:
        video.write(cv2.imread(os.path.join(".", i)))

    video.release()

video_collage_generator()