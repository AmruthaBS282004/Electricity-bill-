import os
import cv2
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model

def detect_single_image(image_path, model_path="plastic_detector.h5", confidence_threshold=0.5):
    """
    Detect plastic in a single image
    
    Args:
        image_path: Path to the image file
        model_path: Path to the trained model file
        confidence_threshold: Minimum confidence level for classification
    
    Returns:
        tuple: (is_plastic, confidence_score)
    """
    
    # Check if image exists
    if not os.path.exists(image_path):
        print(f"⚠️ Image not found: {image_path}")
        return False, 0.0
        
    # Check if model exists
    if not os.path.exists(model_path):
        print(f"⚠️ Model not found: {model_path}")
        print("Please train the model first or provide the correct path.")
        return False, 0.0
        
    try:
        # Load model and compile it to avoid warnings
        model = load_model(model_path)
        model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
        
        # Load and preprocess image
        img = cv2.imread(image_path)
        if img is None:
            print(f"⚠️ Could not read image: {image_path}")
            return False, 0.0
            
        # Resize and normalize image
        img_resized = cv2.resize(img, (128, 128))
        img_norm = img_resized.astype("float32") / 255.0
        img_norm = np.expand_dims(img_norm, axis=0)

        # Make prediction
        prediction = model.predict(img_norm, verbose=0)[0][0]
        confidence = prediction if prediction > 0.5 else 1 - prediction
        
        # Determine result
        if prediction > confidence_threshold:
            print(f"✅ Plastic detected in {os.path.basename(image_path)}")
            print(f"   Confidence: {confidence:.4f} ({confidence*100:.2f}%)")
            return True, confidence
        else:
            print(f"❌ Not plastic in {os.path.basename(image_path)}")
            print(f"   Confidence: {confidence:.4f} ({confidence*100:.2f}%)")
            return False, confidence
            
    except Exception as e:
        print(f"⚠️ Error during detection: {str(e)}")
        return False, 0.0

# Example usage
if __name__ == "__main__":
    # Path to your test image
    test_image_path = r"E:\sih\sih_amrutha_eee\Bag Classes\plastic\00000029.jpg" # Change this to your image path
    
    # Path to your trained model
    model_path = "plastic_detector.h5"  # Change if your model is in a different location
    
    print("🔍 Single Image Plastic Detection")
    print("=" * 40)
    
    # Detect plastic in the single image
    is_plastic, confidence = detect_single_image(test_image_path, model_path)
    
    # Print final result
    print("\n" + "=" * 40)
    if is_plastic:
        print(f"🎯 FINAL RESULT: PLASTIC DETECTED!")
    else:
        print(f"🎯 FINAL RESULT: NOT PLASTIC")
    print(f"📊 Confidence: {confidence:.4f} ({confidence*100:.2f}%)")
