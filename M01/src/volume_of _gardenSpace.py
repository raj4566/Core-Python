# TODO: Prompt the user to enter the length of the garden bed and store it in length
length = float(input())
# TODO: Prompt the user to enter the width of the garden bed and store it in width
width = float(input())
# TODO: Prompt the user to enter the depth of the garden bed and store it in depth
depth = float(input())
# TODO: Calculate the volume of soil needed and store it in soil_volume
soil_volume = length* width* depth
# TODO: Print the required amount of soil needed for the specified garden bed dimensions
print("Soil required for garden bed with dimensions", length, "x",width, "x",depth, ":")
print("Volume:",soil_volume, "cubic meters")