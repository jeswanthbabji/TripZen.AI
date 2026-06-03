from PIL import Image, ImageDraw

# Create a new image with ocean blue background
width, height = 1000, 700
ocean_color = '#1a4d7a'
land_color = '#3d8c2c'
img = Image.new('RGB', (width, height), color=ocean_color)
draw = ImageDraw.Draw(img)

# Draw simplified continents on a world map
# North America
draw.polygon([(100, 120), (200, 100), (220, 250), (150, 280), (80, 200)], fill=land_color)

# South America
draw.polygon([(180, 280), (230, 270), (240, 450), (180, 480), (160, 380)], fill=land_color)

# Europe
draw.polygon([(350, 100), (420, 110), (430, 200), (370, 210)], fill=land_color)

# Africa
draw.polygon([(400, 200), (500, 180), (530, 450), (450, 480), (380, 450)], fill=land_color)

# Asia
draw.polygon([(520, 80), (750, 100), (780, 200), (850, 150), (900, 200), (920, 350), (800, 380), (600, 350), (550, 200)], fill=land_color)

# Australia
draw.polygon([(820, 450), (880, 460), (900, 550), (850, 560)], fill=land_color)

# Antarctica (simplified)
draw.rectangle([(0, 600), (width, height)], fill='#e0e0e0')

# Add a compass rose in the corner
compass_x, compass_y = 50, 50
draw.ellipse([(compass_x-20, compass_y-20), (compass_x+20, compass_y+20)], outline='white', width=2)
draw.text((compass_x-5, compass_y-25), 'N', fill='white')

# Add some destination markers (red dots)
destinations = [
    (150, 150, 'NYC'),
    (380, 150, 'Paris'),
    (600, 180, 'Dubai'),
    (750, 250, 'Tokyo'),
    (200, 350, 'Rio'),
]

for x, y, name in destinations:
    draw.ellipse([(x-6, y-6), (x+6, y+6)], fill='#ff4444')

# Add title and styling
draw.text((width//2 - 100, height - 60), 'World Travel Map', fill='white', font=None)
draw.rectangle([(0, 0), (width-1, height-1)], outline='#555555', width=2)

# Save
img.save('assests/map.png.jpg', 'JPEG', quality=95)
print('✓ World map created successfully!')
