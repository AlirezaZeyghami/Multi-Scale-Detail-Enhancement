# Multi-Scale Detail Enhancement using Image Pyramids

This project implements a high-quality **Detail Booster** using frequency decomposition techniques. Instead of applying global sharpening filters, this system decomposes images into multiple scales using **Gaussian and Laplacian Pyramids**, allowing for selective amplification of specific texture details and local contrast.

## 🚀 Features
- **Frequency Decomposition:** Breaks down images into 5 levels of Laplacian layers.
- **Smart Resizing:** Automatically scales images to a 512px minimum edge using high-quality `LANCZOS4` interpolation.
- **Selective Detail Boosting:** Leverages weighted Laplacian re-synthesis to enhance textures (masonry, skin, nature) without introducing noise or artifacts.
- **Automated Pipeline:** Processes entire datasets and handles dimension mismatches in pyramid upsampling.

## 🛠️ Tech Stack
- **Python 3.x**
- **OpenCV:** For image processing and pyramid operations.
- **NumPy:** For efficient vectorized mathematical operations.

## 📊 How it Works
The algorithm follows a three-step process:
1. **Gaussian Pyramid:** Successive low-pass filtering and downsampling.
2. **Laplacian Pyramid:** Captures details by calculating the difference between Gaussian levels.
3. **Reconstruction:** Re-synthesizes the image by adding amplified Laplacian layers ($L_i \times \beta_i$) back to the base layer.



## 📥 Installation
1. Clone the repository:
```bash
   git clone [https://github.com/YourUsername/YourRepoName.git](https://github.com/YourUsername/YourRepoName.git)
```

2. Install dependencies:
```bash
   pip install -r requirements.txt
````
🖥️ Usage
Place your input images in the images/ directory and run:
```bash
python main.py
```
The enhanced results will be saved in the outputs/ folder.

📝 Academic Context
This project was developed as part of the Computer Vision graduate course at Bahçeşehir University. It demonstrates the practical application of spatial filtering and multi-scale frequency analysis.

Developed by Alireza Zeyghami Basmenj
