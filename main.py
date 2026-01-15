# Be sure to export the Clown Timeline png as 300%% zoom
import pyvips
import os

def generate_clown_tiles(input_path):
    """
    Generates tiles specifically for the 'clowntimeline' project.
    """
    output_base = "clowntimeline_image"

    try:
        # Load image with sequential access for memory efficiency
        image = pyvips.Image.new_from_file(input_path, access='sequential')

        # This will create:
        # 1. clowntimeline_image.dzi
        # 2. clowntimeline_image_files/ (the folder containing the pyramid)
        image.dzsave(output_base, suffix='.jpg', overlap=1, tile_size=254)

        print("Done!")
        print(f"Metadata: {output_base}.dzi")
        print(f"Tile Folder: {output_base}_files/")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    # Replace with your actual source filename
    generate_clown_tiles("timeline_export.png")