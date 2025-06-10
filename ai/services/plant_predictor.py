# # ai/services/plant_predictor.py
# import numpy as np
# from keras.models import load_model
# from PIL import Image
# import os

# class PlantPredictor:
#     def __init__(self, model_path=None):
#         if model_path is None:
#             model_path = os.path.join('ai', 'model', 'plant_identifier.h5')
#         self.model = load_model(model_path)

#         # Adapter à ta liste de labels
#         self.labels = [
#             'Apple_scab',
#             'Apple_black_rot',
#             'Apple_cedar_apple_rust',
#             'Apple_healthy',
#             'Blueberry_healthy',
#             'Cherry_powdery_mildew',
#             'Cherry_healthy',
#             'Corn_gray_leaf_spot',
#             'Corn_common_rust',
#             'Corn_northern_leaf_blight',
#             'Corn_healthy',
#             'Grape_black_rot',
#             'Grape_black_measles',
#             'Grape_leaf_blight_(Isariopsis_leaf_spot)',
#             'Grape_healthy',
#             'Orange_Haunglongbing_(Citrus_greening)',
#             'Peach_bacterial_spot',
#             'Peach_healthy',
#             'Pepper,_bell_bacterial_spot',
#             'Pepper,_bell_healthy',
#             'Potato_early_blight',
#             'Potato_late_blight',
#             'Potato_healthy',
#             'Raspberry_healthy',
#             'Soy_healthy',
#             'Squash_powdery_mildew',
#             'Strawberry_leaf_scorch',
#             'Strawberry_healthy',
#             'Tomato_bacterial_spot',
#             'Tomato_early_blight',
#             'Tomato_late_blight',
#             'Tomato_leaf_mold',
#             'Tomato_septoria_leaf_spot',
#             'Tomato_spider_mites_two-spotted_spider_mite',
#             'Tomato_target_spot',
#             'Tomato_mosaic_virus',
#             'Tomato_yellow_leaf_curl_virus',
#             'Tomato_healthy',
#         ]

#     def preprocess_image(self, image_path):
#         img = Image.open(image_path).resize((224, 224))
#         img = np.array(img).astype('float32') / 255.0
#         if img.shape[-1] == 4:
#             img = img[..., :3]  # enlever canal alpha si existant
#         return np.expand_dims(img, axis=0)

#     def predict(self, image_path):
#         image = self.preprocess_image(image_path)
#         prediction = self.model.predict(image)[0]
#         predicted_index = np.argmax(prediction)
#         confidence = float(prediction[predicted_index])
#         predicted_label = self.labels[predicted_index]
#         return predicted_label, confidence
