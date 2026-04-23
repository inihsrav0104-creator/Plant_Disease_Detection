
import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
import os


train_dir = "dataset/train"
val_dir = "dataset/val"

img_size = (128, 128)
batch_size = 32


train_datagen = ImageDataGenerator(
    rescale=1.0/255,
    rotation_range=20,
    zoom_range=0.2,
    horizontal_flip=True
)

val_datagen = ImageDataGenerator(rescale=1.0/255)

train_generator = train_datagen.flow_from_directory(
    train_dir,
    target_size=img_size,
    batch_size=batch_size,
    class_mode="categorical"
)

val_generator = val_datagen.flow_from_directory(
    val_dir,
    target_size=img_size,
    batch_size=batch_size,
    class_mode="categorical"
)


model = Sequential([
    Conv2D(32, (3,3), activation="relu", input_shape=(128,128,3)),
    MaxPooling2D(2,2),
    
    Conv2D(64, (3,3), activation="relu"), 
    MaxPooling2D(2,2),
    
    Conv2D(128, (3,3), activation="relu"), 
    MaxPooling2D(2,2),
    
    Flatten(),
    Dense(128, activation="relu"),
    Dropout(0.5),
    Dense(train_generator.num_classes, activation="softmax")
])

model.compile(optimizer="adam", loss="categorical_crossentropy", metrics=["accuracy"])


#Train model
history = model.fit(
    train_generator,
    validation_data=val_generator,
    epochs=15
)

# Save model (FIXED WAY)
import os

save_path = os.path.join("backend", "plant_disease_model.h5")
model.save(save_path)

print("✅ Model saved at:", save_path)

import json
with open("class_indices.json", "w") as f:
    json.dump(train_generator.class_indices, f)
    
print("Model trained and saved as plant_disease_model.h5")
