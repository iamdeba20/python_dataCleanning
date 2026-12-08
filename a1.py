# TEXT-TO-IMAGE GENERATION
# Simple Rule-Based Prototype
# Uses only Python built-in features

WIDTH = 200
HEIGHT = 200

# Create a blank white image
pixels = [
    [(255, 255, 255) for x in range(WIDTH)]
    for y in range(HEIGHT)
]

# Available colours
COLORS = {
    "red": (255, 0, 0),
    "green": (0, 180, 0),
    "blue": (0, 0, 255),
    "yellow": (255, 255, 0),
    "black": (0, 0, 0)
}


# Process the input text
def process_text(text):
    text = text.lower()

    for symbol in ".,!?":
        text = text.replace(symbol, "")

    return text.split()


# Extract image features
def extract_features(words):

    features = {
        "object": None,
        "color": "red",
        "background": "white"
    }

    for word in words:

        if word in ["flower", "tree", "sun"]:
            features["object"] = word

        if word in COLORS:
            features["color"] = word

        if word == "garden":
            features["background"] = "green"

        if word == "sky":
            features["background"] = "blue"

    return features


# Draw a filled circle
def draw_circle(cx, cy, radius, color):

    for y in range(HEIGHT):
        for x in range(WIDTH):

            if ((x - cx) ** 2 +
                (y - cy) ** 2) <= radius ** 2:

                pixels[y][x] = color


# Generate the image
def generate_image(features):

    bg = COLORS.get(
        features["background"],
        (255, 255, 255)
    )

    for y in range(HEIGHT):
        for x in range(WIDTH):
            pixels[y][x] = bg

    obj = features["object"]
    color = COLORS[features["color"]]

    if obj == "sun":
        draw_circle(100, 100, 40, color)

    elif obj == "flower":

        # Flower petals
        draw_circle(100, 70, 18, color)
        draw_circle(75, 100, 18, color)
        draw_circle(125, 100, 18, color)
        draw_circle(100, 125, 18, color)

        # Centre of flower
        draw_circle(100, 100, 12,
                    (255, 255, 0))

    elif obj == "tree":

        # Tree leaves
        draw_circle(100, 70, 40, color)

    # Save image as PPM
    with open("output.ppm", "w") as file:

        file.write("P3\n")
        file.write(f"{WIDTH} {HEIGHT}\n")
        file.write("255\n")

        for row in pixels:
            for pixel in row:
                file.write(
                    f"{pixel[0]} "
                    f"{pixel[1]} "
                    f"{pixel[2]}\n"
                )


# Main program
description = input("Enter image description: ")

words = process_text(description)

features = extract_features(words)

generate_image(features)

print("Generated image successfully!")
print("Saved as output.ppm")
print("Extracted features:", features)