# RGB Pixel Analyzer

A comprehensive web-based digital image processing tool built with FastAPI and OpenCV for analyzing RGB channel distributions and pixel-level visualization.

## 📋 Overview

RGB Pixel Analyzer is an educational tool designed for Digital Image Processing coursework that provides interactive visualization of image data at the pixel level. The application processes uploaded images and displays RGB channel information through multiple visualization modes including histograms, matrix views, and statistical analysis.

## ✨ Features

- **Multi-format Image Upload**: Support for JPG, PNG, and other common image formats
- **RGB Channel Separation**: Individual analysis of Red, Green, and Blue channels
- **Interactive Visualizations**:
  - RGB Histograms with Chart.js integration
  - Pixel matrix visualization for small images (≤20x20)
  - Individual pixel color representation
  - Raw array data display
- **Statistical Analysis**: Mean, standard deviation, min/max values for each channel
- **Responsive Design**: Bootstrap 5 powered interface
- **Data Export**: JSON download functionality for further analysis

## 🛠️ Technology Stack

- **Backend**: FastAPI (Python)
- **Image Processing**: OpenCV (cv2)
- **Data Analysis**: NumPy
- **Frontend**: HTML5, Bootstrap 5, Chart.js
- **Template Engine**: Jinja2

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/rgb-pixel-analyzer.git
   cd rgb-pixel-analyzer
   ```

2. **Install dependencies**
   ```bash
   pip install fastapi uvicorn opencv-python numpy python-multipart jinja2
   ```

3. **Run the application**
   ```bash
   python main.py
   ```

4. **Access the application**
   Open your browser and navigate to `http://localhost:8000`

## 📁 Project Structure

```
rgb-pixel-analyzer/
├── main.py                 # FastAPI application entry point
├── static/
│   └── uploads/            # Directory for uploaded images
├── templates/
│   ├── base.html          # Base template
│   ├── home.html          # File upload interface
│   └── display.html       # Results visualization page
└── README.md
```

## 💡 Usage

1. **Upload Image**: Navigate to the home page and select an image file
2. **View Analysis**: The application will process your image and display:
   - Original image with dimensions
   - Statistical summary (mean RGB values, pixel count)
   - Interactive RGB histograms
   - Matrix visualization (for small images)
   - Pixel-level color representation
   - Raw array data for each channel

3. **Export Data**: Use the download button to save analysis results as JSON

## 🎯 Educational Purpose

This tool is specifically designed for Digital Image Processing education, helping students understand:
- How digital images are stored as numerical arrays
- RGB color space representation
- Pixel-level data structure
- Statistical analysis of image data
- Histogram interpretation

## 📊 Visualization Examples

- **Histogram Analysis**: Understand the distribution of color intensities
- **Matrix View**: See exact pixel values in a grid format (small images only)
- **Pixel Visualization**: Visual representation of individual pixels with RGB values
- **Statistical Overview**: Quick insights into image characteristics

## 🔧 API Endpoints

- `GET /`: Home page with file upload interface
- `POST /upload`: Image processing and analysis endpoint
- `GET /static/uploads/{filename}`: Serve uploaded images

## 📝 Requirements

- Python 3.7+
- Modern web browser with JavaScript enabled
- Minimum 512MB RAM for processing larger images

## 🤝 Contributing

This is an educational project developed for academic purposes. Feel free to fork and modify for your own learning objectives.

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 👨‍💻 Author

**Farras Ahmad Rasyid** - 231524006  
Digital Image Processing Course - JTK 2025

---

*Built with ❤️ for educational purposes*