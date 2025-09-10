# Plant Disease Detector

## Overview

This is a plant disease detection application built with Streamlit that uses deep learning to identify plant diseases from uploaded images. The system analyzes plant leaf images and provides detailed information about detected diseases, including symptoms, causes, prevention methods, and fertilizer recommendations. The application features a custom olive green and white theme optimized for agricultural use cases.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Streamlit Web Application**: Single-page application with a clean, agricultural-themed interface
- **Custom CSS Styling**: Olive green and white color scheme with responsive design elements
- **Image Upload Interface**: Drag-and-drop functionality for plant image uploads
- **Results Display**: Structured presentation of disease analysis results with visual cards

### Backend Architecture
- **TensorFlow/Keras CNN Model**: Lightweight convolutional neural network for image classification
- **Model Architecture**: Sequential CNN with multiple convolutional blocks, batch normalization, and global average pooling
- **Disease Classification**: 8-class classification system including healthy plants and common diseases
- **Image Preprocessing Pipeline**: Standardized image enhancement and preprocessing for optimal model performance

### Data Storage Solutions
- **In-Memory Data**: Disease information stored in Python dictionaries within the application
- **Static Knowledge Base**: Comprehensive disease database with symptoms, causes, and treatment information
- **No External Database**: Self-contained application with embedded data structures

### Image Processing Pipeline
- **PIL and OpenCV Integration**: Dual image processing libraries for comprehensive image manipulation
- **Image Enhancement**: Automatic contrast, sharpness, and color saturation improvements
- **Leaf Detection**: HSV color space analysis to isolate leaf areas from background
- **Morphological Operations**: Noise reduction and mask cleaning for better feature extraction

### Machine Learning Components
- **Custom CNN Architecture**: Purpose-built model for plant disease detection
- **Transfer Learning Ready**: Architecture designed to accommodate pre-trained weights
- **Batch Normalization**: Improved training stability and convergence
- **Dropout Regularization**: Overfitting prevention in dense layers

## External Dependencies

### Core Frameworks
- **Streamlit**: Web application framework for interactive ML applications
- **TensorFlow/Keras**: Deep learning framework for model creation and inference
- **NumPy**: Numerical computing for array operations and data manipulation
- **PIL (Pillow)**: Python Imaging Library for image processing and manipulation
- **OpenCV**: Computer vision library for advanced image processing operations

### Image Processing Libraries
- **PIL ImageEnhance**: Image quality enhancement (contrast, sharpness, color)
- **PIL ImageFilter**: Image filtering and preprocessing operations
- **OpenCV morphological operations**: Advanced image cleaning and feature extraction

### Data Structures
- **Python Collections**: Built-in data structures for disease information storage
- **NumPy Arrays**: Efficient array operations for image data handling

### Model Dependencies
- **TensorFlow Layers**: CNN building blocks including Conv2D, MaxPooling2D, BatchNormalization
- **Keras Sequential API**: Model construction and training interface
- **TensorFlow Optimizers**: Model training optimization algorithms

Note: The application is designed as a self-contained system with no external API dependencies or cloud services, making it suitable for offline deployment in agricultural environments.